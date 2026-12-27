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
    name="DeskScapes",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{956E7822-0FD1-484E-8194-984D8FA8FB4E}",
    description="Changes the wallpaper with Stardock DeskScapes.",
    help="""
        <b>Apply Wallpaper</b> and <b>Random Wallpaper</b> show dreams,
        pictures and videos.

        <b>Make Picture</b> uses the AI of DeskScapes 2026 on this computer.
        It takes a while and then triggers <b>DeskScapes.PictureReady</b> with
        the path of the picture, or <b>DeskScapes.PictureFailed</b> with the
        reason.

        DeskScapes offers other programs no way to pause a wallpaper or to
        read which one is shown.
    """,
    url="https://www.stardock.com/products/deskscapes/",
)

import os
import threading

import wx

from .program import FILE_TYPES, DeskScapesError, DeskScapesPrograms


class Text:
    folder = "Folder of DeskScapes:"
    folderHint = "Leave empty for the usual folder"
    notStarted = "The DeskScapes plugin is not started"
    busy = "DeskScapes is still making the last picture"


class DeskScapes(eg.PluginBase):
    text = Text

    def __init__(self):
        self.programs = None
        self.pictureThread = None
        self.AddEvents(
            ("PictureReady", "A picture is ready; its path is the payload"),
            ("PictureFailed", "No picture was made; the payload says why"),
        )
        self.AddAction(ApplyWallpaper)
        self.AddAction(RandomWallpaper)
        self.AddAction(MakePicture)
        self.AddAction(OpenSettings)

    def __start__(self, folder=""):
        try:
            self.programs = DeskScapesPrograms(folder)
        except DeskScapesError as exc:
            raise self.Exception(str(exc)) from exc

    def __stop__(self):
        self.programs = None

    def Call(self, name, *args):
        if self.programs is None:
            raise self.Exception(self.text.notStarted)
        try:
            return getattr(self.programs, name)(*args)
        except DeskScapesError as exc:
            raise self.Exception(str(exc)) from exc

    def StartPicture(self, apply, *args):
        if self.programs is None:
            raise self.Exception(self.text.notStarted)
        # two at once would not fit on the graphics card
        if self.pictureThread and self.pictureThread.is_alive():
            raise self.Exception(self.text.busy)
        self.pictureThread = threading.Thread(
            target=self.Picture, args=(self.programs, apply, args),
            name="DeskScapes picture", daemon=True,
        )
        self.pictureThread.start()

    def Picture(self, programs, apply, args):
        try:
            path = programs.MakePicture(*args)
            if apply and self.programs is programs:
                programs.Apply(path)
        except DeskScapesError as exc:
            suffix, payload = "PictureFailed", str(exc)
        else:
            suffix, payload = "PictureReady", path
        if self.programs is programs:
            self.TriggerEvent(suffix, payload)

    def Configure(self, folder=""):
        panel = eg.ConfigPanel()
        folderCtrl = panel.DirBrowseButton(folder)
        panel.AddLine(self.text.folder, folderCtrl)
        panel.AddLine("", self.text.folderHint)
        while panel.Affirmed():
            panel.SetResult(folderCtrl.GetValue())


class ApplyWallpaper(eg.ActionBase):
    name = "Apply Wallpaper"
    description = "Shows a dream, a picture or a video on the desktop."

    class text:
        path = "File:"

    def __call__(self, path=""):
        return self.plugin.Call("Apply", eg.ParseString(path))

    def Configure(self, path=""):
        panel = eg.ConfigPanel()
        types = ";".join("*" + ending for ending in FILE_TYPES)
        pathCtrl = panel.FileBrowseButton(
            path, fileMask="DeskScapes|%s|*.*|*.*" % types
        )
        panel.AddLine(self.text.path, pathCtrl)
        while panel.Affirmed():
            panel.SetResult(pathCtrl.GetValue())


class RandomWallpaper(eg.ActionBase):
    name = "Random Wallpaper"
    description = (
        "Shows a random dream, picture or video from a folder. The path is "
        "put in eg.result."
    )

    class text:
        folder = "Folder:"

    def __call__(self, folder=""):
        return self.plugin.Call("ApplyRandom", eg.ParseString(folder))

    def Configure(self, folder=""):
        panel = eg.ConfigPanel()
        folderCtrl = panel.DirBrowseButton(folder)
        panel.AddLine(self.text.folder, folderCtrl)
        while panel.Affirmed():
            panel.SetResult(folderCtrl.GetValue())


class MakePicture(eg.ActionBase):
    name = "Make Picture"
    description = (
        "Makes a picture with the AI of DeskScapes 2026, or restyles one."
    )

    class text:
        prompt = "What to show:"
        style = "Style (empty = none):"
        source = "Picture to restyle (empty = new picture):"
        target = "Save as:"
        apply = "Use it as the wallpaper"
        download = "Download the AI model if it is missing (many gigabytes)"

    def __call__(
        self, prompt="", style="", source="", target="", apply=True,
        download=False,
    ):
        prompt = eg.ParseString(prompt).strip()
        target = eg.ParseString(target).strip()
        if not prompt:
            raise self.Exception("Enter what the picture should show")
        if not target.lower().endswith(".png"):
            raise self.Exception("Enter a name that ends in .png")
        self.plugin.StartPicture(
            apply, prompt, eg.ParseString(style).strip(),
            eg.ParseString(source).strip(), os.path.expandvars(target),
            download,
        )

    def GetLabel(self, prompt="", *dummyArgs):
        return "%s: %s" % (self.name, prompt)

    def Configure(
        self, prompt="", style="", source="",
        target="%USERPROFILE%\\Pictures\\EventGhost.png", apply=True,
        download=False,
    ):
        text = self.text
        panel = eg.ConfigPanel()
        promptCtrl = panel.TextCtrl(prompt, size=(360, -1))
        styleCtrl = panel.TextCtrl(style, size=(200, -1))
        sourceCtrl = panel.TextCtrl(source, size=(360, -1))
        targetCtrl = panel.TextCtrl(target, size=(360, -1))
        applyCtrl = panel.CheckBox(apply, text.apply)
        downloadCtrl = panel.CheckBox(download, text.download)
        for label, ctrl in (
            (text.prompt, promptCtrl), (text.style, styleCtrl),
            (text.source, sourceCtrl), (text.target, targetCtrl),
        ):
            panel.AddLine(label, ctrl)
        panel.sizer.Add(applyCtrl, 0, wx.TOP, 10)
        panel.sizer.Add(downloadCtrl, 0, wx.TOP, 5)
        while panel.Affirmed():
            panel.SetResult(
                promptCtrl.GetValue(), styleCtrl.GetValue(),
                sourceCtrl.GetValue(), targetCtrl.GetValue(),
                applyCtrl.GetValue(), downloadCtrl.GetValue(),
            )


class OpenSettings(eg.ActionBase):
    name = "Open DeskScapes"
    description = "Opens the window of DeskScapes."

    def __call__(self):
        self.plugin.Call("OpenSettings")
