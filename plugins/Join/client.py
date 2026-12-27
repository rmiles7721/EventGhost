# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
Client for the web API of Join (https://joaoapps.com/join/api).

This module does not import eg or wx, so it can be tested on its own.
"""

import json
import urllib.error
import urllib.request
from urllib.parse import urlencode

GROUPS = ("group.all", "group.android", "group.phone", "group.tablet")


class JoinError(Exception):
    pass


class Client:
    baseUrl = "https://joinjoaomgcd.appspot.com/_ah/api/"

    def __init__(self, apiKey, timeout=15):
        self._apiKey = apiKey
        self._timeout = timeout
        self.devices = {}

    def LoadDevices(self):
        """Return {name: id} of all devices and remember it."""
        answer = self._Request("registration/v1/listDevices", {})
        self.devices = {
            record["deviceName"]: record["deviceId"]
            for record in answer.get("records", [])
        }
        return self.devices

    def FindTarget(self, name):
        """The id for a device name, a device id or a group."""
        name = name.strip()
        if name in GROUPS:
            return name
        for retry in (False, True):
            if retry:
                self.LoadDevices()
            for known, deviceId in self.devices.items():
                if name.lower() == known.lower() or name == deviceId:
                    return deviceId
        raise JoinError("Join has no device named %s" % name)

    def Push(self, device, **values):
        """Send a push. Values that are empty are left out."""
        values = {
            key: value for key, value in values.items()
            if value not in ("", None)
        }
        values["deviceId"] = self.FindTarget(device)
        self._Request("messaging/v1/sendPush", values)

    def _Request(self, path, values):
        if not self._apiKey:
            raise JoinError("Enter the API key in the Join plugin's settings")
        url = "%s%s?%s" % (
            self.baseUrl, path, urlencode(dict(values, apikey=self._apiKey))
        )
        # The address contains the API key, so it must not get into messages
        try:
            with urllib.request.urlopen(url, timeout=self._timeout) as answer:
                result = json.loads(answer.read())
        except urllib.error.HTTPError as exc:
            exc.close()
            raise JoinError("Join answered with error %d" % exc.code) from None
        except OSError as exc:
            reason = getattr(exc, "reason", None) or exc
            raise JoinError("No connection to Join: %s" % reason) from None
        except ValueError:
            raise JoinError("Join sent an unreadable answer") from None
        if not result.get("success"):
            if result.get("userAuthError"):
                raise JoinError("Join rejected the API key")
            raise JoinError(
                "Join refused: %s" % result.get("errorMessage", "no reason")
            )
        return result
