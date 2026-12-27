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
    name="Marquee",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{08943AAB-ADFD-4DE5-804D-0D757554C2C3}",
    description=(
        "Shows information on the Lian Li 8.8 inch screen and switches its "
        "theme, through the program Marquee."
    ),
    help="""
        Marquee keeps running the screen.

        <b>Show Value</b> sends a number or a text to Marquee. It appears in
        themes that use it: a value named door is <b>custom.door</b> in the
        theme.

        <b>Set Theme</b>, <b>Set Orientation</b> and <b>Set LED Ring</b>
        change that one setting in Marquee's config.yaml. The file is copied
        to the folder "EventGhost backups" beside it before every change.
    """,
    url="https://github.com/madjagstudio/marquee",
)

import os

from .settings import COLOUR, ORIENTATIONS, Config, MarqueeError, SendValue


class Text:
    port = "Port of Marquee's local server:"
    folder = "Marquee's settings folder:"
    folderHint = "Leave empty for the usual folder, %LOCALAPPDATA%\\Marquee"
    notStarted = "The Marquee plugin is not started"


class Marquee(eg.PluginBase):
    text = Text

    def __init__(self):
        self.config = None
        self.port = None
        self.AddAction(ShowValue)
        self.AddAction(SetTheme)
        self.AddAction(SetOrientation)
        self.AddAction(SetRing)
        self.AddAction(GetTheme)

    def __start__(self, port=47913, folder=""):
        self.port = port
        self.config = Config(
            os.path.expandvars(folder.strip() or "%LOCALAPPDATA%\\Marquee")
        )

    def __stop__(self):
        self.config = None

    def GetConfig(self):
        if self.config is None:
            raise self.Exception(self.text.notStarted)
        return self.config

    def Set(self, key, value):
        try:
            self.GetConfig().Set(key, value)
        except MarqueeError as exc:
            raise self.Exception(str(exc)) from exc

    def Configure(self, port=47913, folder=""):
        panel = eg.ConfigPanel()
        portCtrl = panel.SpinIntCtrl(port, min=1024, max=65535)
        folderCtrl = panel.TextCtrl(folder, size=(300, -1))
        panel.AddLine(self.text.port, portCtrl)
        panel.AddLine(self.text.folder, folderCtrl)
        panel.AddLine("", self.text.folderHint)
        while panel.Affirmed():
            panel.SetResult(portCtrl.GetValue(), folderCtrl.GetValue())


class ShowValue(eg.ActionBase):
    name = "Show Value"
    description = (
        "Sends a number or a text to Marquee, for themes that show it."
    )

    class text:
        valueName = "Name:"
        value = "Value:"
        seconds = "Valid for (seconds, 0 = until Marquee restarts):"

    def __call__(self, name="", value="", seconds=0):
        self.plugin.GetConfig()
        value = eg.ParseString(str(value))
        try:
            number = float(value)
            # nan and inf are texts for Marquee
            if number - number == 0:
                value = int(number) if number.is_integer() else number
        except ValueError:
            pass
        try:
            SendValue(self.plugin.port, eg.ParseString(name), value, seconds)
        except MarqueeError as exc:
            raise self.Exception(str(exc)) from exc

    def GetLabel(self, name="", value="", seconds=0):
        return "%s: %s = %s" % (self.name, name, value)

    def Configure(self, name="", value="", seconds=0):
        text = self.text
        panel = eg.ConfigPanel()
        nameCtrl = panel.TextCtrl(name, size=(240, -1))
        valueCtrl = panel.TextCtrl(value, size=(240, -1))
        secondsCtrl = panel.SpinIntCtrl(seconds, min=0, max=999999)
        panel.AddLine(text.valueName, nameCtrl)
        panel.AddLine(text.value, valueCtrl)
        panel.AddLine(text.seconds, secondsCtrl)
        while panel.Affirmed():
            panel.SetResult(
                nameCtrl.GetValue(),
                valueCtrl.GetValue(),
                secondsCtrl.GetValue(),
            )


class SetTheme(eg.ActionBase):
    name = "Set Theme"
    description = (
        "Shows another theme. Marquee keeps the current one if it cannot "
        "find or load the new one."
    )

    class text:
        theme = "Theme:"

    def __call__(self, theme=""):
        theme = eg.ParseString(theme).strip()
        if not theme:
            raise self.Exception("Enter a theme")
        self.plugin.Set("theme", theme)

    def Configure(self, theme=""):
        config = self.plugin.config
        panel = eg.ConfigPanel()
        themeCtrl = panel.ComboBox(
            theme, config.GetThemes() if config else [], size=(280, -1)
        )
        panel.AddLine(self.text.theme, themeCtrl)
        while panel.Affirmed():
            panel.SetResult(themeCtrl.GetValue())


class SetOrientation(eg.ActionBase):
    name = "Set Orientation"
    description = "Rotates the picture on the screen."

    class text:
        orientation = "Orientation:"

    def __call__(self, orientation="landscape"):
        if orientation not in ORIENTATIONS:
            raise self.Exception("Unknown orientation: " + orientation)
        self.plugin.Set("orientation", orientation)

    def Configure(self, orientation="landscape"):
        panel = eg.ConfigPanel()
        choice = panel.Choice(ORIENTATIONS.index(orientation), ORIENTATIONS)
        panel.AddLine(self.text.orientation, choice)
        while panel.Affirmed():
            panel.SetResult(ORIENTATIONS[choice.GetValue()])


class SetRing(eg.ActionBase):
    name = "Set LED Ring"
    description = "Sets the light ring around the screen."

    class text:
        ring = "theme, off, or a colour such as #3A7BFF:"

    def __call__(self, ring="theme"):
        ring = eg.ParseString(ring).strip()
        if ring not in ("theme", "off") and not COLOUR.fullmatch(ring):
            raise self.Exception("Not a colour: " + ring)
        self.plugin.Set("ring", ring)

    def Configure(self, ring="theme"):
        panel = eg.ConfigPanel()
        ringCtrl = panel.ComboBox(ring, ["theme", "off"], size=(120, -1))
        panel.AddLine(self.text.ring, ringCtrl)
        while panel.Affirmed():
            panel.SetResult(ringCtrl.GetValue())


class GetTheme(eg.ActionBase):
    name = "Get Theme"
    description = "Puts the name of the theme in the settings in eg.result."

    def __call__(self):
        try:
            return self.plugin.GetConfig().Get("theme")
        except MarqueeError as exc:
            raise self.Exception(str(exc)) from exc
