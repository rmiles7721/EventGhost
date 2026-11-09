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

import os
import shutil
import winreg
from os.path import abspath, exists, join

# Local imports
from builder.Utils import StartProcess

INNO_UNINSTALL_KEY = (
    "SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Inno Setup 6_is1"
)

# Exceptions
class InnoSetupError(Exception):
    pass

class InnoInstaller:
    """
    Helper class to create Inno Setup installers more easily.
    """
    def __init__(self, buildSetup):
        self.innoSections = {}
        self.buildSetup = buildSetup

    def Add(self, section, line):
        """
        Adds a line to the INI section.
        """
        if section not in self.innoSections:
            self.innoSections[section] = []
        self.innoSections[section].append(line)

    def AddFile(
        self, source, destDir="", destName=None, ignoreversion=True,
        prefix="{app}"
    ):
        """
        Adds a file to the [Files] section.
        """
        line = 'Source: "{}"; DestDir: "{}\\{}"'.format(
            abspath(source), prefix, destDir
        )
        if destName is not None:
            line += '; DestName: "%s"' % destName
        if ignoreversion:
            line += '; Flags: ignoreversion'
        self.Add("Files", line)

    def ExecuteInnoSetup(self):
        """
        Finishes the setup, writes the Inno Setup script and calls the
        Inno Setup compiler.
        """
        with open(
            join(self.buildSetup.dataDir, "InnoSetup.template"),
            encoding="utf-8"
        ) as f:
            innoScriptTemplate = f.read()
        innoScriptPath = join(self.buildSetup.tmpDir, "Setup.iss")
        templateDict = dict(self.buildSetup.__dict__)
        # Inno Setup reads UTF-8 scripts if they start with a BOM.
        with open(innoScriptPath, "w", encoding="utf-8-sig") as issFile:
            issFile.write(innoScriptTemplate % templateDict)
            for section, lines in self.innoSections.items():
                issFile.write("[%s]\n" % section)
                for line in lines:
                    issFile.write("%s\n" % line)

        compiler = GetInnoCompilerPath()
        if not compiler:
            raise InnoSetupError("Inno Setup compiler (ISCC.exe) not found")
        if not (StartProcess(compiler, innoScriptPath, "/Q") == 0):
            raise InnoSetupError("Inno Setup compiler failed")


def GetInnoCompilerPath():
    """
    Return the path of ISCC.exe of Inno Setup 6, or None if not found.
    """
    candidates = []
    for root, flags in (
        (winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_32KEY),
        (winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_64KEY),
        (winreg.HKEY_CURRENT_USER, 0),
    ):
        try:
            with winreg.OpenKey(
                root, INNO_UNINSTALL_KEY, 0, winreg.KEY_READ | flags
            ) as key:
                candidates.append(
                    winreg.QueryValueEx(key, "InstallLocation")[0]
                )
        except OSError:
            pass
    for envVar in ("PROGRAMFILES(X86)", "PROGRAMFILES", "LOCALAPPDATA"):
        if envVar in os.environ:
            base = os.environ[envVar]
            if envVar == "LOCALAPPDATA":
                base = join(base, "Programs")
            candidates.append(join(base, "Inno Setup 6"))

    for installPath in candidates:
        path = join(installPath, "ISCC.exe")
        if exists(path):
            return path
    return shutil.which("ISCC.exe")
