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
Freeze EventGhost with PyInstaller.

This replaces the former py2exe based BuildLibrary/BuildInterpreters tasks.
PyInstaller creates a "one-dir" bundle with three executables that share one
contents directory (named lib%(pyVersionStr)s like the former py2exe library
folder):

    EventGhost.exe      the windowed main program (EventGhost.pyw)
    py.exe              console Python interpreter (_build/data/py.py)
    pyw.exe             windowed Python interpreter (_build/data/py.py)
    lib315\\            python315.dll, base_library.zip, extension modules ...

The eg package and the plugins are NOT frozen. They are shipped as source
files next to EventGhost.exe and imported from there at runtime, together with
the native extensions in lib315\\site-packages (which is tracked in git and
left untouched by this task). To make the whole standard library and the
packages in MyBuilder.includeModules available to plugins, the generated
Imports.py (see BuildImports.py) is passed to PyInstaller as hidden import.
"""

import os
import shutil
import sys
from os.path import exists, isdir, join

# Local imports
import builder
from builder.Utils import BuildError, StartProcess

SPEC_TEMPLATE = '''\
# -*- mode: python -*-
# This file was automatically created by BuildLibrary.py. Don't edit it.

EXCLUDES = {excludes!r}
HIDDEN_IMPORTS = {hiddenImports!r}
PATHEX = {pathex!r}
CONTENTS_DIR = {contentsDir!r}
MANIFEST = {manifest!r}
VERSION_FILE = {versionFile!r}
ICONS = {icons!r}

egAnalysis = Analysis(
    [{mainScript!r}],
    pathex=PATHEX,
    hiddenimports=HIDDEN_IMPORTS,
    excludes=EXCLUDES,
    runtime_hooks=[{runtimeHook!r}],
)
pyAnalysis = Analysis(
    [{pyScript!r}],
    pathex=PATHEX,
    hiddenimports=HIDDEN_IMPORTS,
    excludes=EXCLUDES,
)
egPyz = PYZ(egAnalysis.pure)
pyPyz = PYZ(pyAnalysis.pure)

commonExeOptions = dict(
    exclude_binaries=True,
    contents_directory=CONTENTS_DIR,
    manifest=MANIFEST,
    version=VERSION_FILE,
    upx=False,
)
egExe = EXE(
    egPyz,
    egAnalysis.scripts,
    [],
    name={name!r},
    console=False,
    icon=ICONS,
    **commonExeOptions
)
pyExe = EXE(
    pyPyz,
    pyAnalysis.scripts,
    [],
    name="py",
    console=True,
    icon=ICONS[:1],
    **commonExeOptions
)
pywExe = EXE(
    pyPyz,
    pyAnalysis.scripts,
    [],
    name="pyw",
    console=False,
    icon=ICONS[:1],
    **commonExeOptions
)
COLLECT(
    egExe,
    pyExe,
    pywExe,
    egAnalysis.binaries,
    egAnalysis.datas,
    pyAnalysis.binaries,
    pyAnalysis.datas,
    name="dist",
    upx=False,
)
'''

VERSION_TEMPLATE = '''\
VSVersionInfo(
    ffi=FixedFileInfo(
        filevers={version!r},
        prodvers={version!r},
        mask=0x3f,
        flags=0x0,
        OS=0x40004,
        fileType=0x1,
        subtype=0x0,
        date=(0, 0),
    ),
    kids=[
        StringFileInfo([
            StringTable("040904B0", [
                StringStruct("CompanyName", {companyName!r}),
                StringStruct("FileDescription", {description!r}),
                StringStruct("FileVersion", {versionStr!r}),
                StringStruct("InternalName", {name!r}),
                StringStruct("LegalCopyright", {copyright!r}),
                StringStruct("OriginalFilename", {name!r} + ".exe"),
                StringStruct("ProductName", {name!r}),
                StringStruct("ProductVersion", {versionStr!r}),
            ])
        ]),
        VarFileInfo([VarStruct("Translation", [1033, 1200])]),
    ],
)
'''


class BuildLibrary(builder.Task):
    description = "Freeze EventGhost.exe, py.exe, pyw.exe and lib%d%d" % (
        sys.version_info[0:2]
    )

    def Setup(self):
        if self.buildSetup.showGui:
            if exists(join(self.buildSetup.sourceDir, "EventGhost.exe")):
                self.activated = False
        else:
            self.activated = bool(self.buildSetup.args.build)

    def DoTask(self):
        """
        Build the executables and the library folder with PyInstaller.
        """
        buildSetup = self.buildSetup
        workDir = join(buildSetup.tmpDir, "pyinstaller")
        distDir = join(workDir, "dist")
        os.makedirs(workDir, exist_ok=True)

        versionFile = join(workDir, "version_info.txt")
        with open(versionFile, "w", encoding="utf-8") as f:
            f.write(VERSION_TEMPLATE.format(
                version=GetNumericVersion(buildSetup.appVersionInfo),
                versionStr=buildSetup.appVersion,
                name=buildSetup.name,
                description=buildSetup.description,
                companyName=buildSetup.companyName,
                copyright=buildSetup.copyright,
            ))

        with open(
            join(buildSetup.pyVersionDir, "Manifest.xml"), encoding="utf-8"
        ) as f:
            manifest = f.read()

        icons = [
            path for path in (
                join(buildSetup.docsDir, "_static", "arrow.ico"),
                join(buildSetup.docsDir, "_static", "ghost.ico"),
            ) if exists(path)
        ]

        hiddenImports = []
        if exists(join(buildSetup.pyVersionDir, "Imports.py")):
            hiddenImports.append("Imports")
        else:
            print(
                "WARNING: Imports.py not found, the standard library will "
                "only be partially included."
            )

        specPath = join(workDir, "EventGhost.spec")
        with open(specPath, "w", encoding="utf-8") as f:
            f.write(SPEC_TEMPLATE.format(
                excludes=list(buildSetup.excludeModules),
                hiddenImports=hiddenImports,
                pathex=[buildSetup.pyVersionDir],
                contentsDir=buildSetup.libraryName,
                manifest=manifest,
                versionFile=versionFile,
                icons=icons,
                mainScript=join(buildSetup.sourceDir, buildSetup.mainScript),
                pyScript=join(buildSetup.dataDir, "py.py"),
                runtimeHook=join(
                    buildSetup.dataDir, "PyInstallerRuntimeHook.py"
                ),
                name=buildSetup.name,
            ))

        args = [
            sys.executable, "-m", "PyInstaller",
            "--noconfirm",
            "--clean",
            "--log-level", "INFO" if buildSetup.args.verbose else "WARN",
            "--distpath", workDir,
            "--workpath", join(workDir, "build"),
            specPath,
        ]
        if StartProcess(*args) != 0:
            raise BuildError("PyInstaller failed, see the log for details.")

        InstallFrozenApp(distDir, buildSetup.sourceDir, buildSetup.libraryDir)


def CleanLibraryDir(libraryDir):
    """
    Remove everything a previous build put into the library folder, but keep
    the (version controlled) site-packages folder.
    """
    if not exists(libraryDir):
        return
    for name in os.listdir(libraryDir):
        if name.lower() == "site-packages":
            continue
        path = join(libraryDir, name)
        if isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def GetNumericVersion(versionInfo):
    """
    Return a 4-tuple of ints for the Windows version resource.
    """
    parts = []
    for part in tuple(versionInfo)[:3]:
        try:
            parts.append(int(part))
        except (TypeError, ValueError):
            parts.append(0)
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts) + (0,)


def InstallFrozenApp(distDir, sourceDir, libraryDir):
    """
    Move the PyInstaller output into the source tree, so the working copy
    can be run like an installed EventGhost (and packaged by Inno Setup).
    """
    contentsDirName = os.path.basename(libraryDir)
    CleanLibraryDir(libraryDir)
    for name in os.listdir(distDir):
        src = join(distDir, name)
        if name.lower() == contentsDirName.lower():
            shutil.copytree(src, libraryDir, dirs_exist_ok=True)
        elif isdir(src):
            shutil.copytree(src, join(sourceDir, name), dirs_exist_ok=True)
        else:
            shutil.copy2(src, join(sourceDir, name))
