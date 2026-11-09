"""
Builds EventGhost's native Python extension modules (x64, CPython 3.15).

Usually invoked through BuildAll.bat / BuildAll.py, which copies the results
to lib315/site-packages. Direct use:

    python setup.py build_ext --build-lib build\\lib

Needs setuptools and the MSVC build tools (Visual Studio 2022+ "Desktop
development with C++" incl. a Windows 10/11 SDK). DirectInput headers and
libraries (_dxJoystick) are part of the Windows SDK; the old DirectX SDK is
no longer required.
"""

from os.path import dirname, join

from setuptools import Extension, setup

HERE = dirname(__file__) or "."

COMMON_MACROS = [
    ("UNICODE", None),
    ("_UNICODE", None),
    ("_WIN32_WINNT", "0x0601"),  # Windows 7
    ("WINVER", "0x0601"),
    ("_CRT_SECURE_NO_WARNINGS", None),
]


def src(*parts):
    return join(HERE, *parts).replace("\\", "/")


EXTENSIONS = [
    Extension(
        "cFunctions",
        [
            src("cFunctions", name) for name in (
                "registry_funcs.c",
                "hooks.c",
                "keyhook.c",
                "mousehook.c",
                "utils.c",
                "win_funcs.c",
                "main.c",
            )
        ],
        define_macros=COMMON_MACROS,
        libraries=["user32", "ole32", "advapi32"],
    ),
    Extension(
        "_dxJoystick",
        [src("_dxJoystick", "_dxJoystick.cpp")],
        define_macros=COMMON_MACROS,
        libraries=["dxguid", "dinput8", "user32", "ole32"],
    ),
    Extension(
        "VistaVolEvents",
        [src("VistaVolEvents", "dllmain.cpp")],
        define_macros=COMMON_MACROS,
        libraries=["ole32", "user32"],
    ),
]

setup(
    name="EventGhostExtensions",
    version="1.0",
    ext_modules=EXTENSIONS,
)
