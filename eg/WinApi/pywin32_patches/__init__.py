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

# Patches to fix pieces of pywin32 that do not function properly.
#
# The former win32com.client.dynamic._GetDescInvokeType patch (needed for
# pywin32 220, e.g. for setting Voice/AudioOutput in the Speech plugin) has
# been dropped: pywin32 >= 300 handles VARDESC entries itself, and the old
# patch indexed entry.desc like a tuple, which is wrong for pywin32 312.

import sys

from . import dde

# pywin32's own dde module needs win32ui/MFC and has been unreliable since
# build 214; provide the ctypes based client under the same module name.
sys.modules['dde'] = dde
