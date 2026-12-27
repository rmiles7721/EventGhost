# -*- coding: utf-8 -*-
#
# plugins/Homeseer/__init__.py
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
    name="Homeseer",
    guid="{3B51BC0D-A030-4BF1-9E54-EBC3C236F582}",
    author=(
        "Smart Living",
        "krambriw",
        "rmiles7721",
    ),
    version="1.0.0",
    kind="external",
    description=(
        "Controls HomeSeer HS4 and triggers an event when a device changes."
    ),
    help="""
        Works with HomeSeer's JSON API. HomeSeer 2 is no longer supported.

        Events look like <b>Homeseer.Device.Kitchen.Lamp.On</b>, made of the
        device's location, name and status. The payload is a dictionary with
        the keys ref, name, location, location2, value, status, old_value and
        old_status.

        Devices can be given by reference number, as Location.Name, or by
        name alone if no other device has the same name.
    """,
    url="http://www.eventghost.net/forum/viewtopic.php?f=10&t=2692",
)

from fnmatch import fnmatchcase

import wx

from .client import BaseUrl, Client, HomeSeerError


class Text:
    address = "HomeSeer address:"
    username = "User name:"
    password = "Password:"
    loginHint = "Can stay empty if HomeSeer allows local access without login."
    interval = "Check for changes every (seconds):"
    devices = "Devices to watch:"
    devicesHint = (
        "Separate reference numbers or names with commas. * matches "
        "anything, for example 123, Kitchen.*. Empty means none."
    )
    repeats = "Also trigger when a device reports the same value again"
    connectionBox = "Connection"
    eventsBox = "Events"
    connected = "Connected to HomeSeer"
    disconnected = "Lost the connection to HomeSeer: %s"
    notStarted = "The Homeseer plugin is not started"
    device = "Device:"


class HomeseerPlugin(eg.PluginBase):
    text = Text

    def __init__(self):
        # The class name has to stay HomeseerPlugin for saved macros, but
        # events should not start with it
        self.info.eventPrefix = "Homeseer"
        self.client = None
        self.patterns = []
        self.repeats = False
        self.AddEvents(
            ("Connected", "The connection to HomeSeer is ready."),
            ("Disconnected", "The connection to HomeSeer was lost."),
        )
        # The first four existed in the HomeSeer 2 version. Their class names
        # and first parameters are kept, so that saved macros still load.
        self.AddAction(OnOffCommand)
        self.AddAction(OffCommand)
        self.AddAction(OnCommand)
        self.AddAction(Speak)
        self.AddAction(SetValue)
        self.AddAction(PressControl)
        self.AddAction(GetValue)
        self.AddAction(RunEvent)

    def __start__(
        self,
        hostname,
        username="",
        password="",
        devices="",
        repeats=False,
        interval=1.0,
    ):
        self.patterns = [
            item.strip().lower() for item in devices.split(",")
            if item.strip()
        ]
        self.repeats = repeats
        self.client = Client(
            hostname,
            username,
            str(password),
            interval=max(0.2, interval),
            onConnect=self.OnConnect,
            onDisconnect=self.OnDisconnect,
            onChange=self.OnChange,
            onError=self.PrintError,
        )
        self.client.Start()

    def __stop__(self):
        client, self.client = self.client, None
        if client is not None:
            client.Stop()

    def OnConnect(self):
        print(self.text.connected)
        self.TriggerEvent("Connected")

    def OnDisconnect(self, reason):
        self.PrintError(self.text.disconnected % reason)
        self.TriggerEvent("Disconnected")

    def OnChange(self, old, new):
        names = (str(new.ref), new.fullName.lower(), new.name.lower())
        if not any(
            fnmatchcase(name, pattern)
            for name in names for pattern in self.patterns
        ):
            return
        if not self.repeats and (
            (old.value, old.status) == (new.value, new.status)
        ):
            return
        self.TriggerEvent(
            "Device.%s.%s" % (new.fullName, new.status or new.value),
            {
                "ref": new.ref,
                "name": new.name,
                "location": new.location,
                "location2": new.location2,
                "value": new.value,
                "status": new.status,
                "old_value": old.value,
                "old_status": old.status,
            },
        )

    def Call(self, method, *args):
        """Call a method of the client and report errors to the user."""
        if self.client is None:
            raise self.Exception(self.text.notStarted)
        try:
            return getattr(self.client, method)(*args)
        except HomeSeerError as exc:
            raise self.Exception(str(exc)) from exc

    def DeviceCtrl(self, panel, value):
        """A text box that also lists the devices, when they are known."""
        devices = list(self.client.devices.values()) if self.client else []
        devices.sort(key=lambda device: device.fullName.lower())
        return panel.ComboBox(
            str(value), [device.label for device in devices], size=(320, -1)
        )

    def Configure(
        self,
        hostname="localhost",
        username="",
        password="",
        devices="",
        repeats=False,
        interval=1.0,
    ):
        text = self.text
        panel = eg.ConfigPanel()
        hostnameCtrl = panel.TextCtrl(hostname, size=(260, -1))
        usernameCtrl = panel.TextCtrl(username, size=(260, -1))
        passwordCtrl = panel.PasswordCtrl(password, size=(260, -1))
        devicesCtrl = panel.TextCtrl(devices, size=(260, -1))
        repeatsCtrl = panel.CheckBox(repeats, text.repeats)
        intervalCtrl = panel.SpinNumCtrl(
            interval, min=0.2, max=60, fractionWidth=1, increment=0.1
        )
        hint = panel.StaticText(text.devicesHint)
        hint.Wrap(260)
        connectionBox = panel.BoxedGroup(
            text.connectionBox,
            (text.address, hostnameCtrl),
            (text.username, usernameCtrl),
            (text.password, passwordCtrl),
            ("", text.loginHint),
        )
        eventsBox = panel.BoxedGroup(
            text.eventsBox,
            (text.devices, devicesCtrl),
            ("", hint),
            ("", repeatsCtrl),
            (text.interval, intervalCtrl),
        )
        eg.EqualizeWidths(
            connectionBox.GetColumnItems(0) + eventsBox.GetColumnItems(0)
        )
        panel.sizer.Add(connectionBox, 0, wx.EXPAND)
        panel.sizer.Add(eventsBox, 0, wx.EXPAND | wx.TOP, 10)

        def CheckAddress(event):
            try:
                BaseUrl(hostnameCtrl.GetValue())
            except ValueError:
                panel.EnableButtons(False)
            else:
                panel.EnableButtons(True)
            event.Skip()

        hostnameCtrl.Bind(wx.EVT_TEXT, CheckAddress)
        while panel.Affirmed():
            panel.SetResult(
                hostnameCtrl.GetValue(),
                usernameCtrl.GetValue(),
                passwordCtrl.GetValue(),
                devicesCtrl.GetValue(),
                repeatsCtrl.GetValue(),
                intervalCtrl.GetValue(),
            )


class DeviceAction(eg.ActionBase):
    """Base of the actions that only need a device."""
    on = None

    def __call__(self, deviceCode=""):
        self.plugin.Call("Switch", eg.ParseString(str(deviceCode)), self.on)

    def Configure(self, deviceCode=""):
        panel = eg.ConfigPanel()
        deviceCtrl = self.plugin.DeviceCtrl(panel, deviceCode)
        panel.AddLine(self.plugin.text.device, deviceCtrl)
        while panel.Affirmed():
            panel.SetResult(deviceCtrl.GetValue())


class OnOffCommand(DeviceAction):
    name = "Toggle"
    description = "Switches a device on if it is off, and off otherwise."
    on = None


class OffCommand(DeviceAction):
    name = "Turn Off"
    description = "Turns a device off."
    on = False


class OnCommand(DeviceAction):
    name = "Turn On"
    description = "Turns a device on."
    on = True


class SetValue(DeviceAction):
    name = "Set Value"
    description = (
        "Sets a device to a value, for example a dimmer to 40 or a "
        "thermostat setpoint to 21.5."
    )

    class text:
        value = "Value:"

    def __call__(self, device="", value="0"):
        value = eg.ParseString(str(value)).strip()
        try:
            float(value)
        except ValueError:
            raise self.Exception("Not a number: " + value) from None
        self.plugin.Call("SetValue", eg.ParseString(str(device)), value)

    def GetLabel(self, device="", value="0"):
        return "%s: %s = %s" % (self.name, device, value)

    def Configure(self, device="", value="0"):
        panel = eg.ConfigPanel()
        deviceCtrl = self.plugin.DeviceCtrl(panel, device)
        valueCtrl = panel.TextCtrl(str(value))
        panel.AddLine(self.plugin.text.device, deviceCtrl)
        panel.AddLine(self.text.value, valueCtrl)
        while panel.Affirmed():
            panel.SetResult(deviceCtrl.GetValue(), valueCtrl.GetValue())


class PressControl(DeviceAction):
    name = "Press Control"
    description = (
        "Uses one of a device's own controls by the name HomeSeer shows, "
        "for example Lock, Play or On Last Level."
    )

    class text:
        control = "Control:"
        load = "List controls"

    def __call__(self, device="", control=""):
        self.plugin.Call(
            "SetLabel",
            eg.ParseString(str(device)),
            eg.ParseString(control),
        )

    def GetLabel(self, device="", control=""):
        return "%s: %s, %s" % (self.name, device, control)

    def Configure(self, device="", control=""):
        plugin = self.plugin
        panel = eg.ConfigPanel()
        deviceCtrl = plugin.DeviceCtrl(panel, device)
        controlCtrl = panel.ComboBox(control, [], size=(200, -1))
        loadButton = panel.Button(self.text.load)

        def OnLoad(event):
            try:
                ref = plugin.Call("FindDevice", deviceCtrl.GetValue())
                labels = plugin.Call("GetLabels", ref)
            except eg.Exception as exc:
                plugin.PrintError(str(exc))
            else:
                value = controlCtrl.GetValue()
                controlCtrl.Set(labels)
                controlCtrl.SetValue(value or (labels[0] if labels else ""))
            event.Skip()

        loadButton.Bind(wx.EVT_BUTTON, OnLoad)
        panel.AddLine(plugin.text.device, deviceCtrl)
        panel.AddLine(self.text.control, controlCtrl, loadButton)
        while panel.Affirmed():
            panel.SetResult(deviceCtrl.GetValue(), controlCtrl.GetValue())


class GetValue(DeviceAction):
    name = "Get Value"
    description = (
        "Puts a device's current value, or its status text, in eg.result."
    )

    class text:
        status = "Get the status text instead of the number"

    def __call__(self, device="", status=False):
        result = self.plugin.Call("GetDevice", eg.ParseString(str(device)))
        return result.status if status else result.value

    def Configure(self, device="", status=False):
        panel = eg.ConfigPanel()
        deviceCtrl = self.plugin.DeviceCtrl(panel, device)
        statusCtrl = panel.CheckBox(status, self.text.status)
        panel.AddLine(self.plugin.text.device, deviceCtrl)
        panel.AddLine("", statusCtrl)
        while panel.Affirmed():
            panel.SetResult(deviceCtrl.GetValue(), statusCtrl.GetValue())


class RunEvent(eg.ActionBase):
    name = "Run Event"
    description = "Runs the actions of a HomeSeer event."

    class text:
        group = "Group:"
        event = "Event:"

    def __call__(self, group="", event=""):
        group, event = eg.ParseString(group), eg.ParseString(event)
        # HomeSeer's documentation names no error for an unknown event, so
        # check first. Upper and lower case do not matter to HomeSeer.
        known = [
            (knownGroup.lower(), knownName.lower())
            for knownGroup, knownName in self.plugin.Call("GetEvents")
        ]
        if (group.lower(), event.lower()) not in known:
            raise self.Exception(
                "HomeSeer has no event %s in the group %s" % (event, group)
            )
        self.plugin.Call("RunEvent", group, event)

    def GetLabel(self, group="", event=""):
        return "%s: %s, %s" % (self.name, group, event)

    def Configure(self, group="", event=""):
        try:
            events = self.plugin.Call("GetEvents")
        except eg.Exception as exc:
            self.plugin.PrintError(str(exc))
            events = []
        panel = eg.ConfigPanel()
        groups = sorted({item[0] for item in events}, key=str.lower)
        groupCtrl = panel.ComboBox(group, groups, size=(320, -1))
        eventCtrl = panel.ComboBox(event, [], size=(320, -1))

        def UpdateEvents(wxEvent=None):
            value = eventCtrl.GetValue()
            eventCtrl.Set([
                item[1] for item in events
                if item[0].lower() == groupCtrl.GetValue().lower()
            ])
            eventCtrl.SetValue(value)
            if wxEvent:
                wxEvent.Skip()

        UpdateEvents()
        groupCtrl.Bind(wx.EVT_TEXT, UpdateEvents)
        groupCtrl.Bind(wx.EVT_COMBOBOX, UpdateEvents)
        panel.AddLine(self.text.group, groupCtrl)
        panel.AddLine(self.text.event, eventCtrl)
        while panel.Affirmed():
            panel.SetResult(groupCtrl.GetValue(), eventCtrl.GetValue())


class Speak(eg.ActionBase):
    name = "Speak"
    description = "Speaks a text through HomeSeer's speaker clients."

    class text:
        speech = "Text:"
        host = "Speaker clients (optional):"
        hostHint = "Separate with commas, for example HomeTroller:Android"

    def __call__(self, speech="", host=""):
        self.plugin.Call(
            "Speak", eg.ParseString(speech), eg.ParseString(host).strip()
        )

    def Configure(self, speech="Hello Homeseer World.", host=""):
        panel = eg.ConfigPanel()
        speechCtrl = panel.TextCtrl(speech, size=(320, -1))
        hostCtrl = panel.TextCtrl(host, size=(320, -1))
        panel.AddLine(self.text.speech, speechCtrl)
        panel.AddLine(self.text.host, hostCtrl)
        panel.AddLine("", self.text.hostHint)
        while panel.Affirmed():
            panel.SetResult(speechCtrl.GetValue(), hostCtrl.GetValue())
