This directory contains the native (C/C++) components of EventGhost.
They target 64-bit Windows and CPython 3.15 (x64).

Python extension modules (built with setuptools, see setup.py):

- cFunctions.pyd
    Functions needed by the program core: window enumeration, window
    text/class, process names, registry enumeration, low-level keyboard
    and mouse hooks and idle detection.

- _dxJoystick.pyd
    Needed by the Joystick plugin to access the hardware through
    DirectInput 8. Headers/libraries come from the Windows SDK.

- VistaVolEvents.pyd
    Core Audio master volume / mute access and change notifications
    (System plugin, eg.WinApi.SoundMixer).

Plain DLLs loaded through ctypes (built with cl.exe by BuildAll.py):

- WinUsbWrapper.dll   -> lib315/site-packages (eg.WinUsb)
- TaskHook.dll        -> plugins/Task
- RawInputHook.dll    -> plugins/RawInput
- MceIr.dll           -> plugins/MceRemote

- regspy.dll (plugins/BT8x8/regspydll.dll) is not built automatically. It
  needs the DScaler source tree (see regspy.dll/regspydll.cpp) and the
  DScaler DSDrv kernel driver, for which no signed x64 driver exists.

Building everything:

    BuildAll.bat C:\path\to\python.exe

needs Visual Studio 2022 or newer with the "Desktop development with C++"
workload (MSVC x64 tools + Windows 10/11 SDK) and a Python 3.15 x64
interpreter with setuptools installed. BuildAll.bat sets up the x64 MSVC
environment through vswhere/vcvars64.bat if cl.exe is not on PATH.

Notes for 64-bit:
- Global hook DLLs (TaskHook, RawInputHook) are only injected into 64-bit
  processes; Windows runs the hooks for 32-bit processes in the context of
  EventGhost's hooking thread instead.
- Handles (HWND, HKEY, ...) are passed to/from Python as int.
