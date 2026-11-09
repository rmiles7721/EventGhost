#
# This file is part of EventGhost.
# Copyright © 2005-2020 EventGhost Project <http://www.eventghost.net/>
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.
#
# EventGhost is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along
# with EventGhost. If not, see <http://www.gnu.org/licenses/>.

from time import sleep
import ctypes

# Local imports
from .Dynamic import (
    c_char_p,
    c_wchar_p,
    cast,
    CF_TEXT,
    CF_UNICODETEXT,
    CloseClipboard,
    create_unicode_buffer,
    EmptyClipboard,
    GetClipboardData,
    GHND,
    GlobalAlloc,
    GlobalLock,
    GlobalUnlock,
    OpenClipboard,
    SetClipboardData,
    sizeof,
)

_GlobalFree = ctypes.WinDLL("kernel32").GlobalFree
_GlobalFree.restype = ctypes.c_void_p
_GlobalFree.argtypes = [ctypes.c_void_p]


def GetClipboardText():
    if not SafeOpenClipboard():
        return
    text = ""

    try:
        hClipMem = GetClipboardData(CF_UNICODETEXT)
        if hClipMem:
            lpMem = GlobalLock(hClipMem)
            if lpMem:
                text = cast(lpMem, c_wchar_p).value or ""
                GlobalUnlock(hClipMem)
        else:
            # Windows normally synthesizes CF_UNICODETEXT from CF_TEXT, so
            # this is only a fallback.
            hClipMem = GetClipboardData(CF_TEXT)
            if hClipMem:
                lpMem = GlobalLock(hClipMem)
                if lpMem:
                    data = cast(lpMem, c_char_p).value or b""
                    GlobalUnlock(hClipMem)
                    text = data.decode("mbcs", "replace")
    finally:
        CloseClipboard()

    # replace CR+LF with \n
    text = text.replace("\r\n", "\n")
    return text

def SafeOpenClipboard():
    # some programs seem to poll the clipboard and therefore OpenClipboard
    # returns FALSE. To increase our chances to get the clipboard lock, we
    # try it ten times with a small delay in-between.
    i = 0
    while not OpenClipboard(0):
        i += 1
        if i >= 10:
            return False
        sleep(0.01)
    return True

def SetClipboardText(text):
    charBuffer = create_unicode_buffer(text)
    charBufferSize = sizeof(charBuffer)
    hGlobalMem = GlobalAlloc(GHND, charBufferSize)
    if not hGlobalMem:
        return
    lpGlobalMem = GlobalLock(hGlobalMem)
    if not lpGlobalMem:
        _GlobalFree(hGlobalMem)
        return
    ctypes.memmove(lpGlobalMem, charBuffer, charBufferSize)
    GlobalUnlock(hGlobalMem)
    if not SafeOpenClipboard():
        _GlobalFree(hGlobalMem)
        return
    try:
        EmptyClipboard()
        if not SetClipboardData(CF_UNICODETEXT, hGlobalMem):
            # ownership is only transferred to the system on success
            _GlobalFree(hGlobalMem)
    finally:
        CloseClipboard()
