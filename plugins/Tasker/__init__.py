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
    name="Tasker",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{699A1019-E8E8-482F-AF4D-77FAFB3AC252}",
    description=(
        "Exchanges events with Tasker on Android phones, directly over the "
        "home network."
    ),
    help="""
        <b>From EventGhost to the phone.</b> In Tasker, create a profile with
        the event Net, HTTP Request. Choose the method POST, a port such as
        1821 and the path /eventghost. In its task, %http_request_body.event
        is the event name, %http_request_body.payload the payload and
        %http_request_body.password the password from the settings here.
        Compare the password before doing anything important. To send an
        answer back, use the action HTTP Response with %http_request_id.
        <p>
        <b>From the phone to EventGhost.</b> In a Tasker task, use the action
        HTTP Request with the method POST, the URL
        http://<i>address of this PC</i>:1822/Doorbell and the header
        Password:<i>your password</i>. This triggers <b>Tasker.Doorbell</b>.
        The body becomes the payload.
        <p>
        Messages are not encrypted, so use this at home only. Windows may ask
        whether EventGhost may receive connections. Allow it for private
        networks.
    """,
    url="https://tasker.joaoapps.com/userguide/en/help/eh_http_request.html",
)

import json

import wx

from .link import ParsePhones, Send, Server, TaskerError


class Text:
    phones = "Phones, one per line:"
    phonesHint = "Name = address:port, for example Pixel = 192.168.1.60:1821"
    password = "Password:"
    receive = "Receive events from Tasker on port"
    needPassword = "Enter a password to receive events."
    portBusy = "Cannot receive events on port %d: %s"
    phone = "Phone:"
    unknownPhone = "There is no phone named %s in the plugin's settings"
    notStarted = "The Tasker plugin is not started"


def ParsePayload(text):
    """
    Read JSON if the text is a JSON object or list, and plain text otherwise.

    The {expressions} are replaced after parsing, because JSON uses braces too.
    """
    def Replace(value):
        if isinstance(value, str):
            return eg.ParseString(value)
        if isinstance(value, list):
            return [Replace(item) for item in value]
        if isinstance(value, dict):
            return {key: Replace(item) for key, item in value.items()}
        return value

    try:
        value = json.loads(text)
    except ValueError:
        value = text
    return Replace(value)


class Tasker(eg.PluginBase):
    text = Text

    def __init__(self):
        self.phones = None
        self.password = ""
        self.server = None
        self.AddAction(SendEvent)

    def __start__(self, phones="", password="", receive=True, port=1822):
        self.phones = ParsePhones(phones)
        self.password = str(password)
        if not receive:
            return
        if not self.password:
            self.PrintError(self.text.needPassword)
            return
        try:
            self.server = Server(port, self.password, self.TriggerEvent)
        except OSError as exc:
            self.PrintError(self.text.portBusy % (port, exc))
            return
        self.server.Start()

    def __stop__(self):
        self.phones = None
        server, self.server = self.server, None
        if server is not None:
            server.Stop()

    def FindPhone(self, name):
        if self.phones is None:
            raise self.Exception(self.text.notStarted)
        name = name.strip()
        if not name and len(self.phones) == 1:
            return next(iter(self.phones.values()))
        for known, address in self.phones.items():
            if known.lower() == name.lower():
                return address
        raise self.Exception(self.text.unknownPhone % name)

    def Configure(self, phones="", password="", receive=True, port=1822):
        text = self.text
        panel = eg.ConfigPanel()
        phonesCtrl = panel.TextCtrl(
            phones, size=(360, 80), style=wx.TE_MULTILINE
        )
        passwordCtrl = panel.PasswordCtrl(password, size=(200, -1))
        receiveCtrl = panel.CheckBox(receive, text.receive)
        portCtrl = panel.SpinIntCtrl(port, min=1, max=65535)
        errorCtrl = panel.StaticText("", size=(360, -1))
        passwordRow = wx.BoxSizer(wx.HORIZONTAL)
        passwordRow.Add(
            panel.StaticText(text.password), 0,
            wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 5
        )
        passwordRow.Add(passwordCtrl)
        portRow = wx.BoxSizer(wx.HORIZONTAL)
        portRow.Add(receiveCtrl, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 5)
        portRow.Add(portCtrl)
        panel.sizer.Add(panel.StaticText(text.phones))
        panel.sizer.Add(phonesCtrl, 1, wx.EXPAND | wx.TOP, 5)
        panel.sizer.Add(panel.StaticText(text.phonesHint), 0, wx.TOP, 5)
        panel.sizer.Add(passwordRow, 0, wx.TOP, 10)
        panel.sizer.Add(portRow, 0, wx.TOP, 10)
        panel.sizer.Add(errorCtrl, 0, wx.EXPAND | wx.TOP, 5)

        def Check(event=None):
            message = ""
            try:
                ParsePhones(phonesCtrl.GetValue())
            except ValueError as exc:
                message = str(exc)
            if receiveCtrl.GetValue() and not str(passwordCtrl.GetValue()):
                message = message or text.needPassword
            errorCtrl.SetLabel(message)
            panel.EnableButtons(not message)
            if event is not None:
                event.Skip()

        phonesCtrl.Bind(wx.EVT_TEXT, Check)
        passwordCtrl.Bind(wx.EVT_TEXT, Check)
        receiveCtrl.Bind(wx.EVT_CHECKBOX, Check)
        while panel.Affirmed():
            panel.SetResult(
                phonesCtrl.GetValue(),
                passwordCtrl.GetValue(),
                receiveCtrl.GetValue(),
                portCtrl.GetValue(),
            )


class SendEvent(eg.ActionBase):
    name = "Send Event to Tasker"
    description = (
        "Starts the HTTP Request profile on a phone. Tasker's answer is put "
        "in eg.result."
    )

    class text:
        event = "Event name:"
        payload = "Payload (optional):"
        payloadHint = "Can contain expressions such as {eg.event.payload}"

    def __call__(self, phone="", event="", payload=""):
        address = self.plugin.FindPhone(eg.ParseString(phone))
        payload = ParsePayload(payload)
        try:
            return Send(
                address, self.plugin.password, eg.ParseString(event), payload
            )
        except TaskerError as exc:
            raise self.Exception(str(exc)) from exc

    def GetLabel(self, phone="", event="", payload=""):
        label = "%s: %s" % (self.name, event)
        return "%s (%s)" % (label, phone) if phone else label

    def Configure(self, phone="", event="", payload=""):
        panel = eg.ConfigPanel()
        phoneCtrl = panel.ComboBox(
            phone, sorted(self.plugin.phones or {}), size=(200, -1)
        )
        eventCtrl = panel.TextCtrl(event, size=(320, -1))
        payloadCtrl = panel.TextCtrl(payload, size=(320, -1))
        panel.AddLine(self.plugin.text.phone, phoneCtrl)
        panel.AddLine(self.text.event, eventCtrl)
        panel.AddLine(self.text.payload, payloadCtrl)
        panel.AddLine("", self.text.payloadHint)
        while panel.Affirmed():
            panel.SetResult(
                phoneCtrl.GetValue(),
                eventCtrl.GetValue(),
                payloadCtrl.GetValue(),
            )
