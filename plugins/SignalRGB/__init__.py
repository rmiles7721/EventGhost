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
    name="SignalRGB",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{57221C83-2EF3-4B37-A300-2BC51D5450ED}",
    description=(
        "Controls SignalRGB's lighting: effects, presets, layouts, "
        "brightness, on and off. It has no access to fans."
    ),
    help="""
        Needs SignalRGB Pro. SignalRGB must be running on this PC with a
        signed-in user.

        Events: <b>SignalRGB.On</b>, <b>SignalRGB.Off</b>,
        <b>SignalRGB.Effect.Neon Shift</b> and <b>SignalRGB.Brightness</b>.
        They arrive whatever caused the change.
    """,
    url="https://docs.signalrgb.com/developer/signalrgb-api/introduction/",
)

from .api import Api, SignalRgbError


class Text:
    port = "Port of SignalRGB's API:"
    interval = "Check for changes every (seconds):"
    notStarted = "The SignalRGB plugin is not started"
    disconnected = "SignalRGB is not available: %s"


class SignalRGB(eg.PluginBase):
    text = Text

    def __init__(self):
        self.api = None
        self.AddEvents(
            ("Connected", "SignalRGB is available."),
            ("Disconnected", "SignalRGB is no longer available."),
            ("On", "The lighting was turned on."),
            ("Off", "The lighting was turned off."),
        )
        self.AddAction(ApplyEffect)
        self.AddAction(ApplyPreset)
        self.AddAction(NextEffect)
        self.AddAction(PreviousEffect)
        self.AddAction(RandomEffect)
        self.AddAction(TurnOn)
        self.AddAction(TurnOff)
        self.AddAction(Toggle)
        self.AddAction(SetBrightness)
        self.AddAction(SetLayout)
        self.AddAction(GetState)

    def __start__(self, port=16038, interval=2.0):
        self.api = Api(
            port,
            max(0.5, interval),
            onConnect=self.OnConnect,
            onDisconnect=self.OnDisconnect,
            onChange=self.OnChange,
        )
        self.api.Start()

    def __stop__(self):
        api, self.api = self.api, None
        if api is not None:
            api.Stop()

    def OnConnect(self):
        self.TriggerEvent("Connected")

    def OnDisconnect(self, reason):
        self.PrintError(self.text.disconnected % reason)
        self.TriggerEvent("Disconnected")

    def OnChange(self, kind, value):
        if kind == "Effect":
            self.TriggerEvent("Effect.%s" % value)
        else:
            self.TriggerEvent(kind, value)

    def Call(self, method, *args):
        if self.api is None:
            raise self.Exception(self.text.notStarted)
        try:
            return getattr(self.api, method)(*args)
        except SignalRgbError as exc:
            raise self.Exception(str(exc)) from exc

    def Names(self, method):
        """Names for a list in a settings window, empty if unavailable."""
        try:
            return sorted(self.Call(method), key=str.lower)
        except eg.Exception as exc:
            self.PrintError(str(exc))
            return []

    def Configure(self, port=16038, interval=2.0):
        panel = eg.ConfigPanel()
        portCtrl = panel.SpinIntCtrl(port, min=1, max=65535)
        intervalCtrl = panel.SpinNumCtrl(
            interval, min=0.5, max=60, fractionWidth=1, increment=0.5
        )
        panel.AddLine(self.text.port, portCtrl)
        panel.AddLine(self.text.interval, intervalCtrl)
        while panel.Affirmed():
            panel.SetResult(portCtrl.GetValue(), intervalCtrl.GetValue())


class ApplyEffect(eg.ActionBase):
    name = "Apply Effect"
    description = "Shows an installed effect."

    class text:
        effect = "Effect:"

    def __call__(self, effect=""):
        self.plugin.Call("ApplyEffect", eg.ParseString(effect))

    def Configure(self, effect=""):
        names = self.plugin.Names("GetEffects")
        panel = eg.ConfigPanel()
        effectCtrl = panel.ComboBox(effect, names, size=(280, -1))
        panel.AddLine(self.text.effect, effectCtrl)
        while panel.Affirmed():
            panel.SetResult(effectCtrl.GetValue())


class ApplyPreset(eg.ActionBase):
    name = "Apply Preset"
    description = "Shows an effect with one of its saved presets."

    class text:
        effect = "Effect:"
        preset = "Preset:"

    def __call__(self, effect="", preset=""):
        self.plugin.Call(
            "ApplyPreset", eg.ParseString(effect), eg.ParseString(preset)
        )

    def Configure(self, effect="", preset=""):
        names = self.plugin.Names("GetEffects")
        panel = eg.ConfigPanel()
        effectCtrl = panel.ComboBox(effect, names, size=(280, -1))
        presetCtrl = panel.TextCtrl(preset, size=(280, -1))
        panel.AddLine(self.text.effect, effectCtrl)
        panel.AddLine(self.text.preset, presetCtrl)
        while panel.Affirmed():
            panel.SetResult(effectCtrl.GetValue(), presetCtrl.GetValue())


class NextEffect(eg.ActionBase):
    name = "Next Effect"
    description = (
        "Goes forward in the effect history, or shows a random effect at "
        "its end."
    )

    def __call__(self):
        self.plugin.Call("Step", "next")


class PreviousEffect(eg.ActionBase):
    name = "Previous Effect"
    description = "Goes back in the effect history."

    def __call__(self):
        self.plugin.Call("Step", "previous")


class RandomEffect(eg.ActionBase):
    name = "Random Effect"
    description = "Shows a random installed effect."

    def __call__(self):
        self.plugin.Call("Step", "shuffle")


class TurnOn(eg.ActionBase):
    name = "Turn On"
    description = "Turns the lighting on."

    def __call__(self):
        self.plugin.Call("SetEnabled", True)


class TurnOff(eg.ActionBase):
    name = "Turn Off"
    description = "Turns the lighting off. All devices go dark."

    def __call__(self):
        self.plugin.Call("SetEnabled", False)


class Toggle(eg.ActionBase):
    name = "Toggle"
    description = "Turns the lighting on if it is off, and off otherwise."

    def __call__(self):
        self.plugin.Call("SetEnabled", not self.plugin.Call("GetState")["on"])


class SetBrightness(eg.ActionBase):
    name = "Set Brightness"
    description = "Sets the brightness of all lighting."

    class text:
        percent = "Percent:"

    def __call__(self, percent=100):
        self.plugin.Call("SetBrightness", percent)

    def GetLabel(self, percent=100):
        return "%s: %d%%" % (self.name, percent)

    def Configure(self, percent=100):
        panel = eg.ConfigPanel()
        percentCtrl = panel.SpinIntCtrl(percent, min=0, max=100)
        panel.AddLine(self.text.percent, percentCtrl)
        while panel.Affirmed():
            panel.SetResult(percentCtrl.GetValue())


class SetLayout(eg.ActionBase):
    name = "Set Layout"
    description = "Switches to one of your device layouts."

    class text:
        layout = "Layout:"

    def __call__(self, layout=""):
        self.plugin.Call("SetLayout", eg.ParseString(layout))

    def Configure(self, layout=""):
        names = self.plugin.Names("GetLayouts")
        panel = eg.ConfigPanel()
        layoutCtrl = panel.ComboBox(layout, names, size=(280, -1))
        panel.AddLine(self.text.layout, layoutCtrl)
        while panel.Affirmed():
            panel.SetResult(layoutCtrl.GetValue())


class GetState(eg.ActionBase):
    name = "Get State"
    description = (
        "Puts a dictionary with the keys effect, on and brightness in "
        "eg.result."
    )

    def __call__(self):
        return self.plugin.Call("GetState")
