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

import builtins
import os
from os.path import exists
from io import StringIO

# Local imports
import eg
from eg.Utils import FixPy2Literals, GetClosestLanguage

class Section:
    def __init__(self, defaults=None):
        if defaults:
            for key, value in defaults.__dict__.items():
                if isinstance(value, type) and not key.startswith("__"):
                    setattr(self, key, Section(value))
                elif not hasattr(self, key):
                    setattr(self, key, value)

    def SetDefault(self, key, default):
        if key not in self.__dict__:
            setattr(self, key, Section(default))
        else:
            section = self.__dict__[key]
            for key2, value in default.__dict__.items():
                if not hasattr(section, key2):
                    setattr(section, key2, value)
        return getattr(self, key)


class Config(Section):
    version = eg.Version.string
    language = GetClosestLanguage()
    autoloadFilePath = False
    checkUpdate = True
    checkPreRelease = False
    colourPickerCustomColours = [(-1, -1, -1, 255) for n in range(16)]
    confirmDelete = True
    datestamp = "%x"
    defaultThreadStartTimeout = 5.00
    hideOnClose = False
    hideOnStartup = False
    lastUpdateCheckDate = None
    lastUpdateCheckVersion = None
    limitMemory = False
    limitMemorySize = 8
    logActions = True
    logDebug = False
    logMacros = True
    onlyLogAssigned = False
    propResize = True
    refreshEnv = False
    showTrayIcon = True
    useFixedFont = False

    class plugins:  #pylint: disable-msg=C0103
        pass

    def __init__(self):
        Section.__init__(self)
        configDir = eg.configDir
        if not os.path.exists(configDir):
            os.makedirs(configDir)
        configFilePath = os.path.join(configDir, "config.py")
        self._configFilePath = configFilePath

        if exists(configFilePath):
            try:
                LoadConfigFile(configFilePath, self.__dict__)
            except:
                if eg.debugLevel:
                    raise
                eg.PrintTraceback("Error while loading " + configFilePath)
        else:
            eg.PrintDebugNotice('File "%s" does not exist.' % configFilePath)

    def Save(self):
        self.version = eg.Version.string
        config_data = StringIO()
        RecursivePySave(self, config_data.write)
        with open(self._configFilePath, 'w', encoding='utf-8') as config_file:
            config_file.write(config_data.getvalue())


def MakeSectionMetaClass(dummyName, dummyBases, dct):
    section = Section()
    section.__dict__ = dct
    return section

def _BuildSection(func, name, *bases, **kwargs):
    """
    Replacement for builtins.__build_class__ while executing the config
    file: turns every `class xyz:` statement into a Section instance. (The
    Python 2 version used a module level __metaclass__ for this, which
    Python 3 ignores.)
    """
    namespace = {}
    exec(func.__code__, func.__globals__, namespace)
    return MakeSectionMetaClass(name, bases, namespace)

def LoadConfigFile(filePath, namespace):
    with open(filePath, "rb") as configFile:
        data = configFile.read()
    try:
        source = data.decode("utf-8")
    except UnicodeDecodeError:
        # Python 2 wrote repr()s, so this should be ASCII anyway
        source = data.decode("latin-1")
    # config files written by Python 2 can contain 123L style literals
    source = FixPy2Literals(source)
    configBuiltins = dict(builtins.__dict__)
    configBuiltins["__build_class__"] = _BuildSection
    exec(
        compile(source, filePath, "exec"),
        {"__builtins__": configBuiltins, "__name__": "config"},
        namespace
    )

def RecursivePySave(obj, fileWriter, indent=""):
    objDict = obj.__dict__
    keys = sorted(objDict.keys())
    classKeys = []
    for key in keys:
        if key.startswith("_"):
            continue
        value = objDict[key]
        if isinstance(value, (type, Section)):
            classKeys.append(key)
        else:
            line = indent + key + " = " + repr(value) + "\n"
            fileWriter(line)
    for key in classKeys:
        value = objDict[key]
        fileWriter(indent + "class " + key + ":\n")
        RecursivePySave(value, fileWriter, indent + "    ")
