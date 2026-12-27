# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

import eg

eg.RegisterPlugin(
    name="Hardware Monitor",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{EF7FD905-3DD7-4F14-9EC4-8FE24316F6D6}",
    description=(
        "Reads temperatures, fan speeds and voltages from "
        "LibreHardwareMonitor. It only reads and never changes a fan."
    ),
    help="""
        LibreHardwareMonitor must be running with its web server turned on
        (Options, Remote Web Server, Run).

        Enter one alarm per line, for example
        <b>CPU hot = CPU Package &gt; 85, 80</b>. This triggers
        <b>HardwareMonitor.CPU hot</b> above 85 and
        <b>HardwareMonitor.CPU hot.Cleared</b> when it is back to 80. The
        second number is optional. Use &lt; for a fan that turns too slowly.

        A sensor can be given by name if the name exists once, or by the id
        shown in the Get Sensor action.
    """,
    url="https://github.com/LibreHardwareMonitor/LibreHardwareMonitor",
)

import wx

from .sensors import FindSensor, HardwareError, Monitor, ParseAlarms


class Text:
    address = "Address:"
    username = "User name (optional):"
    password = "Password (optional):"
    interval = "Read every (seconds):"
    alarms = "Alarms, one per line:"
    alarmsHint = "Name = sensor > limit, reset. Example: CPU hot = CPU Package > 85, 80"
    notConnected = "There are no readings from LibreHardwareMonitor"
    disconnected = "No readings from LibreHardwareMonitor: %s"


class HardwareMonitor(eg.PluginBase):
    text = Text

    def __init__(self):
        self.monitor = None
        self.AddEvents(
            ("Connected", "Readings are available."),
            ("Disconnected", "Readings are no longer available."),
        )
        self.AddAction(GetSensor)
        self.AddAction(GetAll)

    def __start__(
        self, address="127.0.0.1:8085", username="", password="", alarms="",
        interval=2.0,
    ):
        self.monitor = Monitor(
            address, username, str(password), ParseAlarms(alarms),
            max(1.0, interval),
            onConnect=self.OnConnect,
            onDisconnect=self.OnDisconnect,
            onAlarm=self.OnAlarm,
            onError=self.PrintError,
        )
        self.monitor.Start()

    def __stop__(self):
        monitor, self.monitor = self.monitor, None
        if monitor is not None:
            monitor.Stop()

    def OnConnect(self):
        self.TriggerEvent("Connected")

    def OnDisconnect(self, reason):
        self.PrintError(self.text.disconnected % reason)
        self.TriggerEvent("Disconnected")

    def OnAlarm(self, alarm, sensor, started):
        self.TriggerEvent(
            alarm.name if started else alarm.name + ".Cleared", sensor.value
        )

    def GetSensors(self):
        sensors = self.monitor.sensors if self.monitor else {}
        if not sensors:
            raise self.Exception(self.text.notConnected)
        return sensors

    def Configure(
        self, address="127.0.0.1:8085", username="", password="", alarms="",
        interval=2.0,
    ):
        text = self.text
        panel = eg.ConfigPanel()
        addressCtrl = panel.TextCtrl(address, size=(200, -1))
        usernameCtrl = panel.TextCtrl(username, size=(200, -1))
        passwordCtrl = panel.PasswordCtrl(password, size=(200, -1))
        intervalCtrl = panel.SpinNumCtrl(
            interval, min=1, max=60, fractionWidth=1, increment=1
        )
        alarmsCtrl = panel.TextCtrl(
            alarms, size=(400, 90), style=wx.TE_MULTILINE
        )
        errorCtrl = panel.StaticText("", size=(400, -1))
        grid = wx.FlexGridSizer(cols=2, vgap=6, hgap=5)
        for label, ctrl in (
            (text.address, addressCtrl),
            (text.username, usernameCtrl),
            (text.password, passwordCtrl),
            (text.interval, intervalCtrl),
        ):
            grid.Add(panel.StaticText(label), 0, wx.ALIGN_CENTER_VERTICAL)
            grid.Add(ctrl)
        panel.sizer.Add(grid)
        panel.sizer.Add(panel.StaticText(text.alarms), 0, wx.TOP, 10)
        panel.sizer.Add(alarmsCtrl, 1, wx.EXPAND | wx.TOP, 5)
        panel.sizer.Add(panel.StaticText(text.alarmsHint), 0, wx.TOP, 5)
        panel.sizer.Add(errorCtrl, 0, wx.EXPAND | wx.TOP, 5)

        def Check(event):
            message = ""
            try:
                ParseAlarms(alarmsCtrl.GetValue())
            except ValueError as exc:
                message = str(exc)
            errorCtrl.SetLabel(message)
            panel.EnableButtons(not message)
            event.Skip()

        alarmsCtrl.Bind(wx.EVT_TEXT, Check)
        while panel.Affirmed():
            panel.SetResult(
                addressCtrl.GetValue(),
                usernameCtrl.GetValue(),
                passwordCtrl.GetValue(),
                alarmsCtrl.GetValue(),
                intervalCtrl.GetValue(),
            )


class GetSensor(eg.ActionBase):
    name = "Get Sensor"
    description = "Puts the newest reading of a sensor in eg.result."

    class text:
        sensor = "Sensor:"

    def __call__(self, sensor=""):
        # the settings window appends the id in brackets
        name = eg.ParseString(sensor).strip()
        if name.endswith("]") and "[" in name:
            name = name[name.rindex("[") + 1:-1]
        try:
            return FindSensor(self.plugin.GetSensors(), name).value
        except HardwareError as exc:
            raise self.Exception(str(exc)) from exc

    def Configure(self, sensor=""):
        panel = eg.ConfigPanel()
        monitor = self.plugin.monitor
        choices = sorted(
            "%s [%s]" % (item.label, item.id)
            for item in (monitor.sensors.values() if monitor else ())
        )
        sensorCtrl = panel.ComboBox(sensor, choices, size=(420, -1))
        panel.AddLine(self.text.sensor, sensorCtrl)
        while panel.Affirmed():
            panel.SetResult(sensorCtrl.GetValue())


class GetAll(eg.ActionBase):
    name = "Get All Sensors"
    description = (
        "Puts a list of all sensors in eg.result, each a dictionary with the "
        "keys id, hardware, type, name, value and unit."
    )

    def __call__(self):
        return [
            {
                "id": sensor.id,
                "hardware": sensor.hardware,
                "type": sensor.kind,
                "name": sensor.name,
                "value": sensor.value,
                "unit": sensor.unit,
            }
            for sensor in self.plugin.GetSensors().values()
        ]
