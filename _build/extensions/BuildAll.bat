@echo off
rem Builds all native EventGhost components (x64).
rem Usage: BuildAll.bat [path\to\python.exe]
rem The Python must be 3.15 x64 with setuptools installed.
setlocal
set PYTHON=%~1
if "%PYTHON%"=="" set PYTHON=python

where cl >nul 2>nul
if errorlevel 1 (
    for /f "usebackq delims=" %%i in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VSINSTALL=%%i
)
if defined VSINSTALL call "%VSINSTALL%\VC\Auxiliary\Build\vcvars64.bat"

pushd "%~dp0"
"%PYTHON%" BuildAll.py
set RESULT=%ERRORLEVEL%
popd
exit /b %RESULT%
