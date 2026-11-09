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

import eg

eg.RegisterPlugin(
    name="FHZ 1000 PC",
    kind="external",
    author="Bitmonster",
    guid="{463CB248-A4CB-4EF0-B1FE-F35895A2D4F2}",
    version = "1.0.1246",
)

import wx
import time
import os
import wx.lib.masked as masked
from eg.WinApi.Dynamic import (
    byref,
    windll,
    DWORD,
    GENERIC_READ,
    GENERIC_WRITE,
    OPEN_EXISTING,
    FILE_ATTRIBUTE_NORMAL,
    FILE_FLAG_OVERLAPPED,
)
from ctypes import c_void_p, c_char_p, c_ubyte, c_ushort, c_ulong
from ctypes.wintypes import BOOL

INVALID_HANDLE_VALUE = c_void_p(-1).value


def SetupPrototypes(dll):
    """Declare the ftd2xx prototypes so handles are not truncated on x64."""
    FT_HANDLE = c_void_p
    dll.FT_W32_CreateFile.restype = FT_HANDLE
    dll.FT_W32_CreateFile.argtypes = [
        c_char_p, DWORD, DWORD, c_void_p, DWORD, DWORD, c_void_p
    ]
    for name in ("FT_W32_WriteFile", "FT_W32_ReadFile"):
        func = getattr(dll, name)
        func.restype = BOOL
        func.argtypes = [FT_HANDLE, c_void_p, DWORD, c_void_p, c_void_p]
    dll.FT_W32_ClearCommError.restype = BOOL
    dll.FT_W32_ClearCommError.argtypes = [FT_HANDLE, c_void_p, c_void_p]
    dll.FT_W32_CloseHandle.restype = BOOL
    dll.FT_W32_CloseHandle.argtypes = [FT_HANDLE]
    dll.FT_SetLatencyTimer.restype = c_ulong
    dll.FT_SetLatencyTimer.argtypes = [FT_HANDLE, c_ubyte]
    dll.FT_SetBaudRate.restype = c_ulong
    dll.FT_SetBaudRate.argtypes = [FT_HANDLE, c_ulong]
    dll.FT_SetDataCharacteristics.restype = c_ulong
    dll.FT_SetDataCharacteristics.argtypes = [
        FT_HANDLE, c_ubyte, c_ubyte, c_ubyte
    ]
    dll.FT_SetFlowControl.restype = c_ulong
    dll.FT_SetFlowControl.argtypes = [FT_HANDLE, c_ushort, c_ubyte, c_ubyte]
    dll.FT_SetTimeouts.restype = c_ulong
    dll.FT_SetTimeouts.argtypes = [FT_HANDLE, c_ulong, c_ulong]
    dll.FT_GetModemStatus.restype = c_ulong
    dll.FT_GetModemStatus.argtypes = [FT_HANDLE, c_void_p]

FT_OPEN_BY_DESCRIPTION = 2



class Fhz1000Pc(eg.PluginBase):

    def __init__(self):
        self.AddAction(Off)
        self.AddAction(On)
        self.AddAction(Dim)
        self.AddAction(ToggleDim)
        self.AddAction(DimDown)
        self.AddAction(DimUp)
        self.AddAction(Toggle)
        self.AddAction(StartProgramTimer)
        self.AddAction(ResetToFactoryDefaults)


    def __start__(self):
        self.timeTask = None
        self.readBuffer = b""

        global d2xx
        try:
            d2xx = windll.LoadLibrary("ftd2xx.dll")
        except:
            raise self.Exception(
                "FHZ PC DLL not found (ftd2xx.dll).\n"
                "Make sure you have installed the driver for the device!"
            )
        SetupPrototypes(d2xx)
        self.ftHandle = d2xx.FT_W32_CreateFile(
            b'ELV FHZ 1000 PC',
            GENERIC_READ|GENERIC_WRITE,
            0, # exclusive access
            None, # no security
            OPEN_EXISTING,
            FILE_ATTRIBUTE_NORMAL|FILE_FLAG_OVERLAPPED|FT_OPEN_BY_DESCRIPTION,
            None
        )
        if self.ftHandle in (None, INVALID_HANDLE_VALUE):
            raise self.Exceptions.DriverNotFound
        self.receiveThread = eg.SerialThread(self.ftHandle)
        self.receiveThread._WriteFile = d2xx.FT_W32_WriteFile
        self.receiveThread._ReadFile = d2xx.FT_W32_ReadFile
        self.receiveThread._ClearCommError = d2xx.FT_W32_ClearCommError
        self.receiveThread._CloseHandle = d2xx.FT_W32_CloseHandle

        d2xx.FT_SetLatencyTimer(self.ftHandle, 2)
        d2xx.FT_SetBaudRate(self.ftHandle, 9600)
        d2xx.FT_SetDataCharacteristics(self.ftHandle, 8, 0, 0)
        d2xx.FT_SetFlowControl(self.ftHandle, 0, 17, 19)
        d2xx.FT_SetTimeouts(self.ftHandle, 1000, 1000)

        self.receiveThread.Start()
        # Say hello
        self.WriteFhz(0xC9, 0x02, 0x01, 0x1f, 0x42)
        self.ReadFhz()

        # Request Status/Serial
        self.WriteFhz(0x04, 0xc9, 0x01, 0x84, 0x57, 0x02, 0x08)
        self.ReadFhz()

        # HMS Init (if required)
        self.WriteFhz(0x04, 0xc9, 0x01, 0x86)

        # FS20 Init (if required)
        self.WriteFhz(0x04, 0xc9, 0x01, 0x96)

        # calculate the time of the current minute
        t = list(time.localtime())
        t[5] = 0
        self.nextTaskTime = time.mktime(t)
        self.WriteFhz(*self.GetTimeData())
        self.nextTaskTime += 60.0
        self.timeTask = eg.scheduler.AddTaskAbsolute(
            self.nextTaskTime,
            self.TimeScheduleTask
        )
        self.receiveThread.SetReadEventCallback(self.HandleReceive)


    def __stop__(self):
        if self.timeTask is not None:
            eg.scheduler.CancelTask(self.timeTask)
        self.WriteFhz(0x04, 0xc9, 0x01, 0x97)
        if self.receiveThread:
            self.receiveThread.Close()


    def OnComputerSuspend(self, _suspendType):
        self.__stop__()


    def OnComputerResume(self, _suspendType):
        self.__start__()


    def HandleReceive(self, serial):
        data = serial.Read(512)
        if eg.debugLevel:
            print("HR: " + data.hex(" ").upper())


    def WriteFhzNoWait(self, telegramType, *args):
        crc = 0xff & sum(args)
        dataStr = bytes(args)
        data = bytes((0x81, len(dataStr) + 2, telegramType, crc)) + dataStr
        if eg.debugLevel:
            print("W: " + data.hex(" ").upper())
        self.receiveThread.Write(data)
        time.sleep(0.01)


    def WriteFhz(self, telegramType, *args):
        maxTime = time.perf_counter() + 1.0
        dwStatus = DWORD()
        while True:
            d2xx.FT_GetModemStatus(self.ftHandle, byref(dwStatus))
            if dwStatus.value & 0xFF == 48:
                break
            if time.perf_counter() > maxTime:
                self.PrintError("FHZ timeout error!")
                return
            time.sleep(0.01)
            #print "write sleep"
        self.WriteFhzNoWait(telegramType, *args)


    def ReadFhz(self):
        startByte = self.Read(1)
        if startByte != b"\x81":
            self.PrintError("Wrong start byte.")
            return None
            # raise FhzException("Wrong start byte.")
        length = self.Read(1)
        if not length:
            return None
        length = length[0]
        data = list(self.Read(length))
        telegramType = data[0]
        crc = data[1]
        newCrc = 0xff & sum(data[2:])
        if eg.debugLevel:
            dataStr = " ".join(["%02X" % x for x in data])
            print(f"-> {startByte[0]:02X} {length:02X} " + dataStr)
        return telegramType, data[2:]


    def Read(self, numBytes):
        data = self.receiveThread.Read(numBytes, 1.0)
        if len(data) < numBytes:
            self.PrintError("FHZ read timeout error!")
        return data



    def GetTimeData(self):
        t_struct = time.localtime(self.nextTaskTime)
        year = t_struct.tm_year % 100
        return(
            0xc9, 0x02, 0x01, 0x61,
            year, t_struct.tm_mon, t_struct.tm_mday,
            t_struct.tm_hour, t_struct.tm_min
        )


    def TimeScheduleTask(self, repeats=1):
        """
        Send the current time 50 times and schedule the next execution at the
        next minute.
        """
        data = self.GetTimeData()
        for i in range(repeats):
            eg.actionThread.Func(self.WriteFhzNoWait)(*data)
        self.nextTaskTime += 60.0
        self.timeTask = eg.scheduler.AddTaskAbsolute(
            self.nextTaskTime,
            self.TimeScheduleTask
        )



class ActionBase(eg.ActionBase):
    defaultAddress = 0x094001
    funccode = None # must be assigned by subclass

    def __call__(self, address):
        x, a0 = divmod(address, 256)
        a2, a1 = divmod(x, 256)
        self.plugin.WriteFhz(0x04, 0x02, 0x01, 0x01, a2, a1, a0, self.funccode)


    def GetLabel(self, _address):
        return self.name


    def GetStringFromAddress(self, address):
        valueStr = ""
        for i in range(11, -1, -1):
            x = (address >> i*2) & 0x03
            valueStr += str(x + 1)
        return valueStr


    def GetAddressFromString(self, addressString):
        address = 0
        for i in range(12):
            address <<= 2
            address += int(addressString[i]) - 1
        return address


    def Configure(self, address=None):
        if address is None:
            address = self.defaultAddress

        panel = eg.ConfigPanel()

        maskedCtrl = masked.TextCtrl(
            parent=panel,
            mask="#### #### - ####",
            defaultValue="1111 1111 - 1111",
            excludeChars="056789",
            formatcodes="F",
            validRequired=False,
        )
        maskedCtrl.SetValue(self.GetStringFromAddress(address))

        panel.AddLine("Address:", maskedCtrl)

        while panel.Affirmed():
            address = self.GetAddressFromString(maskedCtrl.GetPlainValue())
            ActionBase.defaultAddress = address
            panel.SetResult(address)



class Dim(ActionBase):
    name = "Set dim-level"

    def __call__(self, address, level):
        x, a0 = divmod(address, 256)
        a2, a1 = divmod(x, 256)
        self.plugin.WriteFhz(0x04, 0x02, 0x01, 0x01, a2, a1, a0, level)


    def GetLabel(self, address, level):
        return "Set dim-level to %.02f %%" % (level * 100.00 / 16)


    def Configure(self, address=None, level=1):
        if address is None:
            address = self.defaultAddress
        panel = eg.ConfigPanel()

        maskedCtrl = masked.TextCtrl(
            parent=panel,
            mask="#### #### - ####",
            defaultValue="1111 1111 - 1111",
            excludeChars="056789",
            formatcodes="F",
            validRequired=False,
        )
        maskedCtrl.SetValue(self.GetStringFromAddress(address))

        def LevelCallback(value):
            return "%.02f %%" % (value * 100.00 / 16)

        levelCtrl = eg.Slider(
            panel,
            value=level,
            min=1,
            max=16,
            minLabel="6.25 %",
            maxLabel="100.00 %",
            style = wx.SL_AUTOTICKS|wx.SL_TOP,
            size=(300,-1),
            levelCallback=LevelCallback
        )
        levelCtrl.SetMinSize((300, -1))

        panel.AddLine("Address:", maskedCtrl)
        panel.AddLine("Level:", levelCtrl)

        while panel.Affirmed():
            address = self.GetAddressFromString(maskedCtrl.GetPlainValue())
            ActionBase.defaultAddress = address
            panel.SetResult(
                address,
                levelCtrl.GetValue(),
            )



class Off(ActionBase):
    funccode = 0x00



class On(ActionBase):
    funccode = 0x11



class ToggleDim(ActionBase):
    name = "Toggle dimming"
    funccode = 0x12



class DimUp(ActionBase):
    name = "Dim up"
    funccode = 0x13



class DimDown(ActionBase):
    name = "Dim down"
    funccode = 0x14



class Toggle(ActionBase):
    funccode = 0x15



class StartProgramTimer(ActionBase):
    name = "Start/stop programming timer"
    funccode = 0x16



class ResetToFactoryDefaults(ActionBase):
    name = "Reset to factory defaults"
    funccode = 0x1b

