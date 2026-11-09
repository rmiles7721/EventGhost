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

"""
PyInstaller runtime hook for the frozen EventGhost.exe (successor of the old
Py2ExeBootScript.py).

A windowed PyInstaller executable has no stderr (sys.stderr is None), so
tracebacks that are not caught by EventGhost's own logger would be lost. We
redirect sys.stderr to a log file in the application data folder (the program
folder isn't writable for user accounts with limited privileges) and offer to
show the log file when the program exits.
"""

import sys


class StdErrReplacement:
    _file = None
    _error = None
    _logFilePath = None
    _displayMessage = True
    encoding = "utf-8"
    errors = "replace"

    def write(self, text):
        if self._file is None and self._error is None:
            import os
            import sys
            prgName = os.path.splitext(os.path.basename(sys.executable))[0]
            prgAppDataPath = os.path.join(os.environ["APPDATA"], prgName)
            self._logFilePath = os.path.join(prgAppDataPath, "Log.txt")
            quiet = "-q" in sys.argv or "-quiet" in sys.argv
            try:
                if not os.path.exists(prgAppDataPath):
                    os.mkdir(prgAppDataPath)
                self._file = open(
                    self._logFilePath, "a", encoding="utf-8", errors="replace"
                )
            except Exception as details:
                self._error = details
                if not quiet:
                    import atexit
                    import ctypes
                    atexit.register(
                        ctypes.windll.user32.MessageBoxW,
                        None,
                        "The logfile '{}' could not be opened:\n {}".format(
                            self._logFilePath,
                            details
                        ),
                        "Error occurred in EventGhost",
                        0
                    )
            else:
                if not quiet:
                    import atexit
                    atexit.register(self.__DisplayMessage)
        if self._file is not None:
            self._file.write(text)
            self._file.flush()
        return len(text)

    def flush(self):
        if self._file is not None:
            self._file.flush()

    def isatty(self):
        return False

    def __DisplayMessage(self):
        if not self._displayMessage:
            return
        import ctypes
        result = ctypes.windll.user32.MessageBoxW(
            None,
            (
                'See the logfile "%s" for details.\n\n'
                "Do you want to open the file now?"
            ) % self._logFilePath,
            "Errors occurred in EventGhost",
            4
        )
        if result == 6:  # IDYES
            import subprocess
            subprocess.Popen(["notepad.exe", self._logFilePath])


# Replace stderr (it's None in a windowed executable).
if sys.stderr is None or getattr(sys, "frozen", False):
    sys.stderr = StdErrReplacement()

# Clean up (StdErrReplacement imports what it needs itself).
del sys
del StdErrReplacement
