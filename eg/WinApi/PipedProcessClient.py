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

import importlib
import importlib.util
import sys
from pickle import dumps, loads
from os.path import basename, splitext
from traceback import extract_tb, format_exception_only

# Local imports
# This file is normally executed as a script ("EventGhost.exe -execfile"),
# with its own directory added to sys.path, so "Dynamic" is importable as a
# top level package then. Use the relative import if loaded as eg.WinApi.*.
_Dynamic = (
    importlib.import_module(".Dynamic", __package__) if __package__
    else importlib.import_module("Dynamic")
)
byref = _Dynamic.byref
CloseHandle = _Dynamic.CloseHandle
create_string_buffer = _Dynamic.create_string_buffer
CreateFile = _Dynamic.CreateFile
DWORD = _Dynamic.DWORD
ERROR_MORE_DATA = _Dynamic.ERROR_MORE_DATA
FILE_SHARE_READ = _Dynamic.FILE_SHARE_READ
FILE_SHARE_WRITE = _Dynamic.FILE_SHARE_WRITE
GENERIC_READ = _Dynamic.GENERIC_READ
GENERIC_WRITE = _Dynamic.GENERIC_WRITE
GetLastError = _Dynamic.GetLastError
OPEN_EXISTING = _Dynamic.OPEN_EXISTING
PIPE_READMODE_MESSAGE = _Dynamic.PIPE_READMODE_MESSAGE
ReadFile = _Dynamic.ReadFile
SetNamedPipeHandleState = _Dynamic.SetNamedPipeHandleState
WaitNamedPipe = _Dynamic.WaitNamedPipe
WinError = _Dynamic.WinError
WriteFile = _Dynamic.WriteFile

# HANDLE results from ctypes are unsigned; accept both spellings
INVALID_HANDLE_VALUES = (-1, _Dynamic.c_void_p(-1).value)

BUFSIZE = 4096
MESSAGE_ARGS = 0
MESSAGE_STDOUT = 1
MESSAGE_STDERR = 2
MESSAGE_RESULT = 3
MESSAGE_EXCEPTION = 4

class PipeStream:
    def __init__(self, hPipe, code):
        self.hPipe = hPipe
        self.code = code

    def write(self, data):
        WritePipeMessage(self.hPipe, self.code, data)

    def flush(self):
        pass


def FormatException(excInfo):
    excType, excValue, excTraceback = excInfo
    lines = ['Child process traceback (most recent call last)\n']
    if excTraceback:
        for filename, lineno, funcname, text in extract_tb(excTraceback):
            lines.append(
                '  File "%s", line %d, in %s\n' % (
                    filename, lineno, funcname
                )
            )
            if text:
                lines.append("    %s\n" % text)
    lines += format_exception_only(excType, excValue)
    return "".join(lines)

def ReadPipeMessage(hPipe):
    data = b""
    fSuccess = 0
    chBuf = create_string_buffer(BUFSIZE)
    cbRead = DWORD(0)
    while not fSuccess:  # repeat loop if ERROR_MORE_DATA
        fSuccess = ReadFile(
            hPipe,
            chBuf,
            BUFSIZE,
            byref(cbRead),
            None
        )
        # pickled data is binary, so never use chBuf.value here
        data += chBuf.raw[:cbRead.value]
        if fSuccess:
            break
        elif GetLastError() != ERROR_MORE_DATA:
            raise WinError()
    return loads(data)

def WritePipeMessage(hPipe, code, data):
    message = dumps((code, data))
    cbWritten = DWORD(0)
    fSuccess = WriteFile(
        hPipe,
        message,
        len(message),
        byref(cbWritten),
        None
    )
    if (not fSuccess) or (len(message) != cbWritten.value):
        raise Exception("WritePipeMessage failed")

def _LoadModule(scriptPath):
    """
    Load the module scriptPath points to. Falls back to searching the zip
    archives on sys.path (frozen builds) by module name.
    """
    moduleName = splitext(basename(scriptPath))[0]
    spec = None
    candidates = [scriptPath]
    for path in candidates:
        try:
            spec = importlib.util.spec_from_file_location(moduleName, path)
        except (ImportError, OSError):
            spec = None
        if spec is not None and spec.loader is not None:
            try:
                module = importlib.util.module_from_spec(spec)
                sys.modules[moduleName] = module
                spec.loader.exec_module(module)
                return module
            except FileNotFoundError:
                sys.modules.pop(moduleName, None)
    import zipimport
    for entry in sys.path:
        if entry.endswith('.zip'):
            try:
                spec = zipimport.zipimporter(entry).find_spec(moduleName)
            except zipimport.ZipImportError:
                continue
            if spec is None:
                continue
            module = importlib.util.module_from_spec(spec)
            sys.modules[moduleName] = module
            spec.loader.exec_module(module)
            return module
    raise ImportError("Can't find module %r" % scriptPath)


def Main(pipeName, debugLevel):
    if debugLevel:
        def Debug(msg):
            sys.stdout.write(msg + "\n")
    else:
        def Debug(msg):
            pass
    if not WaitNamedPipe(pipeName, 5000):
        raise WinError()
    hPipe = CreateFile(
        pipeName,
        GENERIC_READ | GENERIC_WRITE,
        FILE_SHARE_READ | FILE_SHARE_WRITE,
        None,
        OPEN_EXISTING,
        0,
        None
    )
    if hPipe is None or hPipe in INVALID_HANDLE_VALUES:
        raise WinError()
    try:
        # The pipe connected; change to message-read mode.
        dwMode = DWORD(PIPE_READMODE_MESSAGE)
        if not SetNamedPipeHandleState(hPipe, byref(dwMode), None, None):
            raise WinError()

        sys.stderr = PipeStream(hPipe, MESSAGE_STDERR)
        sys.stdout = PipeStream(hPipe, MESSAGE_STDOUT)
        Debug("reading startup message")
        code, (scriptPath, funcName, args, kwargs) = ReadPipeMessage(hPipe)
        Debug(
            "got startup message:\n"
            "  path: %r\n"
            "  funcName: %r\n"
            "  args: %r\n"
            "  kwargs: %r" % (scriptPath, funcName, args, kwargs)
        )
        if code != MESSAGE_ARGS:
            raise Exception("Unexpected message type")
        try:
            module = _LoadModule(scriptPath)
            func = getattr(module, funcName)
            result = func(*args, **kwargs)
            Debug("result: %r" % result)
        except:
            WritePipeMessage(
                hPipe,
                MESSAGE_EXCEPTION,
                FormatException(sys.exc_info())
            )
        else:
            WritePipeMessage(hPipe, MESSAGE_RESULT, result)
    finally:
        CloseHandle(hPipe)

if __name__ == "__main__":
    Main(sys.argv[1], int(sys.argv[2]))
