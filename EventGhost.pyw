#
# This file is part of EventGhost.
# Copyright © 2005-2019 EventGhost Project <http://www.eventghost.net/>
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

import sys
import warnings

# See eg/__init__.py: comtypes' blanket Python 3.15 warning doesn't apply to
# EventGhost. Set here too so -execfile child processes are covered.
warnings.filterwarnings(
    "ignore",
    message=r"You are running 'comtypes' on Python",
    category=FutureWarning,
)

REQUIRED_PYTHON = (3, 15)


def _CheckInterpreter():
    # The native extensions in lib315/site-packages are built for exactly
    # this Python version and for 64-bit, so fail early with a clear message.
    problems = []
    if sys.version_info[:2] != REQUIRED_PYTHON:
        problems.append(
            "EventGhost requires Python %d.%d, but it was started with "
            "Python %d.%d." % (REQUIRED_PYTHON + sys.version_info[:2])
        )
    if sys.maxsize <= 2 ** 32:
        problems.append("EventGhost requires a 64-bit Python.")
    if not problems:
        return
    message = (
        "\n".join(problems) +
        "\n\nInterpreter: %s\n\nInstall Python %d.%d (64-bit), then run:\n"
        "    py -%d.%d -m pip install -r requirements.txt\n"
        "    py -%d.%d EventGhost.pyw"
        % ((sys.executable,) + REQUIRED_PYTHON * 3)
    )
    if sys.stderr is not None:
        sys.stderr.write(message + "\n")
    else:  # pythonw.exe has no console
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, message, "EventGhost", 0x10)
    sys.exit(1)


if not hasattr(sys, "frozen"):
    _CheckInterpreter()

if hasattr(sys, "frozen"):
    from os.path import dirname
    sys.path.append(dirname(sys.executable))

if len(sys.argv) > 2 and sys.argv[1] == "-execfile":
    import builtins
    import os
    import types
    filename = sys.argv[2]
    # we need a reference to the old module, otherwise we get garbage collected
    oldMainModule = sys.modules['__main__']
    # Create a new module to serve as __main__
    mainModule = types.ModuleType('__main__')
    mainModule.__file__ = filename
    mainModule.__builtins__ = builtins
    sys.modules['__main__'] = mainModule
    # Set sys.argv and the path element properly.
    sys.argv = sys.argv[2:]
    sys.path.append(os.path.dirname(filename))
    try:
        with open(filename, "rb") as f:
            source = f.read()
    except OSError:
        raise Exception("No file to run: %r" % filename)
    exec(compile(source, filename, "exec"), mainModule.__dict__)
else:
    if __name__ == "__main__":
        from multiprocessing import freeze_support
        freeze_support()
        import __main__
        __main__.isMain = True
        import eg
        eg.Main()
