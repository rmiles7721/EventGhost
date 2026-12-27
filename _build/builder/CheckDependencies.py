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

import importlib.metadata
import os
import re
import sys
import winreg
from os.path import basename, exists, expandvars, join

# Local imports
from builder import VirtualEnv
from builder.InnoSetup import GetInnoCompilerPath
from builder.Utils import (
    GetEnvironmentVar, GetHtmlHelpCompilerPath, Is64bitInterpreter, IsAdmin,
    StartProcess, WrapText,
)

MIN_PYTHON = "3.15"
SOURCE_DIR = os.path.abspath(join(os.path.dirname(__file__), "..", ".."))
REQUIREMENTS = join(SOURCE_DIR, "requirements.txt")
REQUIREMENTS_64BIT = join(SOURCE_DIR, "requirements-64bit.txt")
BUILD_REQUIREMENTS = join(SOURCE_DIR, "_build", "requirements-build.txt")

# Build requirements that are only needed for some command line tasks.
NEEDED_FOR = {
    "pyinstaller": ("build",),
    "sphinx": ("package", "docs"),
    "paramiko": ("release", "sync", "docs"),
}


# Exceptions
class MissingChocolatey(Exception):
    pass
class MissingDependency(Exception):
    pass
class MissingInstallMethod(Exception):
    pass
class MissingPip(Exception):
    pass
class MissingPowerShell(Exception):
    pass
class WrongVersion(Exception):
    pass


class DependencyBase:
    #name = None
    #version = None
    exact = False
    package = None  # Chocolatey package name
    pip = None      # pip requirement specifier
    url = None
    # Only needed for these command line tasks (None means always needed).
    # In GUI mode all dependencies are needed.
    neededFor = None

    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

    def Check(self):
        raise NotImplementedError

    def IsNeeded(self, buildSetup):
        if self.neededFor is None or buildSetup.showGui:
            return True
        return any(getattr(buildSetup.args, arg) for arg in self.neededFor)


class GitDependency(DependencyBase):
    name = "Git"
    version = "2.8.0"
    package = "git"
    url = "https://git-scm.com/download/win"

    def Check(self):
        if not (os.system('"%s" --version >NUL 2>NUL' % GetGitPath()) == 0):
            raise MissingDependency


class HtmlHelpWorkshopDependency(DependencyBase):
    name = "HTML Help Workshop"
    version = "1.32"
    package = "html-help-workshop"
    url = (
        "https://web.archive.org/web/2016/https://download.microsoft.com/"
        "download/0/A/9/0A939EF6-E31C-430F-A3DF-DFAE7960D564/htmlhelp.exe"
    )
    # optional: without it the installer is built without the CHM help
    neededFor = ()

    def Check(self):
        if not GetHtmlHelpCompilerPath():
            raise MissingDependency


class InnoSetupDependency(DependencyBase):
    name = "Inno Setup"
    version = "6.3.0"  # needed for "x64compatible"
    package = "innosetup"
    url = "https://jrsoftware.org/isdl.php"
    neededFor = ("package",)

    def Check(self):
        if not GetInnoCompilerPath():
            raise MissingDependency


class PackageDependency(DependencyBase):
    """
    A Python package (distribution) installed with pip.
    """
    def Check(self):
        try:
            version = importlib.metadata.version(self.name)
        except importlib.metadata.PackageNotFoundError:
            raise MissingDependency
        if self.exact:
            if CompareVersion(version, self.version) != 0:
                raise WrongVersion
        elif CompareVersion(version, self.version) < 0:
            raise WrongVersion


class PythonDependency(DependencyBase):
    name = "Python"
    version = MIN_PYTHON
    url = "https://www.python.org/downloads/windows/"

    def Check(self):
        actual = "%d.%d.%d" % sys.version_info[:3]
        if CompareVersion(actual, self.version) < 0:
            raise WrongVersion


class VCRuntimeDependency(DependencyBase):
    """
    The Microsoft Visual C++ 2015-2022 runtime. wxPython needs
    msvcp140.dll, which isn't part of its wheel. PyInstaller copies the DLLs
    from the build machine into the frozen application, so they have to be
    installed here. (The old vcredist_x86.exe for VC 2008 is obsolete.)
    """
    name = "Microsoft Visual C++ 2015-2022 Redistributable (%s)" % (
        "x64" if Is64bitInterpreter() else "x86"
    )
    version = "14.0"
    package = "vcredist140"
    url = "https://aka.ms/vs/17/release/vc_redist.%s.exe" % (
        "x64" if Is64bitInterpreter() else "x86"
    )
    neededFor = ("build", "package")

    def Check(self):
        dlls = ["msvcp140.dll", "vcruntime140.dll"]
        if Is64bitInterpreter():
            arch, view = "x64", winreg.KEY_WOW64_64KEY
            dlls.append("vcruntime140_1.dll")  # exists only for x64
        else:
            arch, view = "x86", winreg.KEY_WOW64_32KEY
        subkey = r"SOFTWARE\Microsoft\VisualStudio\14.0\VC\Runtimes" + "\\" + arch
        try:
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE, subkey, 0,
                winreg.KEY_READ | view
            ) as key:
                installed = winreg.QueryValueEx(key, "Installed")[0]
        except OSError:
            installed = 0
        system32 = join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
        if not installed or not all(exists(join(system32, n)) for n in dlls):
            raise MissingDependency


def ReadRequirements(path):
    """
    Read a pip requirements file and return a list of PackageDependency.
    Only simple "name==version" / "name>=version" lines are supported.
    """
    deps = []
    if not exists(path):
        return deps
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            if not line or line.startswith("-"):
                continue
            match = re.match(
                r"^([A-Za-z0-9_.\-]+)\s*(==|>=|~=)?\s*([^\s;,]+)?", line
            )
            if not match:
                continue
            name, op, version = match.groups()
            deps.append(PackageDependency(
                name=name,
                version=version or "0",
                exact=False,  # newer versions are accepted
                pip=line,
                neededFor=NEEDED_FOR.get(name.lower()),
            ))
    return deps


def GetDependencies():
    deps = []
    names = set()
    for dep in (
        [PythonDependency()] +
        ReadRequirements(REQUIREMENTS) +
        (ReadRequirements(REQUIREMENTS_64BIT) if Is64bitInterpreter() else []) +
        ReadRequirements(BUILD_REQUIREMENTS) +
        [
            #GitDependency(),
            VCRuntimeDependency(),
            HtmlHelpWorkshopDependency(),
            InnoSetupDependency(),
        ]
    ):
        if dep.name.lower() not in names:
            names.add(dep.name.lower())
            deps.append(dep)
    return deps


DEPENDENCIES = GetDependencies()


def CheckDependencies(buildSetup):
    failedDeps = []
    optionalDeps = []

    for dep in DEPENDENCIES:
        dep.buildSetup = buildSetup
        try:
            dep.Check()
        except (WrongVersion, MissingDependency):
            if dep.IsNeeded(buildSetup):
                failedDeps.append(dep)
            else:
                optionalDeps.append(dep)

    for dep in optionalDeps:
        print(WrapText(
            "WARNING: %s %s is not installed (only needed for other tasks)."
            % (dep.name, dep.version)
        ))

    if failedDeps and buildSetup.args.make_env and not os.environ.get("_REST"):
        if not VirtualEnv.Running():
            if not VirtualEnv.Exists():
                print("Creating our virtual environment...")
                CreateVirtualEnv()
                print("")
            VirtualEnv.Activate()

        for dep in failedDeps[:]:
            if isinstance(dep, PythonDependency):
                continue
            if dep.package and not IsAdmin():
                print(WrapText(
                    "ERROR: Can't install %s from a command prompt without "
                    "administrative privileges." % dep.name
                ))
                continue
            print("Installing %s..." % dep.name)
            try:
                if InstallDependency(dep):
                    failedDeps.remove(dep)
                else:
                    print("ERROR: Installation of %s failed!" % dep.name)
            except MissingChocolatey:
                print(WrapText(
                    "ERROR: To complete installation of this package, I need "
                    "package manager Chocolatey, which wasn't found and "
                    "couldn't be installed automatically. Please install it "
                    "by hand and try again."
                ))
            except MissingPip:
                print(WrapText(
                    "ERROR: To complete installation of this package, I need "
                    "package manager pip, which wasn't found. Note that "
                    "all versions of Python capable of building EventGhost "
                    "come bundled with pip, so please install a supported "
                    "version of Python and try again."
                ))
            except MissingPowerShell:
                print(WrapText(
                    "ERROR: To complete installation of this package, I need "
                    "package manager Chocolatey, which can't be installed "
                    "without PowerShell. Please install PowerShell by hand "
                    "and try again."
                ))
            except MissingInstallMethod:
                print("ERROR: Don't know how to install %s." % dep.name)
            print("")
        VirtualEnv.Restart()

    if failedDeps:
        print(WrapText(
            "Before we can continue, the following dependencies must "
            "be installed:"
        ))
        print("")
        for dep in failedDeps:
            print("  *", dep.name, dep.version)
            if dep.url:
                print("    Link:", dep.url)
            print("")
        print(WrapText(
            "Python packages can be installed via `pip install -r "
            "requirements.txt -r _build\\requirements-build.txt`. All other "
            "dependencies will need to be installed manually or via "
            "Chocolatey <https://chocolatey.org/>."
        ))
        if not buildSetup.args.make_env:
            print("")
            print(WrapText(
                "Alternately, I can try to create a virtual environment for "
                "you that satisfies all Python dependencies via `%s %s "
                "--make-env` (run it from a command prompt with "
                "administrative privileges to also install the other "
                "dependencies with Chocolatey)."
                % (basename(sys.executable).split(".")[0], sys.argv[0])
            ))
    return not failedDeps


def Choco(*args):
    choco = GetChocolateyPath()
    if not choco:
        try:
            if not (StartProcess(
                "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                "-Command", "iex ((new-object net.webclient).DownloadString"
                "('https://community.chocolatey.org/install.ps1'))"
            ) == 0):
                raise MissingChocolatey
        except OSError:
            raise MissingPowerShell

    choco = GetChocolateyPath()
    args = list(args) + ["-f", "-y"]
    return (StartProcess(choco, *args) == 0)


def CompareVersion(actualVersion, wantedVersion):
    """
    Compare two version strings numerically, part by part.
    Return -1, 0 or 1 if actualVersion is lower, equal or higher.
    """
    def ToInt(part):
        digits = re.match(r"\d*", part).group()
        return int(digits) if digits else 0

    wantedParts = wantedVersion.split(".")
    actualParts = actualVersion.split(".")
    numParts = min(len(wantedParts), len(actualParts))
    for i in range(numParts):
        wantedPart = ToInt(wantedParts[i])
        actualPart = ToInt(actualParts[i])
        if wantedPart > actualPart:
            return -1
        elif wantedPart < actualPart:
            return 1
    return 0


def CreateVirtualEnv():
    """
    Create a venv (based on the running Python 3.15) for the build.
    """
    result = (StartProcess(
        sys.executable, "-m", "venv", VirtualEnv.PATH,
    ) == 0)

    # Start in build folder when virtualenv activated manually.
    with open(join(VirtualEnv.PATH, ".project"), "w", encoding="utf-8") as f:
        f.write(os.getcwd())

    return result


def DownloadFile(url, path="%TEMP%"):
    import urllib.request
    file = expandvars(join(path, basename(url.split("?")[0])))
    with urllib.request.urlopen(url) as response, open(file, "wb") as f:
        while True:
            chunk = response.read(16384)
            if not chunk:
                break
            f.write(chunk)
    return file


def GetChocolateyPath():
    path = join(
        GetEnvironmentVar("ChocolateyInstall"),
        "bin",
        "choco.exe",
    )
    return path if exists(path) else ""


def GetGitPath():
    path = ""
    for p in GetEnvironmentVar("PATH").split(os.pathsep):
        if "\\Git\\" in p:
            path = join(p, "git.exe")
    return path if exists(path) else ""


def InstallDependency(dep):
    if dep.pip:
        return Pip("install", dep.pip)
    elif dep.package:
        args = []
        if dep.exact:
            args.append("--version=%s" % dep.version)
        return Choco("install", dep.package, *args)
    else:
        raise MissingInstallMethod


def Pip(*args):
    args = list(args)
    if args[0].lower() == "install":
        args += ["-U"]
    elif args[0].lower() == "uninstall":
        args += ["-y"]

    try:
        return (StartProcess(sys.executable, "-m", "pip", *args) == 0)
    except OSError:
        raise MissingPip
