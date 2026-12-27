# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""Starts the programs of DeskScapes. Does not depend on EventGhost."""

import json
import os
import random
import re
import subprocess

FILE_TYPES = (
    ".dream", ".png", ".bmp", ".jpg", ".jpeg", ".tiff", ".webp",
    ".mp4", ".wmv", ".mpg", ".avi", ".mov",
)
USUAL_FOLDERS = (
    "%ProgramFiles(x86)%\\Stardock\\DeskScapes",
    "%ProgramFiles%\\Stardock\\DeskScapes",
)
# making a picture can take minutes on a slow graphics card
PICTURE_TIMEOUT = 30 * 60


class DeskScapesError(Exception):
    pass


class DeskScapesPrograms:
    def __init__(self, folder=""):
        folders = [folder] if folder.strip() else USUAL_FOLDERS
        folders = [os.path.expandvars(name.strip()) for name in folders]
        for name in folders:
            # this one applies a file; Windows opens .dream files with it
            if os.path.isfile(os.path.join(name, "DreamTasks.exe")):
                self.folder = name
                break
        else:
            raise DeskScapesError(
                "DeskScapes was not found in " + " or ".join(folders)
            )
        self.last = None

    def Path(self, program):
        return os.path.join(self.folder, program)

    def Start(self, program, *args):
        try:
            return subprocess.Popen([self.Path(program), *args])
        except OSError as exc:
            raise DeskScapesError(
                "%s could not be started: %s" % (program, exc)
            ) from exc

    def Apply(self, path):
        """Show a wallpaper, picture or video on the desktop."""
        path = os.path.abspath(path)
        if not os.path.isfile(path):
            raise DeskScapesError("File not found: " + path)
        if not path.lower().endswith(FILE_TYPES):
            raise DeskScapesError("Not a wallpaper, picture or video: " + path)
        self.Start("DreamTasks.exe", path)
        self.last = path
        return path

    def ApplyRandom(self, folder):
        """Show a random file from a folder, but not the last one again."""
        folder = os.path.abspath(folder)
        try:
            names = os.listdir(folder)
        except OSError as exc:
            raise DeskScapesError("Folder not found: " + folder) from exc
        paths = [
            os.path.join(folder, name) for name in names
            if name.lower().endswith(FILE_TYPES)
        ]
        if not paths:
            raise DeskScapesError("No wallpapers in " + folder)
        others = [path for path in paths if path != self.last]
        return self.Apply(random.choice(others or paths))

    def OpenSettings(self):
        self.Start("DeskscapesConfig.exe")

    def MakePicture(self, prompt, style, source, target, download):
        """
        Make a picture with the AI of DeskScapes and return its path.

        This waits until the picture is ready. With a source, that picture is
        restyled. The options are the ones that DeskScapesMCP.exe uses.
        """
        target = os.path.abspath(target)
        command = [self.Path("DeskscapesConfig.exe")]
        if source:
            source = os.path.abspath(source)
            if not os.path.isfile(source):
                raise DeskScapesError("File not found: " + source)
            command += ["--restyle", "--input", source]
        else:
            command += ["--generate"]
        command += ["--prompt", prompt, "--out", target]
        if style:
            command += ["--style", style]
        if not download:
            command += ["--no-download"]
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            done = subprocess.run(
                command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=PICTURE_TIMEOUT,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        except subprocess.TimeoutExpired as exc:
            raise DeskScapesError("DeskScapes took too long") from exc
        except OSError as exc:
            raise DeskScapesError(str(exc)) from exc
        return ReadStatus(done.stdout, done.stderr, target)


def ReadStatus(stdout, stderr, target):
    """Find the picture in the status line that DeskScapes prints."""
    for line in reversed(stdout.decode("utf-8", "replace").splitlines()):
        try:
            status = json.loads(line)
        except ValueError:
            continue
        if not isinstance(status, dict) or "status" not in status:
            continue
        if status["status"] != "ok":
            raise DeskScapesError(status.get("message") or "Unknown error")
        path = status.get("output") or target
        if not os.path.isfile(path):
            raise DeskScapesError("DeskScapes made no picture")
        return path
    errors = re.findall(
        r"ERROR: (.+)", stderr.decode("utf-8", "replace")
    )
    raise DeskScapesError(
        errors[-1].strip() if errors else "DeskScapes gave no answer"
    )
