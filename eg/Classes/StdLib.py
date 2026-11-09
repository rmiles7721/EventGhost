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

class DynamicModuleLoader:
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        try:
            module = __import__(name, None, None, [name], 0)
        except ModuleNotFoundError as exc:
            if exc.name != name:
                raise
            raise AttributeError(name) from None
        self.__dict__[name] = module
        return module

StdLib = DynamicModuleLoader()
