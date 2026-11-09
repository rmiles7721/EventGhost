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
Entry point of the frozen py.exe (console) and pyw.exe (windowed)
interpreters that are shipped with EventGhost.

    py.exe script.py [args]   runs script.py like python.exe would
    py.exe                    starts an interactive console (py.exe only)
"""

import os
import runpy
import sys

sys.path.append(os.getcwd())

if len(sys.argv) > 1:
    mainFilePath = os.path.abspath(sys.argv[1])
    sys.argv = sys.argv[1:]
    sys.argv[0] = mainFilePath
    sys.path.insert(0, os.path.dirname(mainFilePath))
    runpy.run_path(mainFilePath, run_name="__main__")
elif sys.stdin is not None and sys.stdin.isatty():
    from code import InteractiveConsole
    InteractiveConsole().interact()
