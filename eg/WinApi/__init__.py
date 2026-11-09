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

# Local imports
from . import Clipboard  # NOQA
from cFunctions import (  # NOQA
    GetClassName,
    GetProcessName,
    GetTopLevelWindowList as _GetTopLevelWindowList,
    GetWindowChildsList,
    GetWindowText,
)
from .Dynamic import (  # NOQA
    WM_COMMAND,
    WM_USER,
)
from .Utils import (  # NOQA
    BestWindowFromPoint,
    HighlightWindow,
    IsWin64,
    PyEnumProcesses as EnumProcesses,
    PyFindWindow as FindWindow,
    PyGetCursorPos as GetCursorPos,
    PyGetWindowThreadProcessId as GetWindowThreadProcessId,
    PySendMessageTimeout as SendMessageTimeout,
)

import struct as _struct

_IS_64BIT_PROCESS = _struct.calcsize("P") == 8


def GetTopLevelWindowList(includeInvisible):
    """
    On 32-bit builds cFunctions.GetTopLevelWindowList() may return hwnds
    that are a larger positive number than can be converted to a signed int.
    Such hwnds are converted to a negative value before passing them to any
    function that takes a hwnd. On 64-bit builds the values are passed
    through unchanged (ctypes HWND/c_void_p results are unsigned as well).
    """
    topWindowsHwnds = _GetTopLevelWindowList(includeInvisible)
    if _IS_64BIT_PROCESS:
        return topWindowsHwnds

    for i, hwnd in enumerate(topWindowsHwnds):
        if hwnd & 0x80000000:
            topWindowsHwnds[i] = hwnd - 0x100000000

    return topWindowsHwnds
