# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
# Copyright © 2005-2020 EventGhost Project <http://www.eventghost.net/>
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.
"""
Connection to HomeSeer's JSON API.

This module does not import eg or wx, so it can be tested on its own.
API reference: https://docs.homeseer.com/hspi/json-api
"""

import base64
import html
import json
import re
import threading
import urllib.request
import uuid
from urllib.parse import urlencode

# HomeSeer is on the local network, so a configured proxy must not be used.
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

# ControlUse numbers of the API
USE_ON = 1
USE_OFF = 2


class HomeSeerError(Exception):
    """A request failed or could not be carried out."""


def PlainText(text):
    """Status texts can contain HTML."""
    return html.unescape(re.sub(r"<[^>]*>", "", str(text))).strip()


def BaseUrl(address):
    """Turn what a user would type into http://host:port."""
    address = address.strip().rstrip("/")
    if "://" not in address:
        address = "http://" + address
    if not re.match(r"https?://[^/\s]+$", address, re.IGNORECASE):
        raise ValueError("Not a valid HomeSeer address: " + address)
    return address


class Device:
    """One device or feature, as reported by getstatus."""

    def __init__(self, data):
        self.ref = int(data["ref"])
        self.name = data.get("name") or ""
        self.location = data.get("location") or ""
        self.location2 = data.get("location2") or ""
        self.value = data.get("value")
        self.status = PlainText(data.get("status") or "")
        self.lastChange = data.get("last_change")
        self.associated = [
            int(ref) for ref in data.get("associated_devices") or []
        ]

    @property
    def fullName(self):
        return ".".join(part for part in (self.location, self.name) if part)

    @property
    def label(self):
        """What the selection lists show. FindDevice() understands it."""
        return "%d (%s)" % (self.ref, self.fullName)


class Client:
    """
    Watches HomeSeer by asking once per interval which devices changed.

    The callbacks run on the client's own thread:

    * onConnect(), onDisconnect(reason)
    * onChange(old, new) with two Device objects; value, status or time of
      the last change differ
    * onError(message)
    """

    TIMEOUT = 10
    RETRY_DELAYS = (2, 5, 10, 30, 60)
    # refs per getstatus request, to keep the address short
    BATCH = 50

    def __init__(
        self,
        address,
        username="",
        password="",
        interval=1.0,
        onConnect=None,
        onDisconnect=None,
        onChange=None,
        onError=None,
    ):
        self.url = BaseUrl(address)
        self.username = username
        self.password = password
        self.interval = interval
        self.onConnect = onConnect
        self.onDisconnect = onDisconnect
        self.onChange = onChange
        self.onError = onError
        self.devices = {}
        self.connected = False
        # HomeSeer keeps a separate list of changes for each id
        self.changeId = str(uuid.uuid4())
        self._stopEvent = threading.Event()
        self._thread = None

    def Start(self):
        self._thread = threading.Thread(
            target=self._Run, name="HomeSeer", daemon=True
        )
        self._thread.start()

    def Stop(self):
        """Stop watching. No callbacks are made after this."""
        self._stopEvent.set()
        if self._thread and self._thread is not threading.current_thread():
            self._thread.join(1)

    def Request(self, name, /, **parameters):
        """Send one request and return the decoded answer."""
        query = urlencode(dict(parameters, request=name))
        request = urllib.request.Request(self.url + "/JSON?" + query)
        if self.username:
            login = "%s:%s" % (self.username, self.password)
            request.add_header(
                "Authorization",
                "Basic " + base64.b64encode(login.encode("utf-8")).decode(),
            )
        try:
            with _opener.open(request, timeout=self.TIMEOUT) as answer:
                text = answer.read().decode("utf-8-sig", "replace").strip()
        except (OSError, ValueError) as exc:
            # OSError includes urllib's URLError and HTTPError
            raise HomeSeerError(str(getattr(exc, "reason", exc))) from exc
        # Some answers are the bare word "ok" or "error"
        if text.strip('"').lower() == "error":
            raise HomeSeerError("HomeSeer refused the request " + name)
        try:
            return json.loads(text)
        except ValueError:
            return text

    # Commands

    def FindDevice(self, text):
        """
        Find a device by reference number, list label or name.

        The name can be "Location.Name", or only the name if it is unique.
        """
        text = text.strip()
        match = re.match(r"(\d+)( \(.*\))?$", text)
        if match:
            ref = int(match.group(1))
            if ref in self.devices or not self.connected:
                return ref
            raise HomeSeerError("There is no device with the number %d" % ref)
        if not self.devices:
            raise HomeSeerError("Not connected to HomeSeer")
        wanted = text.lower()
        devices = list(self.devices.values())
        for attribute in ("fullName", "name"):
            found = [
                device.ref for device in devices
                if getattr(device, attribute).lower() == wanted
            ]
            if len(found) == 1:
                return found[0]
            if found:
                raise HomeSeerError(
                    "%s fits several devices, use one of the numbers %s" % (
                        text, ", ".join(str(ref) for ref in sorted(found))
                    )
                )
        raise HomeSeerError("There is no device named " + text)

    def GetDevice(self, text):
        """The device with its current value, asked from HomeSeer."""
        devices = self._GetStatus([self.FindDevice(text)])
        if not devices:
            raise HomeSeerError("There is no device " + text)
        return devices[0]

    def SetValue(self, text, value):
        self.Request(
            "controldevicebyvalue", ref=self.FindDevice(text), value=value
        )

    def SetLabel(self, text, label):
        self.Request(
            "controldevicebylabel", ref=self.FindDevice(text), label=label
        )

    def Switch(self, text, on):
        """
        Turn a device on (True), off (False) or to the other state (None).

        In HS4 the controls belong to the features of a device. So if the
        device has no On and Off itself, its features are searched.
        """
        ref = self.FindDevice(text)
        device = self.devices.get(ref)
        candidates = [ref] + (device.associated if device else [])
        for candidate in candidates:
            onValue, offValue = self._SwitchValues(candidate)
            if onValue is None and offValue is None:
                continue
            turnOn = on
            if turnOn is None:
                current = self._GetStatus([candidate])
                turnOn = bool(current) and (
                    float(current[0].value) == float(
                        0 if offValue is None else offValue
                    )
                )
            value = onValue if turnOn else offValue
            if value is not None:
                self.Request(
                    "controldevicebyvalue", ref=candidate, value=value
                )
                return
        raise HomeSeerError("%s has no On and Off controls" % text)

    def GetLabels(self, ref):
        """The names of the controls a device has, for the lists."""
        return [pair["Label"] for pair in self._ControlPairs(ref)]

    def GetEvents(self):
        """All HomeSeer events as (group, name) tuples."""
        answer = self.Request("getevents")
        return [
            (event["Group"], event["Name"])
            for event in self._List(answer, "Events")
        ]

    def RunEvent(self, group, name):
        self.Request("runevent", group=group, name=name)

    def Speak(self, phrase, host=""):
        parameters = {"phrase": phrase}
        if host:
            parameters["host"] = host
        self.Request("speak", **parameters)

    def _ControlPairs(self, ref):
        answer = self.Request("getcontrol2", ref=ref)
        if isinstance(answer, dict) and "Devices" in answer:
            answer = answer["Devices"]
        if isinstance(answer, dict):
            answer = [answer]
        pairs = []
        for item in answer if isinstance(answer, list) else []:
            if int(item.get("ref", ref)) == ref:
                pairs.extend(item.get("ControlPairs") or [])
        return pairs

    def _SwitchValues(self, ref):
        """The values for on and off; None for what the device lacks."""
        pairs = self._ControlPairs(ref)
        result = []
        for use, label in ((USE_ON, "on"), (USE_OFF, "off")):
            value = None
            for pair in pairs:
                if pair.get("ControlUse") == use:
                    value = pair["ControlValue"]
                    break
            else:
                # not every plugin of HomeSeer fills in ControlUse
                for pair in pairs:
                    if str(pair.get("Label", "")).strip().lower() == label:
                        value = pair["ControlValue"]
                        break
            result.append(value)
        return result

    @staticmethod
    def _List(answer, key):
        if not isinstance(answer, dict) or not isinstance(
            answer.get(key), list
        ):
            raise HomeSeerError("Unexpected answer from HomeSeer")
        return answer[key]

    def _GetStatus(self, refs=None):
        parameters = {}
        if refs is not None:
            parameters["ref"] = ",".join(str(ref) for ref in refs)
        answer = self.Request("getstatus", **parameters)
        return [Device(data) for data in self._List(answer, "Devices")]

    # Watching

    def _Notify(self, callback, *args):
        if callback is None or self._stopEvent.is_set():
            return
        try:
            callback(*args)
        except Exception as exc:
            if callback is not self.onError:
                self._Notify(
                    self.onError, "%s: %s" % (type(exc).__name__, exc)
                )

    def _GetChangedRefs(self):
        answer = self.Request(
            "getdeviceschanged", devicechangeid=self.changeId
        )
        return [int(ref) for ref in self._List(answer, "refs")]

    def _Run(self):
        attempt = 0
        reported = False
        while not self._stopEvent.is_set():
            try:
                # Starts HomeSeer's list of changes for this id. It comes
                # before getstatus, so nothing is missed in between.
                self._GetChangedRefs()
                devices = {
                    device.ref: device for device in self._GetStatus()
                }
                old, self.devices = self.devices, devices
                self.connected = True
                attempt = 0
                reported = False
                self._Notify(self.onConnect)
                # what changed while the connection was lost
                for ref, device in devices.items():
                    self._Compare(old.get(ref), device)
                while not self._stopEvent.wait(self.interval):
                    self._Poll()
                return
            except (HomeSeerError, ValueError, KeyError, TypeError) as exc:
                reason = str(exc) or type(exc).__name__
            if self.connected:
                self.connected = False
                self._Notify(self.onDisconnect, reason)
            elif not reported:
                # once, not on every retry
                self._Notify(self.onError, "Cannot connect: " + reason)
                reported = True
            delay = self.RETRY_DELAYS[min(attempt, len(self.RETRY_DELAYS) - 1)]
            attempt += 1
            self._stopEvent.wait(delay)

    def _Poll(self):
        refs = self._GetChangedRefs()
        for start in range(0, len(refs), self.BATCH):
            for device in self._GetStatus(refs[start:start + self.BATCH]):
                old = self.devices.get(device.ref)
                self.devices[device.ref] = device
                self._Compare(old, device)

    def _Compare(self, old, new):
        if old is not None and (
            (old.value, old.status, old.lastChange)
            != (new.value, new.status, new.lastChange)
        ):
            self._Notify(self.onChange, old, new)
