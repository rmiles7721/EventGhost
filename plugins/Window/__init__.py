#
# This file is a plugin for EventGhost.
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

import wx
import wx.adv
from ctypes import (
    addressof, byref, c_int, c_int32, c_size_t, c_uint32, c_void_p,
    create_unicode_buffer, get_last_error, POINTER, sizeof, Structure,
    WinDLL, WinError,
)
from ctypes.wintypes import BOOL, DWORD, HANDLE, INT, LPARAM, UINT
from win32api import EnumDisplayMonitors
from win32con import (
    MEM_COMMIT, MEM_RELEASE, MEM_RESERVE, PAGE_READWRITE,
)
from win32gui import GetClassName, GetParent, IsChild

# Local imports
import eg
from eg.WinApi import (
    GetWindowText, GetWindowThreadProcessId,
)
from eg.WinApi.Dynamic import (
    # functions:
    GetAncestor, GetForegroundWindow, GetWindowRect, IsWindow,
    IsIconic, IsZoomed, MoveWindow, PostMessage as WinApiPostMessage,
    SendMessage as WinApiSendMessage, SetWindowPos, ShowWindow,
    # types:
    RECT,
    # constants:
    GA_ROOT, HWND_NOTOPMOST, HWND_TOPMOST, SW_MAXIMIZE, SW_MINIMIZE,
    SW_RESTORE, SWP_NOMOVE, SWP_NOSIZE, WM_COMMAND,
)
from eg.WinApi.Utils import (
    BringHwndToFront, CloseHwnd, GetAlwaysOnTop, GetBestHwnd,
    GetContainingMonitor, GetHwndIcon, GetMonitorDimensions,
    GetWindowDimensions,
)
from .FindWindow import FindWindow
from .SendKeys import SendKeys
from .win32_ctrls import win32_ctrls

eg.RegisterPlugin(
    name = "Window",
    author = (
        "Bitmonster",
        "blackwind",
    ),
    version = "1.1.2",
    description = (
        "Actions to control windows on your desktop, like finding specific "
        "windows, moving, resizing, and sending keypresses to them."
    ),
    kind = "core",
    guid = "{E974D074-B0A3-4D0C-BBD1-992475DDD69D}",
    url = "http://www.eventghost.net/forum/viewtopic.php?f=9&t=3220",
    icon = (
        "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAV0lEQVR42u2TsRGAAAjE"
        "YDJ+NNgMJ0OwUTo5GgvTfJUcDUxLWFVjHQAwFt2d0r0DwOwQ1eNdIALEzLnRtuQWqJOm"
        "tICIjGQz+wPfCozMB1cgd/dMG7k4AXr8XoPosfNpAAAAAElFTkSuQmCC"
    ),
)

PROCESS_VM_OPERATION      = 8
PROCESS_VM_READ           = 16
PROCESS_VM_WRITE          = 32
PROCESS_QUERY_INFORMATION = 1024

LVCF_FMT         = 1
LVCF_WIDTH       = 2
LVCF_TEXT        = 4
LVCF_SUBITEM     = 8
LVCF_IMAGE       = 16
LVCF_ORDER       = 32
LVM_GETCOLUMN    = 4121
LVM_GETHEADER    = 4127
HDM_GETITEMCOUNT = 4608
CB_GETCOUNT      = 326
CB_GETCURSEL     = 327
CB_GETLBTEXT     = 328
CB_GETLBTEXTLEN  = 329
LB_ERR           = -1
LB_GETCOUNT      = 395
LB_GETCURSEL     = 392
LB_GETTEXT       = 393
LB_GETTEXTLEN    = 394
LB_GETSELCOUNT   = 400
LB_GETSELITEMS   = 401
SB_GETPARTS      = 1030
SB_GETTEXTW      = 1037
EM_GETLINECOUNT  = 186
EM_GETLINE       = 196
LVM_GETITEMCOUNT = 4100
LVM_GETITEMSTATE = 4140
LVM_GETITEMTEXT  = 4141
LVM_GETITEMTEXTW = 4211
#LVM_GETSELECTIONMARK = 4162
#LVM_GETSELECTEDCOUNT = 4146
LVIS_SELECTED    = 2

class Window(eg.PluginBase):
    def __init__(self):
        self.AddAction(FindWindow)
        self.AddAction(SetAlwaysOnTop)
        self.AddAction(BringToFront)
        self.AddAction(Close)
        self.AddAction(DockWindow)
        self.AddAction(GrabText)
        self.AddAction(IsIconized)
        self.AddAction(IsMaximized)
        self.AddAction(IsMinimized)
        self.AddAction(Maximize)
        self.AddAction(Minimize)
        self.AddAction(MinimizeToTray)
        self.AddAction(MoveTo)
        self.AddAction(Resize)
        self.AddAction(Restore)
        self.AddAction(SendKeys)
        self.AddAction(SendMessage)

        self.iconDict = {}


class BringToFront(eg.ActionBase):
    name = "Bring to Front"
    description = "Brings the target window to front."
    iconFile = "icons/BringToFront"

    def __call__(self):
        for hwnd in GetTargetWindows():
            BringHwndToFront(hwnd)
            if hwnd in self.plugin.iconDict:
                try:
                    trayIcon = self.plugin.iconDict[hwnd]
                    del self.plugin.iconDict[hwnd]
                    trayIcon.RemoveIcon()
                    trayIcon.Destroy()
                except:
                    pass


class Close(eg.ActionBase):
    name = "Close"
    description = "Closes the target window."

    def __call__(self):
        for hwnd in GetTopLevelOfTargetWindows():
            CloseHwnd(hwnd)


class DockWindow(eg.ActionBase):
    name = "Dock Window"
    description = (
        "Moves the target window to the specified edge(s) of your screen. "
        "Respects multi-monitor configurations."
    )

    hChoices = ["[no change]", "Left", "Center", "Right"]
    vChoices = ["[no change]", "Top", "Center", "Bottom"]

    def __call__(self, h, v, hwnd = None):
        hwnd = GetBestHwnd(hwnd)
        win = GetWindowDimensions(hwnd)
        mon, i = GetContainingMonitor(win)

        # Choose horizontal position
        if h == 1:
            x = mon.left
        elif h == 2:
            x = mon.left + (mon.width // 2) - (win.width // 2)
        elif h == 3:
            x = mon.left + mon.width - win.width
        else:
            x = win.left

        # Choose vertical position
        if v == 1:
            y = mon.top
        elif v == 2:
            y = mon.top + (mon.height // 2) - (win.height // 2)
        elif v == 3:
            y = mon.top + mon.height - win.height
        else:
            y = win.top

        # Move window to the specified location
        MoveWindow(hwnd, x, y, win.width, win.height, 1)

    def Configure(self, h = 0, v = 0):
        panel = eg.ConfigPanel()
        vCtrl = panel.ComboBox(self.vChoices[v], self.vChoices, style = wx.CB_READONLY)
        hCtrl = panel.ComboBox(self.hChoices[h], self.hChoices, style = wx.CB_READONLY)
        panel.AddLine("Vertical Position:", vCtrl)
        panel.AddLine("Horizontal Position:", hCtrl)
        while panel.Affirmed():
            panel.SetResult(
                self.hChoices.index(hCtrl.GetValue()),
                self.vChoices.index(vCtrl.GetValue())
            )

    def GetLabel(self, h, v):
        return "Dock Window: V: " + self.vChoices[v] + ", H: " + self.hChoices[h]


class GrabText(eg.ActionBase):
    name = "Grab Text Item(s)"
    description = "Grabs text item(s) from the target window."

#=========================================================================================================
# Sources:
# winGuiAuto.py (Simon Brunning - simon@brunningonline.net)
# http://www.java2s.com/Open-Source/Python/Windows/Venster/venster-0.72/venster/comctl.py.htm
# http://www.java2s.com/Open-Source/Python/GUI/Python-Win32-GUI-Automation/pywinauto-0.4.0/pywinauto/controls/common_controls.py.htm
# http://www.java2s.com/Open-Source/Python/GUI/Python-Win32-GUI-Automation/pywinauto-0.4.0/pywinauto/controls/win32_controls.py.htm
# http://stackoverflow.com/questions/1872480/use-python-to-extract-listview-items-from-another-application
# Note: the list view code handles both 32 bit and 64 bit 'other' processes.
# Pako
#=========================================================================================================

    class text:
        onlySel = "Return only selected item(s)"
        onlySelToolTip = (
            "Return only selected item(s). For example: ComboBox, ListBox, "
            "ListView"
        )

    def __call__(self, only_sel = False):
        self.only_sel = only_sel
        res = []
        for hwnd in GetTargetWindows():
            if not IsWindow(hwnd):
                self.PrintError("Not a window")
                continue
            clsName = GetClassName(hwnd)
            if not IsChild(GetParent(hwnd), hwnd) or clsName in win32_ctrls['statics']:
                val = eg.WinApi.GetWindowText(hwnd)
            elif clsName in win32_ctrls['edits']:
                val = self.getEditText(hwnd)
            elif clsName in win32_ctrls['combos']:
                val = self.getComboboxItems(hwnd)
            elif clsName in win32_ctrls['listboxes']:
                val = self.getListboxItems(hwnd)
            elif clsName in win32_ctrls['listviews']:
                val = self.getListViewItems(hwnd)
            elif match_cls(clsName, win32_ctrls['statusbars']):
                val = self.getStatusBarItems(hwnd)
            else:
                val = None
            res.append(val)
        return res

    def Configure(self, only_sel = False):
        panel = eg.ConfigPanel(self)
        onlySelCtrl = wx.CheckBox(panel, -1, self.text.onlySel)
        onlySelCtrl.SetValue(only_sel)
        onlySelCtrl.SetToolTip(wx.ToolTip(self.text.onlySelToolTip))
        panel.AddCtrl(onlySelCtrl)

        while panel.Affirmed():
            panel.SetResult(onlySelCtrl.GetValue(),)

    def getComboboxItems(self, hwnd):
        if self.only_sel:
            items = (WinApiSendMessage(hwnd, CB_GETCURSEL, 0, 0), )
        else:
            items = None
        return self.getMultipleValues(
            hwnd, CB_GETCOUNT, CB_GETLBTEXT, items, CB_GETLBTEXTLEN
        )

    def getEditText(self, hwnd):
        return self.getMultipleValues(hwnd, EM_GETLINECOUNT, EM_GETLINE)

    def GetLabel(self, only_sel = False):
        return f"{self.name}: {self.text.onlySel}: {str(only_sel)}"

    def getListboxItems(self, hwnd):
        if self.only_sel:
            num_selected = WinApiSendMessage(hwnd, LB_GETSELCOUNT, 0, 0)
            if num_selected == LB_ERR:  # if we got LB_ERR then it is a single selection list box
                items = (WinApiSendMessage(hwnd, LB_GETCURSEL, 0, 0), )
            else:  # otherwise it is a multiselection list box
                items = (c_int * num_selected)()
                WinApiSendMessage(
                    hwnd, LB_GETSELITEMS, num_selected, addressof(items)
                )
                items = tuple(items)  # Convert from Ctypes array to a python tuple
        else:
            items = None
        return self.getMultipleValues(
            hwnd, LB_GETCOUNT, LB_GETTEXT, items, LB_GETTEXTLEN
        )

    def getListViewItems(self, hwnd):
        # The list view lives in another process, so the LVITEM structure
        # and the text buffer have to be allocated in the address space of
        # that process. The layout of LVITEM depends on the bitness of the
        # target process.
        pid = GetWindowThreadProcessId(hwnd)[1]
        hProcHnd = _OpenProcess(
            PROCESS_VM_OPERATION | PROCESS_VM_READ | PROCESS_VM_WRITE |
            PROCESS_QUERY_INFORMATION,
            False,
            pid
        )
        if not hProcHnd:
            raise WinError(get_last_error())
        try:
            lvItemClass = LVITEMW32 if IsWow64(hProcHnd) else LVITEMW
            hHeader = WinApiSendMessage(hwnd, LVM_GETHEADER, 0, 0)
            col_count = 1
            if hHeader:
                col_count = max(
                    1, WinApiSendMessage(hHeader, HDM_GETITEMCOUNT, 0, 0)
                )
            num_items = WinApiSendMessage(hwnd, LVM_GETITEMCOUNT, 0, 0)
            bufSize = 4096  # in characters
            pLVI = _VirtualAllocEx(
                hProcHnd, None, sizeof(lvItemClass), MEM_RESERVE | MEM_COMMIT,
                PAGE_READWRITE
            )
            pBuffer = _VirtualAllocEx(
                hProcHnd, None, bufSize * 2, MEM_RESERVE | MEM_COMMIT,
                PAGE_READWRITE
            )
            try:
                if not pLVI or not pBuffer:
                    raise WinError(get_last_error())
                lvItem = lvItemClass()
                lvItem.pszText = pBuffer
                lvItem.cchTextMax = bufSize
                target_buff = create_unicode_buffer(bufSize)
                res = []
                for column_index in range(col_count):
                    item_texts = []
                    for item_index in range(num_items):
                        if self.only_sel:
                            if not WinApiSendMessage(
                                hwnd, LVM_GETITEMSTATE, item_index,
                                LVIS_SELECTED
                            ):
                                continue
                        lvItem.iSubItem = column_index
                        if not _WriteProcessMemory(
                            hProcHnd, pLVI, byref(lvItem), sizeof(lvItem), None
                        ):
                            raise WinError(get_last_error())
                        length = WinApiSendMessage(
                            hwnd, LVM_GETITEMTEXTW, item_index, pLVI
                        )
                        _ReadProcessMemory(
                            hProcHnd, pBuffer, target_buff, bufSize * 2, None
                        )
                        item_texts.append(target_buff[:length])
                    res.append(item_texts)
            finally:
                if pBuffer:
                    _VirtualFreeEx(hProcHnd, pBuffer, 0, MEM_RELEASE)
                if pLVI:
                    _VirtualFreeEx(hProcHnd, pLVI, 0, MEM_RELEASE)
        finally:
            _CloseHandle(hProcHnd)
        return [list(row) for row in zip(*res)]  # transpose

    def getMultipleValues(
        self, hwnd, CountMessg, ValMessg, selected = None, LenMessg = None
    ):
        if selected:
            indexes = selected
        else:
            indexes = range(WinApiSendMessage(hwnd, CountMessg, 0, 0))
        val = []
        for ix in indexes:
            buf_size = 512
            if LenMessg is not None:
                buf_size = max(
                    buf_size, WinApiSendMessage(hwnd, LenMessg, ix, 0) + 1
                )
            buf = create_unicode_buffer(buf_size)
            if ValMessg == EM_GETLINE:
                # the first WORD of the buffer holds the buffer size
                buf[0] = chr(min(buf_size, 0xFFFF))
            valLngth = WinApiSendMessage(hwnd, ValMessg, ix, addressof(buf))
            if valLngth < 0:  # CB_ERR / LB_ERR
                valLngth = 0
            val.append(buf[:valLngth])
        return val

    def getStatusBarItems(self, hwnd, buf_len = 512):
        """If success, return statusbar texts like list of strings.
        Otherwise return either '>>> No process ! <<<' or '>>> No parts ! <<<'.
        Mandatory argument: handle of statusbar.
        Option argument: length of text buffer (in characters)."""
        pid = GetWindowThreadProcessId(hwnd)[1]
        process = _OpenProcess(PROCESS_VM_OPERATION | PROCESS_VM_READ | PROCESS_QUERY_INFORMATION, False, pid)
        res_val = ['>>> No process ! <<<']
        if process:
            try:
                parts = WinApiSendMessage(hwnd, SB_GETPARTS, 0, 0)
                partList = []
                res_val = ['>>> No parts ! <<<']
                if parts > 0:
                    remBuf = _VirtualAllocEx(process, None, buf_len * 2, MEM_COMMIT, PAGE_READWRITE)
                    if not remBuf:
                        raise WinError(get_last_error())
                    try:
                        locBuf = create_unicode_buffer(buf_len)
                        for item in range(parts):
                            WinApiSendMessage(hwnd, SB_GETTEXTW, item, remBuf)
                            _ReadProcessMemory(process, remBuf, locBuf, buf_len * 2, None)  #copy remBuf to locBuf
                            partList.append(locBuf.value)
                    finally:
                        _VirtualFreeEx(process, remBuf, 0, MEM_RELEASE)
                    res_val = partList
            finally:
                _CloseHandle(process)
        return res_val


class IsIconized(eg.ActionBase):
    name = "IsIconicized"
    description = "Determines if the target window is iconized."

    def __call__(self):
        return bool(IsIconic(GetTopLevelOfTargetWindows()[0]))


class IsMaximized(eg.ActionBase):
    name = "IsMaximized"
    description = "Determines if the target window is maximized."

    def __call__(self):
        return bool(IsZoomed(GetTopLevelOfTargetWindows()[0]))


class IsMinimized(eg.ActionBase):
    name = "IsMinimized"
    description = "Determines if the target window is not maximized and not iconized."

    def __call__(self):
        win = GetTopLevelOfTargetWindows()[0]
        return not bool(IsZoomed(win)) and not bool(IsIconic(win))


class Maximize(eg.ActionBase):
    name = "Maximize"
    description = "Maximizes the target window."

    def __call__(self):
        for hwnd in GetTopLevelOfTargetWindows():
            ShowWindow(hwnd, SW_MAXIMIZE)


class Minimize(eg.ActionBase):
    name = "Minimize"
    description = "Minimizes the target window."

    def __call__(self):
        for hwnd in GetTopLevelOfTargetWindows():
            ShowWindow(hwnd, SW_MINIMIZE)


class MinimizeToTray(eg.ActionBase):
    name = "Minimize to Tray"
    description = "Minimizes the target window to the system tray."

    def __call__(self, hwnd = None):
        # Gather info about the target window
        hwnd = GetBestHwnd(hwnd)
        icon = GetHwndIcon(hwnd)
        title = str(GetWindowText(hwnd))

        # If valid, minimize target to the systray
        if hwnd in eg.WinApi.GetTopLevelWindowList(False) and isinstance(icon, wx.Icon):
            trayIcon = wx.adv.TaskBarIcon()
            trayIcon.SetIcon(icon, title)
            self.plugin.iconDict[hwnd] = trayIcon

            def OnClick2():
                # Remove our tray icon and restore the window
                try:
                    BringHwndToFront(hwnd)
                    del self.plugin.iconDict[hwnd]
                except:
                    pass
                finally:
                    trayIcon.RemoveIcon()
                    trayIcon.Destroy()

            def OnClick(*dummyArgs):
                wx.CallAfter(OnClick2)

            trayIcon.Bind(wx.adv.EVT_TASKBAR_LEFT_UP, OnClick)
            wx.CallAfter(ShowWindow, hwnd, 0)


class MoveTo(eg.ActionBase):
    name = "Move"
    description = "Moves the target window."

    class text:
        label   = "Move window to: Monitor: %i, X: %s, Y: %s"
        text1   = "Set horizontal position X to"
        text2   = "pixels"
        text3   = "Set vertical position Y to"
        display = "Window show on monitor"

    def __call__(self, x, y, displayNumber = 0):
        monitorDimensions = GetMonitorDimensions()
        try:
            displayRect = monitorDimensions[displayNumber]
        except IndexError:
            displayRect = monitorDimensions[0]
        rect = RECT()
        mons = EnumDisplayMonitors(None, None)
        mons = [item[2] for item in mons]
        for hwnd in GetTopLevelOfTargetWindows():
            GetWindowRect(hwnd, byref(rect))
            X = rect.left
            Y = rect.top
            for mon in range(len(mons)):
                if mons[mon][0] <= X and X <= mons[mon][2] and mons[mon][1] <= Y and Y <= mons[mon][3]:
                    break
            if mon == len(mons):
                mon = 0
            if x is None:
                x = rect.left - mons[mon][0]
            if y is None:
                y = rect.top - mons[mon][1]
            x += displayRect[0]
            y += displayRect[1]
            MoveWindow(
                hwnd, x, y, rect.right - rect.left, rect.bottom - rect.top, 1
            )

    def Configure(self, x=0, y=0, displayNumber = None):
        text = self.text
        panel = eg.ConfigPanel()
#        enableDisplay = displayNumber is not None
        enableX = x is not None
        enableY = y is not None
        displayLabel = wx.StaticText(panel, -1, text.display)
#        displayCheckBox = wx.CheckBox(panel, -1, text.display)
#        displayCheckBox.SetValue(enableDisplay)
        if displayNumber is None:
            displayNumber = 0
        displayChoice = eg.DisplayChoice(panel, displayNumber)
#        displayChoice.Enable(enableDisplay)
        xCheckBox = wx.CheckBox(panel, -1, text.text1)
        xCheckBox.SetValue(enableX)
        xCtrl = eg.SpinIntCtrl(panel, -1, 0 if not enableX else x, min=-32768, max=32767)
        xCtrl.Enable(enableX)
        yCheckBox = wx.CheckBox(panel, -1, text.text3)
        yCheckBox.SetValue(enableY)
        yCtrl = eg.SpinIntCtrl(panel, -1, 0 if not enableY else y, min=-32768, max=32767)
        yCtrl.Enable(enableY)

        monsCtrl = eg.MonitorsCtrl(panel, background = (224, 238, 238))
        sizer = wx.GridBagSizer(vgap = 6, hgap = 5)
        sizer.Add(xCheckBox, (0, 0), (1, 1))
        sizer.Add(xCtrl, (0, 1), (1, 1))
        sizer.Add(wx.StaticText(panel, -1, text.text2), (0, 2), (1, 1))
        sizer.Add(yCheckBox, (1, 0), (1, 1))
        sizer.Add(yCtrl, (1, 1), (1, 1))
        sizer.Add(wx.StaticText(panel, -1, text.text2), (1, 2), (1, 1))
        sizer.Add(displayLabel, (2, 0), (1, 1), flag = wx.TOP, border = 18)
        sizer.Add(displayChoice, (2, 1), (1, 2), flag = wx.TOP, border = 17)
        panel.sizer.Add(sizer, 1, wx.EXPAND)
        panel.sizer.Add(monsCtrl)

        def HandleXCheckBox(event):
            xCtrl.Enable(event.IsChecked())
            event.Skip()
        xCheckBox.Bind(wx.EVT_CHECKBOX, HandleXCheckBox)

        def HandleYCheckBox(event):
            yCtrl.Enable(event.IsChecked())
            event.Skip()
        yCheckBox.Bind(wx.EVT_CHECKBOX, HandleYCheckBox)

        while panel.Affirmed():
            panel.SetResult(
                xCtrl.GetValue() if xCtrl.IsEnabled() else None,
                yCtrl.GetValue() if yCtrl.IsEnabled() else None,
                displayChoice.GetValue()
            )

    def GetLabel(self, x, y, displayNumber):
        return self.text.label % (displayNumber + 1, str(x), str(y))


class Resize(eg.ActionBase):
    name = "Resize"
    description = "Resizes the target window."

    class text:
        label = "Resize window to %s, %s"
        text1 = "Set width to"
        text2 = "pixels"
        text3 = "Set height to"

    def __call__(self, width=None, height=None):
        rect = RECT()
        for hwnd in GetTopLevelOfTargetWindows():
            GetWindowRect(hwnd, byref(rect))
            if width is None:
                width = rect.right - rect.left - 1
            if height is None:
                height = rect.bottom - rect.top - 1
            MoveWindow(hwnd, rect.left, rect.top, width + 1, height + 1, 1)

    def Configure(self, x=0, y=0):
        text = self.text
        panel = eg.ConfigPanel()
        xCheckBox = panel.CheckBox(x is not None, text.text1)
        xCtrl = panel.SpinIntCtrl(0 if x is None else x, min=-32768, max=32767)
        xCtrl.Enable(x is not None)
        yCheckBox = panel.CheckBox(y is not None, text.text3)
        yCtrl = panel.SpinIntCtrl(0 if y is None else y, min=-32768, max=32767)
        yCtrl.Enable(y is not None)

        def HandleXCheckBox(event):
            xCtrl.Enable(event.IsChecked())
            event.Skip()
        xCheckBox.Bind(wx.EVT_CHECKBOX, HandleXCheckBox)

        def HandleYCheckBox(event):
            yCtrl.Enable(event.IsChecked())
            event.Skip()
        yCheckBox.Bind(wx.EVT_CHECKBOX, HandleYCheckBox)

        panel.AddLine(xCheckBox, xCtrl, text.text2)
        panel.AddLine(yCheckBox, yCtrl, text.text2)

        while panel.Affirmed():
            panel.SetResult(
                xCtrl.GetValue() if xCtrl.IsEnabled() else None,
                yCtrl.GetValue() if yCtrl.IsEnabled() else None,
            )

    def GetLabel(self, x, y):
        return self.text.label % (str(x), str(y))


class Restore(eg.ActionBase):
    name = "Restore"
    description = "Restores the target window."

    def __call__(self):
        for hwnd in GetTopLevelOfTargetWindows():
            ShowWindow(hwnd, SW_RESTORE)
            if hwnd in self.plugin.iconDict:
                try:
                    trayIcon = self.plugin.iconDict[hwnd]
                    del self.plugin.iconDict[hwnd]
                    trayIcon.RemoveIcon()
                    trayIcon.Destroy()
                except:
                    pass


class SendMessage(eg.ActionBase):
    name = "Send Message"
    description = (
        "Sends a message to the target window using either SendMessage "
        "or PostMessage."
    )
    msgConstants = (
        (273, "WM_COMMAND"),
        (274, "WM_SYSCOMMAND"),
        (793, "WM_APPCOMMAND"),
        (245, "BM_CLICK"),
    )
    msgToNameDict = dict(msgConstants)

    class text:
        text1 = "Use PostMessage instead of SendMessage"

    def __call__(self, mesg, wParam=0, lParam=0, kind=0):
        result = None
        for hwnd in GetTargetWindows():
            if kind == 0:
                result = WinApiSendMessage(hwnd, mesg, wParam, lParam)
            else:
                result = WinApiPostMessage(hwnd, mesg, wParam, lParam)
        return result

    def Configure(self, mesg=WM_COMMAND, wParam=0, lParam=0, kind=0):
        mesgValues, mesgNames = list(zip(*self.msgConstants))
        mesgValues, mesgNames = list(mesgValues), list(mesgNames)
        try:
            i = mesgValues.index(mesg)
            choice = mesgNames[i]
        except:
            choice = str(mesg)

        panel = eg.ConfigPanel()

        mesgCtrl = panel.ComboBox(
            choice,
            mesgNames,
            style=wx.CB_DROPDOWN,
            validator=eg.DigitOnlyValidator(mesgNames)
        )

        wParamCtrl = panel.SpinIntCtrl(wParam, max=65535)
        lParamCtrl = panel.SpinIntCtrl(lParam, max=4294967295)
        kindCB = panel.CheckBox(kind == 1, self.text.text1)

        panel.AddLine("Message:", mesgCtrl)
        panel.AddLine("wParam:", wParamCtrl)
        panel.AddLine("lParam:", lParamCtrl)
        #panel.AddLine()
        panel.AddLine(kindCB)

        while panel.Affirmed():
            choice = mesgCtrl.GetValue()
            try:
                i = mesgNames.index(choice)
                mesg = mesgValues[i]
            except:
                mesg = int(choice)
            panel.SetResult(
                mesg,
                wParamCtrl.GetValue(),
                lParamCtrl.GetValue(),
                1 if kindCB.GetValue() else 0
            )

    def GetLabel(self, mesg, wParam=0, lParam=0, kind=0):
        return self.name + ": %s, %d, %d" % (
            self.msgToNameDict.get(mesg, str(mesg)),
            wParam,
            lParam
        )


class SetAlwaysOnTop(eg.ActionBase):
    name = "Always on Top"
    description = "Sets the target window's always-on-top property."

    class text:
        radioBox = "Choose action:"
        actions = (
            "Clear Always on Top",
            "Set Always on Top",
            "Toggle Always on Top"
        )

    def __call__(self, action=2):
        for hwnd in GetTargetWindows():
            if not IsWindow(hwnd):
                self.PrintError("Not a window")
                continue
            isAlwaysOnTop = GetAlwaysOnTop(hwnd)
            if action == 1 or (action == 2 and not isAlwaysOnTop):
                flag = HWND_TOPMOST
            else:
                flag = HWND_NOTOPMOST

            SetWindowPos(hwnd, flag, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)
        return GetAlwaysOnTop(hwnd)

    def Configure(self, action=2):
        panel = eg.ConfigPanel()
        radioBox = wx.RadioBox(
            panel,
            -1,
            self.text.radioBox,
            choices=self.text.actions,
            style=wx.RA_SPECIFY_ROWS
        )
        radioBox.SetSelection(action)
        panel.sizer.Add(radioBox, 0, wx.EXPAND)
        while panel.Affirmed():
            panel.SetResult(radioBox.GetSelection())

    def GetLabel(self, action):
        return self.text.actions[action]


class LVITEMW(Structure):
    # only the members up to iIndent are needed for LVM_GETITEMTEXTW
    _fields_ = [
        ("mask", UINT),
        ("iItem", INT),
        ("iSubItem", INT),
        ("state", UINT),
        ("stateMask", UINT),
        ("pszText", c_void_p),
        ("cchTextMax", INT),
        ("iImage", INT),
        ("lParam", LPARAM),
        ("iIndent", INT),
    ]


class LVITEMW32(Structure):
    # LVITEMW layout as seen by a 32-bit (WOW64) process
    _fields_ = [
        ("mask", UINT),
        ("iItem", INT),
        ("iSubItem", INT),
        ("state", UINT),
        ("stateMask", UINT),
        ("pszText", c_uint32),
        ("cchTextMax", INT),
        ("iImage", INT),
        ("lParam", c_int32),
        ("iIndent", INT),
    ]


# private kernel32 instance with 64-bit safe prototypes
_k32 = WinDLL("kernel32", use_last_error=True)
_OpenProcess = _k32.OpenProcess
_OpenProcess.restype = HANDLE
_OpenProcess.argtypes = [DWORD, BOOL, DWORD]
_CloseHandle = _k32.CloseHandle
_CloseHandle.restype = BOOL
_CloseHandle.argtypes = [HANDLE]
_VirtualAllocEx = _k32.VirtualAllocEx
_VirtualAllocEx.restype = c_void_p
_VirtualAllocEx.argtypes = [HANDLE, c_void_p, c_size_t, DWORD, DWORD]
_VirtualFreeEx = _k32.VirtualFreeEx
_VirtualFreeEx.restype = BOOL
_VirtualFreeEx.argtypes = [HANDLE, c_void_p, c_size_t, DWORD]
_ReadProcessMemory = _k32.ReadProcessMemory
_ReadProcessMemory.restype = BOOL
_ReadProcessMemory.argtypes = [
    HANDLE, c_void_p, c_void_p, c_size_t, POINTER(c_size_t)
]
_WriteProcessMemory = _k32.WriteProcessMemory
_WriteProcessMemory.restype = BOOL
_WriteProcessMemory.argtypes = [
    HANDLE, c_void_p, c_void_p, c_size_t, POINTER(c_size_t)
]
_IsWow64Process = _k32.IsWow64Process
_IsWow64Process.restype = BOOL
_IsWow64Process.argtypes = [HANDLE, POINTER(BOOL)]


def IsWow64(hProcess):
    """
    Returns True if the given process is a 32-bit process on 64-bit Windows.
    """
    result = BOOL(False)
    if not _IsWow64Process(hProcess, byref(result)):
        return False
    return bool(result.value)


def GetTargetWindows():
    hwnds = eg.lastFoundWindows
    if not hwnds:
        return [GetForegroundWindow()]
    return hwnds

def GetTopLevelOfTargetWindows():
    hwnds = eg.lastFoundWindows
    if not hwnds:
        return [GetForegroundWindow()]
    return list({GetAncestor(hwnd, GA_ROOT) for hwnd in hwnds})

def match_cls(cls, lst):
    if cls in lst:
        return True
    match = False
    for item in lst:
        if item in cls:
            match = True
            break
    return match
