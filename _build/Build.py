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
This script creates the EventGhost setup installer.
"""

from os.path import dirname, exists, join

# Local imports
import builder
from builder.Utils import CaseInsensitiveList, ListDir

SKIP_IF_UNCHANGED = CaseInsensitiveList(
    r"plugins\Task\TaskHook.dll",
)

class MyBuilder(builder.Builder):
    name = "EventGhost"
    description = "EventGhost Automation Tool"
    companyName = "EventGhost Project"
    copyright = "Copyright © 2005-2020 EventGhost Project"
    mainScript = "EventGhost.pyw"

    # Packages that are frozen completely (with all their submodules), so
    # that plugins can use them at runtime. The eg package and the plugins
    # themselves are not frozen; they are installed as source files.
    includeModules = [
        "agithub",
        "asynchat",
        "asyncore",
        "certifi",
        "charset_normalizer",
        "commonmark",
        "comtypes",
        "Crypto",
        "curl",
        "docutils",
        "greenlet",
        "idna",
        "jinja2",
        "markupsafe",
        "packaging",
        "PIL",
        "pycurl",
        "pythoncom",
        "pywin32",  # all modules listed in pywin32.pth (win32, win32/lib)
        "pywintypes",
        "qrcode",
        "requests",
        "serial",
        "tornado",
        "urllib3",
        "websocket",
        "win32com",
        "win32comext",
        "wx",
    ]

    excludeModules = [
        "eg",
        # build-only packages (requirements-build.txt) that would otherwise
        # be pulled in through optional imports
        "alabaster",
        "babel",
        "bcrypt",
        "cryptography",
        "invoke",
        "nacl",
        "paramiko",
        "sphinx",
        "_tkinter",
        "comtypes.gen",
        "curses",
        "idlelib",
        "lib2to3",
        "numpy",  # only needed by wx.lib.floatcanvas/plot
        "PIL.ImageQt",
        "PIL.ImageTk",
        "PIL._imagingtk",
        "pip",
        "PyInstaller",
        "pythonwin",
        "pywin",
        "setuptools",
        "test",
        "tkinter",
        "turtle",
        "turtledemo",
        "win32com.axdebug",
        "win32com.axscript",
        "win32com.demos",
        "win32com.gen_py",
        "win32comext.axdebug",
        "win32comext.axscript",
        "wx.lib.floatcanvas",  # needs NumPy
        "wx.lib.iewin",
        "wx.lib.pdfviewer",
        "wx.lib.pdfwin",
        "wx.lib.plot",  # needs NumPy
        "wx.lib.pubsub",
        "wx.lib.vtk",
        "wx.lib.wxcairo",
    ]

    def BuildInstaller(self):
        """
        Create and compile the Inno Setup installer script.
        """
        from builder.InnoSetup import InnoInstaller
        inno = InnoInstaller(self)

        for filename, prefix in self.GetSetupFiles():
            inno.AddFile(
                join(self.sourceDir, filename),
                dirname(filename),
                ignoreversion=(filename not in SKIP_IF_UNCHANGED),
                prefix=prefix
            )
        if exists(join(self.outputDir, "CHANGELOG.md")):
            inno.AddFile(join(self.outputDir, "CHANGELOG.md"))
        else:
            inno.AddFile(join(self.sourceDir, "CHANGELOG.md"))
        # py.exe and pyw.exe are listed in "Root Includes.txt".
        inno.AddFile(
            join(self.tmpDir, "VersionInfo.py"),
            destDir="eg\\Classes"
        )
        # The CHM help is optional (HTML Help Workshop is no longer
        # distributed by Microsoft); only add a shortcut if it was built.
        if exists(join(self.sourceDir, "EventGhost.chm")):
            self.helpIconLine = (
                'Name: "{group}\\EventGhost Help"; '
                'Filename: "{app}\\EventGhost.chm"'
            )
        else:
            print("WARNING: EventGhost.chm not found, help is not included.")
            self.helpIconLine = ""
        # No Visual C++ redistributable is installed anymore (the old
        # vcredist_x86.exe was for the 32-bit VC 2008 runtime of Python 2.7).
        # PyInstaller ships the x64 VC runtime DLLs of Python itself
        # (vcruntime140.dll, vcruntime140_1.dll) in the lib folder.

        inno.ExecuteInnoSetup()

    def GetSetupFiles(self):
        """
        Return all files needed by the installer.

        The code scans for all files in the working copy and adds
        them to the list, except if a "noinstall" property is set for the file
        or a parent directory of the file.

        Plugins with a "noinclude" file are also skipped.
        """
        files = set(ListDir(self.sourceDir, [], fullpath=False))
        with open(
            join(self.pyVersionDir, "Root Includes.txt"), encoding="utf-8"
        ) as f:
            rootIncludes = CaseInsensitiveList(*f.read().strip().split("\n"))

        noincludes = [".", "_"]
        coreplugins = []
        for f in files.copy():
            if f.endswith("noinclude"):
                noincludes.append(f.replace("noinclude", ""))
            elif f.endswith("core-plugin"):
                coreplugins.append(f.replace("core-plugin", ""))
                files.remove(f)

        installFiles = []
        for f in files:
            if not f.startswith(tuple(noincludes)):
                if f.count("\\") == 0 and f not in rootIncludes:
                    pass
                else:
                    #if f.startswith(tuple(coreplugins)):
                    installFiles.append([f, "{app}"])
                    #else:
                    #    # Install to ProgramData\EventGhost\plugins
                    #    installFiles.append([f,
                    #        "{commonappdata}\\%s" % self.appName])

        return installFiles


MyBuilder().Start()
