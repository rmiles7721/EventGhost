# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
Talks to Marquee, which runs the Lian Li 8.8 inch screen.

Values are sent to its local web server. Theme, orientation and LED ring are
settings in its config.yaml, which Marquee reads again when it changes. Only
the one setting is edited, and the file is copied before every change.

This module does not import eg or wx, so it can be tested on its own.
"""

import json
import os
import re
import time
import urllib.error
import urllib.request
from os.path import exists, isdir, join

KEY = re.compile(r"[A-Za-z0-9_]+(\.[A-Za-z0-9_]+)*")
COLOUR = re.compile(r"#[0-9A-Fa-f]{6}")
ORIENTATIONS = (
    "landscape", "landscape-flipped", "portrait", "portrait-flipped",
)
# a value on one line, bare or in quotes, and what follows it
VALUE = re.compile(
    r"""^(?P<space>[ \t]*)
        (?P<value>'(?:[^']|'')*'|"(?:[^"\\]|\\.)*"|[^\s'"\[\]{}&*!|>%@`\#][^#]*?|)
        (?P<rest>[ \t]*(?:[ \t]\#.*)?)$""",
    re.X,
)


class MarqueeError(Exception):
    pass


def SendValue(port, name, value, seconds=0, timeout=5):
    """Set custom.name to a number or a text, for a time if seconds > 0."""
    if name.startswith("custom."):
        name = name[len("custom."):]
    if not KEY.fullmatch(name) or len(name) > 57:
        raise MarqueeError(
            "Use only letters, digits and underscores in the name: " + name
        )
    data = {"custom." + name: value if isinstance(value, (int, float))
            else str(value)[:256]}
    if seconds > 0:
        data["ttl"] = seconds
    request = urllib.request.Request(
        "http://127.0.0.1:%d/values" % port,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        opener.open(request, timeout=timeout).close()
    except urllib.error.HTTPError as exc:
        with exc:
            message = exc.read(1000).decode("utf-8", "replace").strip()
        raise MarqueeError("Marquee refused: " + message) from exc
    except OSError as exc:
        reason = getattr(exc, "reason", None) or exc
        raise MarqueeError("Marquee does not answer: %s" % reason) from exc


def _Find(text, key):
    """Return (start, end, match) of a top-level value, or None."""
    found = list(re.finditer(
        r"^%s:(?=[ \t\r\n]|\Z)([^\r\n]*)" % re.escape(key), text, re.M
    ))
    if not found:
        return None
    match = VALUE.match(found[0].group(1))
    following = text[found[0].end():].lstrip("\r\n")
    if len(found) > 1 or not match or (
        # the value goes on in the next line
        following[:1] in (" ", "\t")
        and not following.lstrip().startswith("#")
    ):
        raise MarqueeError(
            "The setting %s in Marquee's config.yaml is written in a way "
            "this plugin does not change. Change it by hand." % key
        )
    return found[0].start(1), found[0].end(1), match


def GetSetting(text, key):
    found = _Find(text, key)
    if found is None:
        return None
    value = found[2]["value"]
    if value[:1] == "'":
        return value[1:-1].replace("''", "'")
    if value[:1] == '"':
        return re.sub(r"\\(.)", r"\1", value[1:-1])
    return value or None


def ChangeSetting(text, key, value):
    """Return the text of config.yaml with one setting changed."""
    if any(ord(char) < 32 for char in value):
        raise MarqueeError("Not a valid value: %r" % value)
    quoted = value
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", value) or (
        value.lower() in ("on", "off", "yes", "no", "true", "false", "null")
        and key == "theme"
    ):
        quoted = "'%s'" % value.replace("'", "''")
    found = _Find(text, key)
    if found is not None:
        start, end, match = found
        return "%s %s%s%s" % (
            text[:start], quoted, match["rest"], text[end:]
        )
    if re.search(r"^(\{|---|\.\.\.)", text, re.M):
        raise MarqueeError(
            "Marquee's config.yaml has a form this plugin does not change."
        )
    newLine = "\n" if "\n" in text and "\r\n" not in text else "\r\n"
    if text and not text.endswith("\n"):
        text += newLine
    return "%s%s: %s%s" % (text, key, quoted, newLine)


class Config:
    def __init__(self, folder):
        self.path = join(folder, "config.yaml")
        self.themesFolder = join(folder, "themes")
        self.backupFolder = join(folder, "EventGhost backups")

    def _Read(self):
        try:
            with open(self.path, encoding="utf-8", newline="") as f:
                return f.read()
        except (OSError, UnicodeDecodeError) as exc:
            raise MarqueeError(
                "Cannot read Marquee's settings: %s" % exc
            ) from exc

    def Get(self, key):
        return GetSetting(self._Read(), key)

    def Set(self, key, value):
        old = self._Read()
        new = ChangeSetting(old, key, value)
        if new == old:
            return
        temporary = self.path + ".eventghost"
        try:
            self._BackUp(old)
            with open(temporary, "w", encoding="utf-8", newline="") as f:
                f.write(new)
            os.replace(temporary, self.path)
        except OSError as exc:
            raise MarqueeError(
                "Cannot change Marquee's settings: %s" % exc
            ) from exc

    def _BackUp(self, text):
        os.makedirs(self.backupFolder, exist_ok=True)
        base = join(
            self.backupFolder, time.strftime("config %Y-%m-%d %H.%M.%S")
        )
        path, number = base + ".yaml", 1
        while exists(path):
            number += 1
            path = "%s (%d).yaml" % (base, number)
        with open(path, "x", encoding="utf-8", newline="") as f:
            f.write(text)

    def GetThemes(self):
        try:
            names = os.listdir(self.themesFolder)
        except OSError:
            return []
        return sorted(
            (name for name in names if isdir(join(self.themesFolder, name))),
            key=str.lower,
        )
