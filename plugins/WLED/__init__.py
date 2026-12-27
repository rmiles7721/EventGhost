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
    name="WLED",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{AB89B67F-913B-4937-9C8A-63516E4503E2}",
    description=(
        "Controls WLED lights over the local network and triggers an event "
        "when one of them changes."
    ),
    help="""
        Enter one light per line in the settings, as a name and an address,
        for example <b>Desk = 192.168.1.50</b>.

        Events look like <b>WLED.Desk.On</b>, <b>WLED.Desk.Off</b>,
        <b>WLED.Desk.Brightness</b>, <b>WLED.Desk.Preset.Movie</b> and
        <b>WLED.Desk.Effect.Rainbow</b>. They arrive whatever caused the
        change, including the WLED app and wall switches.
    """,
    url="https://kno.wled.ge/interfaces/json-api/",
)

import json
from concurrent.futures import ThreadPoolExecutor

import wx

from .light import Light, WledError


class Text:
    lights = "Lights, one per line:"
    lightsHint = "Name = address, for example Desk = 192.168.1.50"
    badLine = "This line needs a name and an address: %s"
    duplicate = "Two lights are named %s"
    light = "Light:"
    allLights = "All lights"
    unknownLight = "There is no light named %s in the plugin's settings"
    notStarted = "The WLED plugin is not started"
    disconnected = "%s: connection lost (%s)"


def ParseLights(text):
    """Read the settings text into a {name: address} dictionary."""
    lights = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        name, dummy, address = (part.strip() for part in line.partition("="))
        if not name or not address:
            raise ValueError(Text.badLine % line.strip())
        if name.lower() in (known.lower() for known in lights):
            raise ValueError(Text.duplicate % name)
        lights[name] = address
    return lights


def FromPercent(percent):
    return round(max(0, min(100, percent)) * 255 / 100)


class WLED(eg.PluginBase):
    text = Text

    def __init__(self):
        self.lights = None
        self.AddAction(TurnOn)
        self.AddAction(TurnOff)
        self.AddAction(Toggle)
        self.AddAction(SetBrightness)
        self.AddAction(ChangeBrightness)
        self.AddAction(SetColour)
        self.AddAction(SetEffect)
        self.AddAction(RunPreset)
        self.AddAction(Nightlight)
        self.AddAction(GetState)
        self.AddAction(SendCommand)

    def __start__(self, lights=""):
        self.lights = {
            name: Light(
                name,
                address,
                onConnect=self.OnConnect,
                onDisconnect=self.OnDisconnect,
                onChange=self.OnChange,
                onError=self.OnError,
            )
            for name, address in ParseLights(lights).items()
        }
        for light in self.lights.values():
            light.Start()

    def __stop__(self):
        lights, self.lights = self.lights or {}, None
        for light in lights.values():
            light.RequestStop()
        for light in lights.values():
            light.Join(1)

    def OnConnect(self, light):
        self.TriggerEvent(light.name + ".Connected")

    def OnDisconnect(self, light, reason):
        self.PrintError(self.text.disconnected % (light.name, reason))
        self.TriggerEvent(light.name + ".Disconnected")

    def OnError(self, light, message):
        self.PrintError("%s: %s" % (light.name, message))

    def OnChange(self, light, kind, value):
        suffix = "%s.%s" % (light.name, kind)
        if kind == "Brightness":
            self.TriggerEvent(suffix, round(value * 100 / 255))
        elif kind == "Preset":
            name = light.presets.get(value, str(value))
            self.TriggerEvent("%s.%s" % (suffix, name), value)
        elif kind == "Effect":
            names = light.effects
            name = names[value] if value < len(names) else str(value)
            self.TriggerEvent("%s.%s" % (suffix, name), value)
        else:
            self.TriggerEvent(suffix)

    def FindLights(self, name):
        """The light with this name, or all of them if it is empty."""
        if self.lights is None:
            raise self.Exception(self.text.notStarted)
        name = eg.ParseString(name).strip()
        if not name:
            return list(self.lights.values())
        for light in self.lights.values():
            if light.name.lower() == name.lower():
                return [light]
        raise self.Exception(self.text.unknownLight % name)

    def Send(self, name, makeCommand):
        """
        Send a command to one light or to all of them at the same time.

        :param makeCommand: called with each light, returns its command.
        """
        def SendTo(light):
            try:
                light.Send(makeCommand(light))
            except WledError as exc:
                return "%s: %s" % (light.name, exc)
            return None

        lights = self.FindLights(name)
        if not lights:
            return
        with ThreadPoolExecutor(len(lights)) as pool:
            errors = [error for error in pool.map(SendTo, lights) if error]
        if errors:
            raise self.Exception("; ".join(errors))

    def LightCtrl(self, panel, light):
        return panel.ComboBox(
            light, [""] + sorted(self.lights or {}), size=(200, -1)
        )

    def Names(self, attribute):
        """Effect, palette or preset names of all lights, for the lists."""
        names = set()
        for light in (self.lights or {}).values():
            values = getattr(light, attribute)
            if isinstance(values, dict):
                values = values.values()
            names.update(values)
        return sorted(names - {"RSVD", "-"}, key=str.lower)

    def Configure(self, lights=""):
        panel = eg.ConfigPanel()
        lightsCtrl = panel.TextCtrl(
            lights, size=(360, 150), style=wx.TE_MULTILINE
        )
        errorCtrl = panel.StaticText("", size=(360, -1))
        panel.sizer.Add(panel.StaticText(self.text.lights))
        panel.sizer.Add(lightsCtrl, 1, wx.EXPAND | wx.TOP, 5)
        panel.sizer.Add(
            panel.StaticText(self.text.lightsHint), 0, wx.TOP, 5
        )
        panel.sizer.Add(errorCtrl, 0, wx.EXPAND | wx.TOP, 5)

        def Check(event):
            try:
                ParseLights(lightsCtrl.GetValue())
            except ValueError as exc:
                errorCtrl.SetLabel(str(exc))
                panel.EnableButtons(False)
            else:
                errorCtrl.SetLabel("")
                panel.EnableButtons(True)
            event.Skip()

        lightsCtrl.Bind(wx.EVT_TEXT, Check)
        while panel.Affirmed():
            panel.SetResult(lightsCtrl.GetValue())


class LightAction(eg.ActionBase):
    """Base of the actions that only need a light."""
    command = None

    def __call__(self, light=""):
        self.plugin.Send(light, lambda dummyLight: self.command)

    def GetLabel(self, light="", *dummyArgs):
        return "%s: %s" % (self.name, light or self.plugin.text.allLights)

    def Configure(self, light=""):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        panel.AddLine(self.plugin.text.light, lightCtrl)
        while panel.Affirmed():
            panel.SetResult(lightCtrl.GetValue())


class TurnOn(LightAction):
    name = "Turn On"
    description = "Turns a light on. Leave the light empty for all lights."
    command = {"on": True}


class TurnOff(LightAction):
    name = "Turn Off"
    description = "Turns a light off. Leave the light empty for all lights."
    command = {"on": False}


class Toggle(LightAction):
    name = "Toggle"
    description = (
        "Switches a light to the opposite state. Leave the light empty for "
        "all lights."
    )
    command = {"on": "t"}


class PercentAction(LightAction):
    """Base of the actions with a light and a percentage."""
    minimum = 0
    default = 50

    class text:
        percent = "Percent:"

    def GetCommand(self, percent):
        raise NotImplementedError

    def __call__(self, light="", percent=None):
        percent = self.default if percent is None else percent
        command = self.GetCommand(percent)
        self.plugin.Send(light, lambda dummyLight: command)

    def GetLabel(self, light="", percent=None):
        percent = self.default if percent is None else percent
        return "%s (%d%%)" % (LightAction.GetLabel(self, light), percent)

    def Configure(self, light="", percent=None):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        percentCtrl = panel.SpinIntCtrl(
            self.default if percent is None else percent,
            min=self.minimum,
            max=100,
        )
        panel.AddLine(self.plugin.text.light, lightCtrl)
        panel.AddLine(self.text.percent, percentCtrl)
        while panel.Affirmed():
            panel.SetResult(lightCtrl.GetValue(), percentCtrl.GetValue())


class SetBrightness(PercentAction):
    name = "Set Brightness"
    description = "Sets the brightness. 0 turns the light off."

    def GetCommand(self, percent):
        value = FromPercent(percent)
        return {"on": True, "bri": value} if value else {"on": False}


class ChangeBrightness(PercentAction):
    name = "Change Brightness"
    description = (
        "Makes a light brighter, or dimmer if the number is negative."
    )
    minimum = -100
    default = 10

    def GetCommand(self, percent):
        value = round(max(-100, min(100, percent)) * 255 / 100)
        # WLED adds this to the current value and stops at 0 and 255
        return {"bri": "~%d" % value}


class SetColour(LightAction):
    name = "Set Colour"
    description = (
        "Shows one colour. This also turns the light on and stops the "
        "current effect."
    )

    class text:
        colour = "Colour:"

    def __call__(self, light="", colour=(255, 255, 255)):
        command = {
            "on": True,
            "seg": {"fx": 0, "col": [list(colour)[:3]]},
        }
        self.plugin.Send(light, lambda dummyLight: command)

    def GetLabel(self, light="", colour=(255, 255, 255)):
        return "%s (#%02X%02X%02X)" % (
            (LightAction.GetLabel(self, light),) + tuple(colour)[:3]
        )

    def Configure(self, light="", colour=(255, 255, 255)):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        colourCtrl = panel.ColourSelectButton(colour)
        panel.AddLine(self.plugin.text.light, lightCtrl)
        panel.AddLine(self.text.colour, colourCtrl)
        while panel.Affirmed():
            panel.SetResult(
                lightCtrl.GetValue(), tuple(colourCtrl.GetValue())[:3]
            )


class SetEffect(LightAction):
    name = "Set Effect"
    description = (
        "Starts an effect and turns the light on. The lists are filled "
        "from the lights that are connected."
    )

    class text:
        effect = "Effect:"
        palette = "Palette (optional):"
        speed = "Speed (%):"
        intensity = "Intensity (%):"

    def __call__(
        self, light="", effect="Solid", palette="", speed=50, intensity=50
    ):
        effect = eg.ParseString(effect)
        palette = eg.ParseString(palette)

        def MakeCommand(target):
            segment = {
                "fx": target.FindEffect(effect),
                "sx": FromPercent(speed),
                "ix": FromPercent(intensity),
            }
            if palette.strip():
                segment["pal"] = target.FindPalette(palette)
            return {"on": True, "seg": segment}

        self.plugin.Send(light, MakeCommand)

    def GetLabel(self, light="", effect="Solid", *dummyArgs):
        return "%s (%s)" % (LightAction.GetLabel(self, light), effect)

    def Configure(
        self, light="", effect="Solid", palette="", speed=50, intensity=50
    ):
        text = self.text
        plugin = self.plugin
        panel = eg.ConfigPanel()
        lightCtrl = plugin.LightCtrl(panel, light)
        effectCtrl = panel.ComboBox(effect, plugin.Names("effects"))
        paletteCtrl = panel.ComboBox(palette, plugin.Names("palettes"))
        speedCtrl = panel.SpinIntCtrl(speed, min=0, max=100)
        intensityCtrl = panel.SpinIntCtrl(intensity, min=0, max=100)
        panel.AddLine(plugin.text.light, lightCtrl)
        panel.AddLine(text.effect, effectCtrl)
        panel.AddLine(text.palette, paletteCtrl)
        panel.AddLine(text.speed, speedCtrl)
        panel.AddLine(text.intensity, intensityCtrl)
        while panel.Affirmed():
            panel.SetResult(
                lightCtrl.GetValue(),
                effectCtrl.GetValue(),
                paletteCtrl.GetValue(),
                speedCtrl.GetValue(),
                intensityCtrl.GetValue(),
            )


class RunPreset(LightAction):
    name = "Run Preset"
    description = (
        "Starts a preset or playlist that is saved on the light, by name "
        "or number."
    )

    class text:
        preset = "Preset:"

    def __call__(self, light="", preset="1"):
        preset = eg.ParseString(preset)
        self.plugin.Send(
            light, lambda target: {"ps": target.FindPreset(preset)}
        )

    def GetLabel(self, light="", preset="1"):
        return "%s (%s)" % (LightAction.GetLabel(self, light), preset)

    def Configure(self, light="", preset="1"):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        presetCtrl = panel.ComboBox(preset, self.plugin.Names("presets"))
        panel.AddLine(self.plugin.text.light, lightCtrl)
        panel.AddLine(self.text.preset, presetCtrl)
        while panel.Affirmed():
            panel.SetResult(lightCtrl.GetValue(), presetCtrl.GetValue())


class Nightlight(LightAction):
    name = "Start Nightlight"
    description = "Fades a light to a target brightness over some minutes."

    class text:
        minutes = "Minutes:"
        target = "Final brightness (%):"

    def __call__(self, light="", minutes=30, target=0):
        command = {
            "on": True,
            "nl": {
                "on": True,
                "dur": max(1, min(255, minutes)),
                "mode": 1,  # fade
                "tbri": FromPercent(target),
            },
        }
        self.plugin.Send(light, lambda dummyLight: command)

    def Configure(self, light="", minutes=30, target=0):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        minutesCtrl = panel.SpinIntCtrl(minutes, min=1, max=255)
        targetCtrl = panel.SpinIntCtrl(target, min=0, max=100)
        panel.AddLine(self.plugin.text.light, lightCtrl)
        panel.AddLine(self.text.minutes, minutesCtrl)
        panel.AddLine(self.text.target, targetCtrl)
        while panel.Affirmed():
            panel.SetResult(
                lightCtrl.GetValue(),
                minutesCtrl.GetValue(),
                targetCtrl.GetValue(),
            )


class GetState(LightAction):
    name = "Get State"
    description = (
        "Puts a light's full state in eg.result, as a dictionary with keys "
        "such as on, bri and ps. For all lights, the result is a dictionary "
        "of these with the light names as keys."
    )

    def __call__(self, light=""):
        states = {}
        for target in self.plugin.FindLights(light):
            try:
                states[target.name] = target.GetState()
            except WledError as exc:
                raise self.Exception(
                    "%s: %s" % (target.name, exc)
                ) from exc
        if eg.ParseString(light).strip():
            return next(iter(states.values()))
        return states


class SendCommand(LightAction):
    name = "Send JSON Command"
    description = "Sends any command of WLED's JSON API."

    class text:
        command = "Command (JSON):"
        badCommand = "The command must be a JSON object: %s"

    def __call__(self, light="", command="{\"on\": true}"):
        try:
            data = json.loads(command)
        except ValueError as exc:
            raise self.Exception(self.text.badCommand % exc) from exc
        if not isinstance(data, dict):
            raise self.Exception(self.text.badCommand % command)
        self.plugin.Send(light, lambda dummyLight: data)

    def Configure(self, light="", command="{\"on\": true}"):
        panel = eg.ConfigPanel()
        lightCtrl = self.plugin.LightCtrl(panel, light)
        commandCtrl = panel.TextCtrl(
            command, size=(320, 90), style=wx.TE_MULTILINE
        )
        panel.AddLine(self.plugin.text.light, lightCtrl)
        panel.AddLine(self.text.command, commandCtrl)
        while panel.Affirmed():
            panel.SetResult(lightCtrl.GetValue(), commandCtrl.GetValue())
