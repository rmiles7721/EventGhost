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
    name="Chrome",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{061B46D6-F99A-463E-B711-D4DE541896CA}",
    description=(
        "Controls the tabs of Google Chrome and triggers events when pages "
        "are opened."
    ),
    help="""
        Chrome needs the extension that comes with this plugin:
        <ol>
        <li>Open chrome://extensions in Chrome and turn on Developer mode.
        <li>Choose Load unpacked and select the folder <i>extension</i>
        inside this plugin's folder.
        <li>Open the extension's options and enter the port and the key from
        the settings here.
        </ol>
        Events look like <b>Chrome.PageLoaded.www.example.com</b>,
        <b>Chrome.TabActivated.www.example.com</b> and
        <b>Chrome.TabClosed</b>. Incognito windows are left alone.

        In the actions, a tab is given by a part of its address or title.
        Leave it empty for the tab in front.
    """,
    url="https://developer.chrome.com/docs/extensions/",
)

import secrets

from .bridge import Bridge, ChromeError


class Text:
    port = "Port:"
    key = "Key for the extension:"
    keyHint = "Enter the same port and key in the extension's options."
    tab = "Tab (part of the address or title, empty = in front):"
    portBusy = "Cannot use port %d: %s"
    noKey = "Open the Chrome plugin's settings once to create a key"
    notStarted = "The Chrome plugin is not started"


class Chrome(eg.PluginBase):
    text = Text

    def __init__(self):
        self.bridge = None
        self.AddEvents(
            ("Connected", "Chrome was started."),
            ("Disconnected", "Chrome was closed."),
        )
        self.AddAction(OpenPage)
        self.AddAction(ActivateTab)
        self.AddAction(CloseTab)
        self.AddAction(ReloadTab)
        self.AddAction(GoBack)
        self.AddAction(GoForward)
        self.AddAction(MuteTab)
        self.AddAction(PlayPause)
        self.AddAction(GetTabs)

    def __start__(self, port=18765, key=""):
        if not key:
            raise self.Exception(self.text.noKey)
        try:
            self.bridge = Bridge(
                port, key,
                lambda: self.TriggerEvent("Connected"),
                lambda: self.TriggerEvent("Disconnected"),
                self.TriggerEvent,
            )
        except OSError as exc:
            raise self.Exception(self.text.portBusy % (port, exc)) from exc
        self.bridge.Start()

    def __stop__(self):
        bridge, self.bridge = self.bridge, None
        if bridge is not None:
            bridge.Stop()

    def Call(self, command, **data):
        if self.bridge is None:
            raise self.Exception(self.text.notStarted)
        try:
            return self.bridge.Call(command, **data)
        except ChromeError as exc:
            raise self.Exception(str(exc)) from exc

    def Configure(self, port=18765, key=""):
        panel = eg.ConfigPanel()
        portCtrl = panel.SpinIntCtrl(port, min=1024, max=65535)
        keyCtrl = panel.TextCtrl(
            key or secrets.token_urlsafe(24), size=(300, -1)
        )
        panel.AddLine(self.text.port, portCtrl)
        panel.AddLine(self.text.key, keyCtrl)
        panel.AddLine("", self.text.keyHint)
        while panel.Affirmed():
            panel.SetResult(portCtrl.GetValue(), keyCtrl.GetValue().strip())


class TabAction(eg.ActionBase):
    """Base of the actions that only need a tab."""
    command = None

    def __call__(self, tab=""):
        return self.plugin.Call(self.command, tab=eg.ParseString(tab).strip())

    def Configure(self, tab=""):
        panel = eg.ConfigPanel()
        tabCtrl = panel.TextCtrl(tab, size=(280, -1))
        panel.AddLine(self.plugin.text.tab, tabCtrl)
        while panel.Affirmed():
            panel.SetResult(tabCtrl.GetValue())


class OpenPage(eg.ActionBase):
    name = "Open Page"
    description = "Opens a web address in Chrome."

    class text:
        url = "Address:"
        reuse = "Go to the tab instead if the address is open already"

    def __call__(self, url="", reuse=False):
        url = eg.ParseString(url).strip()
        if "://" not in url:
            url = "https://" + url
        if not url.lower().startswith(("http://", "https://")):
            raise self.Exception("Not a web address: " + url)
        self.plugin.Call("open", url=url, reuse=reuse)

    def GetLabel(self, url="", reuse=False):
        return "%s: %s" % (self.name, url)

    def Configure(self, url="", reuse=False):
        panel = eg.ConfigPanel()
        urlCtrl = panel.TextCtrl(url, size=(320, -1))
        reuseCtrl = panel.CheckBox(reuse, self.text.reuse)
        panel.AddLine(self.text.url, urlCtrl)
        panel.AddLine("", reuseCtrl)
        while panel.Affirmed():
            panel.SetResult(urlCtrl.GetValue(), reuseCtrl.GetValue())


class ActivateTab(TabAction):
    name = "Go to Tab"
    description = "Brings a tab to the front."
    command = "activate"


class CloseTab(TabAction):
    name = "Close Tab"
    description = "Closes a tab."
    command = "close"


class ReloadTab(TabAction):
    name = "Reload Tab"
    description = "Loads a page again."
    command = "reload"


class GoBack(TabAction):
    name = "Back"
    description = "Goes back to the previous page of a tab."
    command = "back"


class GoForward(TabAction):
    name = "Forward"
    description = "Goes forward to the next page of a tab."
    command = "forward"


class MuteTab(TabAction):
    name = "Mute or Unmute Tab"
    description = "Switches the sound of a tab off, or on again."
    command = "mute"


class PlayPause(TabAction):
    name = "Play or Pause Media"
    description = (
        "Pauses the video or music of a page, or starts it again. The "
        "extension's options have a button that allows this."
    )
    command = "playpause"


class GetTabs(eg.ActionBase):
    name = "Get Tabs"
    description = (
        "Puts a list of all tabs in eg.result, each a dictionary with the "
        "keys id, url, title, active, muted and audible."
    )

    def __call__(self):
        return self.plugin.Call("list")
