# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
Reads the web server of LibreHardwareMonitor. It never changes anything.

This module does not import eg or wx, so it can be tested on its own.
"""

import base64
import json
import re
import threading
import urllib.error
import urllib.request

UNITS = {
    "Temperature": "°C", "Fan": "RPM", "Voltage": "V", "Load": "%",
    "Control": "%", "Power": "W", "Clock": "MHz", "Level": "%",
}
ALARM = re.compile(
    r"^\s*(?P<name>[^=]+?)\s*=\s*(?P<sensor>.+?)\s*(?P<sign>[<>])\s*"
    r"(?P<limit>-?\d+(?:\.\d+)?)\s*(?:,\s*(?P<reset>-?\d+(?:\.\d+)?)\s*)?$"
)


class HardwareError(Exception):
    pass


class Sensor:
    def __init__(self, sensorId, hardware, kind, name, value):
        self.id = sensorId
        self.hardware = hardware
        self.kind = kind
        self.name = name
        self.value = value

    @property
    def label(self):
        return "%s / %s / %s" % (self.hardware, self.kind, self.name)

    @property
    def unit(self):
        return UNITS.get(self.kind, "")


class Alarm:
    """Is active from the moment the limit is passed until the reset value."""

    def __init__(self, name, sensor, above, limit, reset):
        self.name = name
        self.sensor = sensor
        self.above = above
        self.limit = limit
        self.reset = reset
        self.active = False

    def Update(self, value):
        """Return True if the alarm started, False if it ended, else None."""
        sign = 1 if self.above else -1
        if not self.active and value * sign > self.limit * sign:
            self.active = True
            return True
        if self.active and value * sign <= self.reset * sign:
            self.active = False
            return False
        return None


def ParseAlarms(text):
    alarms = []
    for line in text.splitlines():
        if not line.strip():
            continue
        match = ALARM.match(line)
        if not match:
            raise ValueError("This line is not understood: " + line.strip())
        above = match["sign"] == ">"
        limit = float(match["limit"])
        reset = limit if match["reset"] is None else float(match["reset"])
        if (reset > limit) if above else (reset < limit):
            raise ValueError(
                "The second number is on the wrong side: " + line.strip()
            )
        alarms.append(
            Alarm(match["name"], match["sensor"], above, limit, reset)
        )
    return alarms


def ReadTree(node, hardware="", sensors=None):
    """Collect the sensors of LibreHardwareMonitor's data.json."""
    sensors = {} if sensors is None else sensors
    if "HardwareId" in node:
        hardware = node.get("Text", "")
    if "SensorId" in node:
        value = node.get("RawValue")
        # a sensor without a reading is null or the text NaN
        if not isinstance(value, (int, float)) or value != value:
            value = None
        sensors[node["SensorId"]] = Sensor(
            node["SensorId"], hardware, node.get("Type", ""),
            node.get("Text", ""), value,
        )
    for child in node.get("Children", ()):
        ReadTree(child, hardware, sensors)
    return sensors


def FindSensor(sensors, name):
    """Find a sensor by its id, its full label, or its name if unique."""
    name = name.strip()
    if name in sensors:
        return sensors[name]
    lower = name.lower()
    for getter in (lambda s: s.label, lambda s: s.name):
        found = [s for s in sensors.values() if getter(s).lower() == lower]
        if len(found) == 1:
            return found[0]
        if found:
            raise HardwareError(
                "Several sensors are named %s. Use one of: %s"
                % (name, ", ".join(sensor.id for sensor in found))
            )
    raise HardwareError("There is no sensor named " + name)


class Monitor:
    def __init__(
        self, address, username="", password="", alarms=(), interval=2.0,
        onConnect=None, onDisconnect=None, onAlarm=None, onError=None,
        timeout=5,
    ):
        address = address.strip().rstrip("/")
        if "://" not in address:
            address = "http://" + address
        self._url = address + "/data.json"
        # LibreHardwareMonitor reads this header without checking it exists
        self._headers = {"Accept-Encoding": "identity"}
        if username:
            login = "%s:%s" % (username, password)
            self._headers["Authorization"] = "Basic " + base64.b64encode(
                login.encode("utf-8")
            ).decode("ascii")
        self.alarms = list(alarms)
        self._interval = interval
        self._timeout = timeout
        self._onConnect = onConnect or (lambda: None)
        self._onDisconnect = onDisconnect or (lambda reason: None)
        self._onAlarm = onAlarm or (lambda alarm, sensor, started: None)
        self._onError = onError or (lambda message: None)
        self._reported = set()
        self._opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({})
        )
        self._stop = threading.Event()
        self._thread = threading.Thread(
            target=self._Run, name="HardwareMonitor", daemon=True
        )
        self.sensors = {}

    def Start(self):
        self._thread.start()

    def Stop(self):
        self._stop.set()
        self._thread.join(1)

    def Read(self):
        request = urllib.request.Request(self._url, headers=self._headers)
        try:
            with self._opener.open(request, timeout=self._timeout) as answer:
                return ReadTree(json.loads(answer.read()))
        except urllib.error.HTTPError as exc:
            exc.close()
            if exc.code == 401:
                raise HardwareError("wrong user name or password") from exc
            raise HardwareError("error %d" % exc.code) from exc
        except OSError as exc:
            raise HardwareError(
                str(getattr(exc, "reason", None) or exc)
            ) from exc
        except (ValueError, AttributeError, TypeError) as exc:
            raise HardwareError("unreadable answer") from exc

    def _Run(self):
        failed = False
        while not self._stop.is_set():
            try:
                sensors = self.Read()
            except HardwareError as exc:
                if not failed and not self._stop.is_set():
                    self._onDisconnect(str(exc))
                failed = True
                self.sensors = {}
            else:
                if self._stop.is_set():
                    return
                first, self.sensors = not self.sensors, sensors
                failed = False
                if first:
                    self._onConnect()
                self._CheckAlarms(sensors)
            self._stop.wait(self._interval)

    def _CheckAlarms(self, sensors):
        for alarm in self.alarms:
            try:
                sensor = FindSensor(sensors, alarm.sensor)
            except HardwareError as exc:
                if alarm.name not in self._reported:
                    self._reported.add(alarm.name)
                    self._onError("%s: %s" % (alarm.name, exc))
                continue
            if sensor.value is None:
                continue
            started = alarm.Update(sensor.value)
            if started is not None:
                self._onAlarm(alarm, sensor, started)
