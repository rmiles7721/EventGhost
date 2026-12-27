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
    name="Join",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{0C2DCB28-3006-4540-9551-0A6DA9656A18}",
    description=(
        "Controls Android phones and tablets with the Join app: "
        "notifications, speech, texts, volume, media and more."
    ),
    help="""
        Get your API key at joinjoaomgcd.appspot.com under Join API. Keep it
        secret, because it controls all your devices.

        The messages go through Join's service on the internet, so they also
        reach the phone away from home. To send events from the phone to
        EventGhost, use the Tasker plugin.
    """,
    url="https://joaoapps.com/join/api",
)

from threading import Thread

from .client import GROUPS, Client, JoinError


class Text:
    apiKey = "API key:"
    device = "Device:"
    notStarted = "The Join plugin is not started"


class Join(eg.PluginBase):
    text = Text

    def __init__(self):
        self.client = None
        self.AddAction(Notify)
        self.AddAction(SendCommand)
        self.AddAction(Speak)
        self.AddAction(SetClipboard)
        self.AddAction(OpenUrl)
        self.AddAction(OpenApp)
        self.AddAction(Ring)
        self.AddAction(SendSms)
        self.AddAction(Media)
        self.AddAction(SetVolume)

    def __start__(self, apiKey=""):
        self.client = Client(str(apiKey).strip())
        Thread(
            target=self.LoadDevices, args=(self.client,), daemon=True,
            name="Join",
        ).start()

    def __stop__(self):
        self.client = None

    def LoadDevices(self, client):
        try:
            client.LoadDevices()
        except JoinError as exc:
            if client is self.client:
                self.PrintError(str(exc))

    def Push(self, device, **values):
        if self.client is None:
            raise self.Exception(self.text.notStarted)
        try:
            self.client.Push(eg.ParseString(device), **values)
        except JoinError as exc:
            raise self.Exception(str(exc)) from exc

    def Configure(self, apiKey=""):
        panel = eg.ConfigPanel()
        apiKeyCtrl = panel.PasswordCtrl(apiKey, size=(280, -1))
        panel.AddLine(self.text.apiKey, apiKeyCtrl)
        while panel.Affirmed():
            panel.SetResult(apiKeyCtrl.GetValue())


class JoinAction(eg.ActionBase):
    """
    Base of all actions: a device and some text fields.

    fields holds (parameter of the Join API, label, default) for each field.
    """
    fields = ()
    fixed = {}

    def __call__(self, device="group.android", *values):
        push = dict(self.fixed)
        for index, (key, dummyLabel, default) in enumerate(self.fields):
            value = values[index] if index < len(values) else default
            push[key] = eg.ParseString(value)
        self.plugin.Push(device, **push)

    def GetLabel(self, device="group.android", *values):
        label = "%s: %s" % (self.name, device)
        return "%s, %s" % (label, values[0]) if values else label

    def Configure(self, device="group.android", *values):
        panel = eg.ConfigPanel()
        client = self.plugin.client
        names = sorted(client.devices) if client else []
        deviceCtrl = panel.ComboBox(
            device, names + list(GROUPS), size=(240, -1)
        )
        panel.AddLine(self.plugin.text.device, deviceCtrl)
        ctrls = []
        for index, (dummyKey, label, default) in enumerate(self.fields):
            value = values[index] if index < len(values) else default
            ctrl = panel.TextCtrl(value, size=(320, -1))
            panel.AddLine(label, ctrl)
            ctrls.append(ctrl)
        while panel.Affirmed():
            panel.SetResult(
                deviceCtrl.GetValue(), *[ctrl.GetValue() for ctrl in ctrls]
            )


class Notify(JoinAction):
    name = "Show Notification"
    description = "Shows a notification on the device."
    fields = (
        ("title", "Title:", "EventGhost"),
        ("text", "Text:", ""),
        ("url", "Open when touched (optional):", ""),
    )


class SendCommand(JoinAction):
    name = "Send Command"
    description = (
        "Sends a text to Join without a notification title. Tasker can react "
        "to it with its Join event."
    )
    fields = (("text", "Command:", "command=:=value"),)


class Speak(JoinAction):
    name = "Speak"
    description = "Speaks a text on the device."
    fields = (
        ("say", "Text:", ""),
        ("language", "Language (optional, for example en-US):", ""),
    )


class SetClipboard(JoinAction):
    name = "Set Clipboard"
    description = "Puts a text on the device's clipboard."
    fields = (("clipboard", "Text:", "{eg.WinApi.Clipboard.GetClipboardText()}"),)


class OpenUrl(JoinAction):
    name = "Open Web Page"
    description = "Opens a web address on the device."
    fields = (("url", "Address:", "https://"),)


class OpenApp(JoinAction):
    name = "Open App"
    description = "Opens an app on the device."
    fields = (("app", "Name of the app:", ""),)


class Ring(JoinAction):
    name = "Ring Device"
    description = "Makes the device ring loudly, to find it."
    fixed = {"find": "true"}


class SendSms(JoinAction):
    name = "Send Text Message"
    description = (
        "Sends a text message (SMS) from the device. Your phone plan's "
        "charges apply."
    )
    fields = (
        ("smsnumber", "Phone number:", ""),
        ("smstext", "Text:", ""),
    )


class ChoiceAction(JoinAction):
    """Base of the actions with a list and an optional text field."""
    choices = ()

    def GetPush(self, choice, value):
        raise NotImplementedError

    def __call__(self, device="group.android", choice="", value=""):
        choice = choice or self.choices[0]
        if choice not in self.choices:
            raise self.Exception("Unknown choice: " + choice)
        self.plugin.Push(
            device, **self.GetPush(choice, eg.ParseString(value).strip())
        )

    def GetLabel(self, device="group.android", choice="", value=""):
        return "%s: %s, %s %s" % (self.name, device, choice, value)

    def Configure(self, device="group.android", choice="", value=""):
        panel = eg.ConfigPanel()
        client = self.plugin.client
        names = sorted(client.devices) if client else []
        deviceCtrl = panel.ComboBox(
            device, names + list(GROUPS), size=(240, -1)
        )
        choiceCtrl = panel.Choice(
            self.choices.index(choice) if choice in self.choices else 0,
            self.choices,
        )
        valueCtrl = panel.TextCtrl(value, size=(240, -1))
        panel.AddLine(self.plugin.text.device, deviceCtrl)
        panel.AddLine(self.choiceLabel, choiceCtrl)
        panel.AddLine(self.valueLabel, valueCtrl)
        while panel.Affirmed():
            panel.SetResult(
                deviceCtrl.GetValue(),
                self.choices[choiceCtrl.GetValue()],
                valueCtrl.GetValue(),
            )


class Media(ChoiceAction):
    name = "Control Media"
    description = "Controls music and videos on the device."
    choices = ("playpause", "play", "pause", "next", "back")
    choiceLabel = "Command:"
    valueLabel = "App (optional):"

    def GetPush(self, choice, value):
        return {choice: "true", "mediaApp": value}


class SetVolume(ChoiceAction):
    name = "Set Volume"
    description = (
        "Sets a volume. The highest number depends on the device, often 15."
    )
    choices = ("mediaVolume", "ringVolume", "alarmVolume")
    choiceLabel = "Volume:"
    valueLabel = "Level:"

    def GetPush(self, choice, value):
        if not value.isdigit():
            raise self.Exception("Not a number: " + value)
        return {choice: value}
