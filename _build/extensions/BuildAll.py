"""
Builds all native components of EventGhost for 64-bit or 32-bit Windows.

Run via BuildAll.bat, or from the Visual Studio command prompt that matches
the Python interpreter ("x64 Native Tools" or "x64_x86 Cross Tools"). It needs
Python 3.15 with setuptools:

    python BuildAll.py

Outputs:
    lib315/site-packages/cFunctions.pyd
    lib315/site-packages/_dxJoystick.pyd
    lib315/site-packages/VistaVolEvents.pyd
    lib315/site-packages/WinUsbWrapper.dll
    plugins/Task/TaskHook.dll
    plugins/RawInput/RawInputHook.dll
    plugins/MceRemote/MceIr.dll

regspy.dll (plugins/BT8x8/regspydll.dll) is not built: it needs the DScaler
source tree and its DSDrv kernel driver, which has no signed x64 version.
"""

import glob
import os
import shutil
import subprocess
import sys
import tempfile
from os.path import abspath, basename, dirname, join

HERE = abspath(dirname(__file__))
ROOT = abspath(join(HERE, "..", ".."))
SITE_PACKAGES = join(ROOT, "lib315", "site-packages")

COMMON_CFLAGS = [
    "/nologo", "/O2", "/W3", "/MT", "/GS", "/LD",
    "/DWIN32", "/D_WINDOWS", "/DNDEBUG",
    "/D_WIN32_WINNT=0x0601", "/DWINVER=0x0601",
    "/D_CRT_SECURE_NO_WARNINGS",
]

# name: (sources, extra cflags, libraries, .def file, destination)
DLLS = {
    "WinUsbWrapper.dll": (
        ["WinUsbWrapper/WinUsbWrapper.c"],
        ["/DUNICODE", "/D_UNICODE"],
        ["kernel32", "user32", "ole32", "setupapi", "winusb"],
        "WinUsbWrapper/WinUsbWrapper.def",
        SITE_PACKAGES,
    ),
    "TaskHook.dll": (
        ["TaskHook.dll/hook.cpp"],
        ["/EHsc", "/DHOOK_EXPORTS", "/DUNICODE", "/D_UNICODE"],
        ["user32"],
        None,  # exports via __declspec(dllexport)
        join(ROOT, "plugins", "Task"),
    ),
    "RawInputHook.dll": (
        ["RawInputHook.dll/RawInputHook.cpp"],
        ["/EHsc", "/DHOOK_EXPORTS", "/DUNICODE", "/D_UNICODE"],
        ["user32"],
        None,
        join(ROOT, "plugins", "RawInput"),
    ),
    "MceIr.dll": (
        ["MceIr.dll/MceIr.cpp", "MceIr.dll/IrDec.cpp", "MceIr.dll/StdAfx.cpp"],
        ["/EHsc", "/DMCEIR_EXPORTS", "/D_USRDLL"],  # ANSI build
        ["setupapi", "user32", "advapi32"],
        "MceIr.dll/MceIr.def",
        join(ROOT, "plugins", "MceRemote"),
    ),
}


def BuildExtensions():
    if sys.version_info[:2] < (3, 15):
        sys.exit("Python 3.15 is required to build the extensions.")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.check_call(
            [
                sys.executable, join(HERE, "setup.py"), "build_ext",
                "--build-lib", join(tmp, "lib"),
                "--build-temp", join(tmp, "tmp"),
            ],
            cwd=HERE,
        )
        os.makedirs(SITE_PACKAGES, exist_ok=True)
        for path in glob.glob(join(tmp, "lib", "*.pyd")):
            # cFunctions.cp315-win_amd64.pyd -> cFunctions.pyd
            name = basename(path).split(".")[0] + ".pyd"
            shutil.copy2(path, join(SITE_PACKAGES, name))
            print("->", join(SITE_PACKAGES, name))


def BuildDll(name, sources, cflags, libraries, defFile, destination):
    if shutil.which("cl") is None:
        sys.exit("cl.exe not found; run BuildAll.bat instead.")
    with tempfile.TemporaryDirectory() as tmp:
        cmd = (
            ["cl"] + COMMON_CFLAGS + cflags +
            [join(HERE, src) for src in sources] +
            ["/Fo" + tmp + "\\", "/Fe" + join(tmp, name), "/link"] +
            [lib + ".lib" for lib in libraries]
        )
        if defFile:
            cmd.append("/DEF:" + join(HERE, defFile))
        subprocess.check_call(cmd, cwd=tmp)
        os.makedirs(destination, exist_ok=True)
        shutil.copy2(join(tmp, name), join(destination, name))
        print("->", join(destination, name))


def Main():
    BuildExtensions()
    for name, args in DLLS.items():
        BuildDll(name, *args)


if __name__ == "__main__":
    Main()
