# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
Client for SignalRGB's local web API, for lighting and layouts only.

This module does not import eg or wx, so it can be tested on its own.
"""

import json
import threading
import urllib.error
import urllib.request
from urllib.parse import quote


class SignalRgbError(Exception):
    pass


class Api:
    """
    :param onConnect: called without arguments
    :param onDisconnect: called with the reason, once per failure
    :param onChange: called with "Effect", "On", "Off" or "Brightness" and
        the new value
    """

    def __init__(
        self, port=16038, interval=2.0, onConnect=None, onDisconnect=None,
        onChange=None, timeout=5,
    ):
        self._base = "http://127.0.0.1:%d/api/v1/" % port
        self._interval = interval
        self._timeout = timeout
        self._onConnect = onConnect or (lambda: None)
        self._onDisconnect = onDisconnect or (lambda reason: None)
        self._onChange = onChange or (lambda kind, value: None)
        self._stop = threading.Event()
        self._thread = threading.Thread(
            target=self._Run, name="SignalRGB", daemon=True
        )
        self._opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({})
        )
        self.state = None

    def Start(self):
        self._thread.start()

    def Stop(self):
        self._stop.set()
        self._thread.join(1)

    def Request(self, method, path, body=None):
        # This plugin must never reach SignalRGB's cooling features
        if path.split("/")[0] not in ("lighting", "scenes"):
            raise SignalRgbError("Not a lighting command: " + path)
        data = None if body is None else json.dumps(body).encode("utf-8")
        request = urllib.request.Request(
            self._base + path, data=data, method=method,
            headers={"Content-Type": "application/json"},
        )
        try:
            with self._opener.open(request, timeout=self._timeout) as answer:
                result = json.loads(answer.read() or b"{}")
        except urllib.error.HTTPError as exc:
            with exc:
                raise SignalRgbError(self._ReadError(exc)) from exc
        except OSError as exc:
            reason = getattr(exc, "reason", None) or exc
            raise SignalRgbError(
                "SignalRGB does not answer: %s" % reason
            ) from exc
        except ValueError as exc:
            raise SignalRgbError(
                "SignalRGB sent an unreadable answer"
            ) from exc
        return result.get("data") or {}

    @staticmethod
    def _ReadError(exc):
        if exc.code == 403:
            return (
                "SignalRGB refused. Its API needs SignalRGB Pro and a "
                "signed-in user."
            )
        try:
            error = json.loads(exc.read())["errors"][0]
            return "SignalRGB: %s" % (error.get("detail") or error["title"])
        except (ValueError, LookupError, TypeError):
            return "SignalRGB answered with error %d" % exc.code

    def GetState(self):
        attributes = self.Request("GET", "lighting")["attributes"]
        return {
            "effect": attributes.get("name"),
            "on": attributes.get("enabled"),
            "brightness": attributes.get("global_brightness"),
        }

    def GetEffects(self):
        """Return {name: id} of the installed effects."""
        return {
            item["attributes"]["name"]: item["id"]
            for item in self.Request("GET", "lighting/effects")["items"]
        }

    def _EffectPath(self, name):
        for known, effectId in self.GetEffects().items():
            if known.lower() == name.strip().lower():
                return "lighting/effects/" + quote(effectId, safe="")
        raise SignalRgbError("SignalRGB has no effect named " + name)

    def ApplyEffect(self, name):
        self.Request("POST", self._EffectPath(name) + "/apply")

    def GetPresets(self, name):
        items = self.Request("GET", self._EffectPath(name) + "/presets")
        return [item["id"] for item in items["items"]]

    def ApplyPreset(self, name, preset):
        path = self._EffectPath(name)
        self.Request("POST", path + "/apply")
        self.Request("PATCH", path + "/presets", {"preset": preset})

    def SetBrightness(self, percent):
        self.Request(
            "PATCH", "lighting/global_brightness",
            {"global_brightness": max(0, min(100, int(percent)))},
        )

    def SetEnabled(self, enabled):
        self.Request("PATCH", "lighting/enabled", {"enabled": enabled})

    def Step(self, direction):
        """direction is next, previous or shuffle."""
        self.Request("POST", "lighting/" + direction)

    def GetLayouts(self):
        return [
            item["id"] for item in self.Request("GET", "scenes/layouts")["items"]
        ]

    def SetLayout(self, name):
        self.Request("PATCH", "scenes/current_layout", {"layout": name})

    def _Run(self):
        failed = False
        while not self._stop.is_set():
            try:
                new = self.GetState()
            except (SignalRgbError, LookupError, TypeError) as exc:
                if not failed and not self._stop.is_set():
                    self._onDisconnect(str(exc))
                failed = True
                self.state = None
            else:
                if self._stop.is_set():
                    return
                old, self.state = self.state, new
                failed = False
                if old is None:
                    self._onConnect()
                else:
                    self._Compare(old, new)
            self._stop.wait(self._interval)

    def _Compare(self, old, new):
        if old["on"] != new["on"]:
            self._onChange("On" if new["on"] else "Off", None)
        if old["effect"] != new["effect"]:
            self._onChange("Effect", new["effect"])
        if old["brightness"] != new["brightness"]:
            self._onChange("Brightness", new["brightness"])
