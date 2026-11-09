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


# Still needed with wxPython 4.3: masked.NumCtrl calls SetParameters()
# (which validates against min/max) before the initial value is set. With
# limited=True and fractionWidth=0 the still empty value (None) is compared
# with min, which raises TypeError on Python 3. This patch sets the value
# first and falls back to the original order if that fails.

import sys
from wx.lib.masked import NumCtrl

_num_ctrl = NumCtrl


class _NumCtrl(_num_ctrl):

    def __init__(self, parent, id=-1, value=None, *args, **kwargs):
        self._hold_value = value
        self.SetParameters = self._set_parameters
        try:
            super().__init__(parent, id, value, *args, **kwargs)
        finally:
            del self._hold_value
            # restore the normal (class) SetParameters method
            self.__dict__.pop("SetParameters", None)

    def _set_parameters(self, **kwargs):
        # only used for the SetParameters() call inside NumCtrl.__init__
        self.__dict__.pop("SetParameters", None)
        try:
            self.SetValue(self._hold_value)
            _num_ctrl.SetParameters(self, **kwargs)
        except Exception:
            _num_ctrl.SetParameters(self, **kwargs)
            self.SetValue(self._hold_value)


sys.modules['wx.lib.masked.numctrl'].NumCtrl = _NumCtrl
sys.modules['wx.lib.masked'].NumCtrl = _NumCtrl
