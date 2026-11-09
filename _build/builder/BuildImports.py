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
Builds a file that would import all used modules.

This way we trick PyInstaller into including all standard library modules and
some more packages and modules, so that plugins (which aren't frozen) can use
them at runtime.
"""

import os
import sys
import warnings
from os.path import join

# Local imports
import builder

MODULES_TO_IGNORE = [
    "__hello__",
    "__phello__",
    "_pyrepl",
    "antigravity",
    "Crypto.SelfTest",
    "ensurepip",
    "idlelib",
    "lib2to3",
    "pip",
    "this",
    "tkinter",
    "turtle",
    "turtledemo",
    "unittest",
    "venv",
    "win32com.propsys.propsys",
    "wx.build.config",
    "wx.lib.graphics",
    "wx.lib.rpcMixin",
    "wx.lib.wxcairo",
]

HEADER = """\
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

#-----------------------------------------------------------------------------
# This file was automatically created by the BuildImports.py script.
# Don't try to edit this file yourself.
#
# It is never executed. PyInstaller analyses it (it's passed as a hidden
# import), so every module imported here gets frozen into EventGhost.exe.
#-----------------------------------------------------------------------------
# flake8: noqa
# pylint: skip-file
"""


class BuildImports(builder.Task):
    description = "Build Imports.py"

    def Setup(self):
        self.outFileName = join(self.buildSetup.pyVersionDir, "Imports.py")
        if self.buildSetup.showGui:
            if os.path.exists(self.outFileName):
                self.activated = False
        else:
            self.activated = bool(self.buildSetup.args.build)

    def DoTask(self):
        """
        Starts the actual work.
        """
        buildSetup = self.buildSetup
        MODULES_TO_IGNORE.extend(buildSetup.excludeModules)

        pyDir = sys.base_prefix
        stdLibModules = (
            FindModulesInPath(join(pyDir, "DLLs"), "", True) +
            FindModulesInPath(join(pyDir, "Lib"), "", True)
        )

        foundTopLevel = {module.split(".")[0] for module in stdLibModules}
        notFoundModules = []
        for module in sorted(sys.stdlib_module_names):
            if module in foundTopLevel:
                continue
            if module in sys.builtin_module_names:
                continue
            if ShouldBeIgnored(module) or module.startswith("_"):
                continue
            notFoundModules.append(module)
        if notFoundModules:
            print("    Standard library modules not found in scan:")
            for module in notFoundModules:
                print("       ", module)

        with open(self.outFileName, "w", encoding="utf-8") as outfile:
            outfile.write(HEADER)
            for module in stdLibModules:
                outfile.write("import %s\n" % module)
            for package in buildSetup.includeModules:
                outfile.write("\n# modules found for package '%s'\n" % package)
                for module in GetPackageModules(package):
                    outfile.write("import %s\n" % module)
            outfile.write("\n")


class DummyStdOut:
    """
    Just a dummy stdout implementation, that suppresses all output.
    """
    encoding = "utf-8"

    def write(self, data):
        return len(data)

    def flush(self):
        pass

    def isatty(self):
        return False


def FindModulesInPath(path, prefix="", includeDeprecated=False):
    """
    Find modules and packages for a given filesystem path.
    """
    if prefix:
        prefix += "."
    print("    Scanning:", path)
    modules = []
    for root, dirs, files in os.walk(path):
        package = root[len(path) + 1:].replace("\\", ".")
        package = prefix + package
        for directory in dirs[:]:
            if (
                directory == "__pycache__" or
                not os.path.exists(join(root, directory, "__init__.py")) or
                ShouldBeIgnored(package + "." + directory)
            ):
                dirs.remove(directory)
        if ShouldBeIgnored(package) or package.rfind(".test") > 0:
            dirs[:] = []
            continue
        if package != prefix:
            isOk, eType, eMesg = TestImport(package)
            if isOk:
                modules.append(package)
            package += "."
        for filename in sorted(files):
            name, extension = os.path.splitext(filename)
            if extension.lower() not in (".py", ".pyd"):
                continue
            # strip the ABI tag of extension modules (foo.cp315-win_amd64)
            name = name.split(".")[0]
            moduleName = package + name
            if moduleName in modules:
                continue
            if ShouldBeIgnored(moduleName) or moduleName.endswith(".__init__"):
                continue
            if name.startswith("_test") or name == "__main__":
                continue
            isOk, eType, eMesg = TestImport(moduleName, includeDeprecated)
            if not isOk:
                if not eType == "DeprecationWarning":
                    print("       ", moduleName, eType, eMesg)
                continue
            modules.append(moduleName)
    return modules


def GetPackageModules(package):
    """
    Returns a list with all modules of the package.
    """
    moduleList = []
    tail = join("Lib", "site-packages", package) + ".pth"
    pthPaths = [join(sys.prefix, tail)]
    if sys.base_prefix != sys.prefix:
        pthPaths.append(join(sys.base_prefix, tail))
    for pthPath in pthPaths:
        if os.path.exists(pthPath):
            for path in ReadPth(pthPath):
                moduleList.extend(FindModulesInPath(path))
            break
    else:
        try:
            mod = __import__(package)
        except ImportError as exc:
            print("    WARNING: can't import package %s: %s" % (package, exc))
            return moduleList
        moduleList.append(package)
        if not hasattr(mod, "__path__"):
            return moduleList
        for path in list(mod.__path__):
            moduleList.extend(FindModulesInPath(path, package))
    return moduleList


def ReadPth(path):
    """
    Read a .PTH file and return the paths inside as a list
    """
    result = []
    with open(path, encoding="utf-8") as pthFile:
        for line in pthFile:
            line = line.strip()
            if not line or line.startswith(("#", "import ", "import\t")):
                continue
            result.append(join(os.path.dirname(path), line))
    return result


def ShouldBeIgnored(moduleName):
    """
    Return True if the supplied module should be ignored, because it is a
    module or submodule in MODULES_TO_IGNORE.
    """
    moduleParts = moduleName.split(".")
    modulePartsLength = len(moduleParts)
    for module in MODULES_TO_IGNORE:
        ignoreParts = module.split(".")
        ignorePartsLength = len(ignoreParts)
        if ignorePartsLength > modulePartsLength:
            continue
        if moduleParts[:ignorePartsLength] == ignoreParts:
            return True
    return False


def TestImport(moduleName, includeDeprecated=False):
    """
    Test if the given module can be imported without error.
    """
    oldStdOut = sys.stdout
    oldStdErr = sys.stderr
    sys.stdout = DummyStdOut()
    sys.stderr = DummyStdOut()
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", DeprecationWarning)
            __import__(moduleName)
        return (True, "", "")
    except DeprecationWarning as exc:
        return includeDeprecated, "DeprecationWarning", str(exc)
    except ImportError as exc:
        return False, "ImportError", str(exc)
    except SyntaxError as exc:
        return False, "SyntaxError", str(exc)
    except BaseException as exc:  # SystemExit etc. from odd modules
        return False, type(exc).__name__, str(exc)
    finally:
        sys.stdout = oldStdOut
        sys.stderr = oldStdErr
