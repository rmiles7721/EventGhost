# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.
"""
Connection to one WLED light.

Commands are sent over HTTP. A WebSocket, one per light, reports changes.
This module does not import eg or wx, so it can be tested on its own.
API reference: https://kno.wled.ge/interfaces/json-api/
"""

import json
import threading
import urllib.request

import websocket

# Lights are on the local network, so a configured proxy must not be used.
_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class WledError(Exception):
    """A command could not be carried out."""


def CleanAddress(address):
    """Reduce what a user would type to host or host:port."""
    address = address.strip()
    if "://" in address:
        address = address.split("://", 1)[1]
    return address.split("/", 1)[0]


def Changes(old, new):
    """
    List the differences between two states as (kind, value) tuples.

    kind is one of "On", "Off", "Brightness", "Preset" and "Effect".
    """
    result = []
    if new.get("on") != old.get("on"):
        result.append(("On" if new.get("on") else "Off", None))
    if new.get("bri") != old.get("bri"):
        result.append(("Brightness", new.get("bri")))
    if new.get("ps") != old.get("ps") and new.get("ps", -1) > 0:
        result.append(("Preset", new["ps"]))
    effect = MainSegment(new).get("fx")
    if effect is not None and effect != MainSegment(old).get("fx"):
        result.append(("Effect", effect))
    return result


def MainSegment(state):
    segments = state.get("seg") or []
    main = state.get("mainseg", 0)
    for segment in segments:
        if segment.get("id") == main:
            return segment
    return segments[0] if segments else {}


class Light:
    """
    The callbacks run on the light's own thread:

    * onConnect(light), onDisconnect(light, reason)
    * onChange(light, kind, value), see Changes()
    * onError(light, message)
    """

    TIMEOUT = 5
    # Silence after which the connection is tested. If that stays unanswered
    # for as long again, the connection counts as lost.
    IDLE_TIMEOUT = 20
    RETRY_DELAYS = (2, 5, 10, 30, 60)

    def __init__(
        self,
        name,
        address,
        onConnect=None,
        onDisconnect=None,
        onChange=None,
        onError=None,
    ):
        self.name = name
        self.address = CleanAddress(address)
        self.onConnect = onConnect
        self.onDisconnect = onDisconnect
        self.onChange = onChange
        self.onError = onError
        self.connected = False
        self.state = {}
        self.info = {}
        self.effects = []
        self.palettes = []
        self.presets = {}
        self._presetsTime = None
        self._socket = None
        self._stopEvent = threading.Event()
        self._thread = None

    def Start(self):
        self._thread = threading.Thread(
            target=self._Run, name="WLED " + self.name, daemon=True
        )
        self._thread.start()

    def RequestStop(self):
        """Begin closing. No callbacks are made after this."""
        self._stopEvent.set()
        connection = self._socket
        if connection is not None:
            try:
                connection.abort()
            except OSError:
                pass  # already closed

    def Join(self, timeout):
        if self._thread and self._thread is not threading.current_thread():
            self._thread.join(timeout)

    # Commands

    def Send(self, command):
        """Send a JSON API command and wait until the light accepts it."""
        answer = self._Http("/json/state", command)
        if isinstance(answer, dict) and "error" in answer:
            raise WledError("The light reported error %s" % answer["error"])

    def GetState(self):
        """The current state, asked from the light if it is not known."""
        if self.connected and self.state:
            return self.state
        return self._Http("/json/state")

    def FindEffect(self, effect):
        if not self.effects:
            self.effects = self._Http("/json/eff")
        return self._Find(self.effects, effect, "effect")

    def FindPalette(self, palette):
        if not self.palettes:
            self.palettes = self._Http("/json/pal")
        return self._Find(self.palettes, palette, "palette")

    def FindPreset(self, preset):
        """Look a preset up by name or number."""
        preset = preset.strip()
        if preset.isdigit():
            return int(preset)
        if not self.presets:
            self._LoadPresets()
        for number, name in self.presets.items():
            if name.lower() == preset.lower():
                return number
        raise WledError("There is no preset named " + preset)

    @staticmethod
    def _Find(names, wanted, kind):
        wanted = wanted.strip()
        for number, name in enumerate(names):
            if name.lower() == wanted.lower() and name not in ("RSVD", "-"):
                return number
        if wanted.isdigit():
            return int(wanted)
        raise WledError("There is no %s named %s" % (kind, wanted))

    def _Http(self, path, data=None):
        request = urllib.request.Request("http://" + self.address + path)
        if data is not None:
            request.data = json.dumps(data).encode("utf-8")
            request.add_header("Content-Type", "application/json")
        try:
            with _opener.open(request, timeout=self.TIMEOUT) as answer:
                return json.loads(answer.read().decode("utf-8", "replace"))
        except (OSError, ValueError) as exc:
            # OSError includes urllib's URLError and HTTPError
            raise WledError(str(getattr(exc, "reason", exc))) from exc

    # Connection

    def _LoadPresets(self):
        presets = self._Http("/presets.json")
        self.presets = {
            int(number): preset.get("n") or "Preset " + number
            for number, preset in presets.items()
            if number.isdigit() and int(number) > 0 and preset
        }

    def _Notify(self, callback, *args):
        if callback is None or self._stopEvent.is_set():
            return
        try:
            callback(self, *args)
        except Exception as exc:
            if callback is not self.onError:
                self._Notify(
                    self.onError, "%s: %s" % (type(exc).__name__, exc)
                )

    def _Run(self):
        attempt = 0
        reported = False
        while not self._stopEvent.is_set():
            wasConnected = False
            try:
                self._Connect()
                wasConnected = True
                attempt = 0
                reported = False
                self._Listen()
                reason = "Connection closed"
            except (
                OSError, ValueError, WledError, websocket.WebSocketException
            ) as exc:
                reason = str(exc) or type(exc).__name__
            self.connected = False
            connection, self._socket = self._socket, None
            if connection is not None:
                try:
                    connection.close(timeout=1)
                except (OSError, websocket.WebSocketException):
                    pass
            if wasConnected:
                self._Notify(self.onDisconnect, reason)
            elif not reported:
                # once, not on every retry: a light may be off for hours
                self._Notify(self.onError, "Cannot connect: " + reason)
                reported = True
            delay = self.RETRY_DELAYS[min(attempt, len(self.RETRY_DELAYS) - 1)]
            attempt += 1
            self._stopEvent.wait(delay)

    def _Connect(self):
        self._socket = websocket.create_connection(
            "ws://%s/ws" % self.address,
            timeout=self.TIMEOUT,
            enable_multithread=True,
            http_no_proxy=["*"],
        )
        if self._stopEvent.is_set():
            raise WledError("Stopped")
        # The light sends its state on its own right after connecting
        message = self._Receive()
        while "state" not in message:
            message = self._Receive()
        # Names can change with a firmware update, so load them each time
        self.effects = self._Http("/json/eff")
        self.palettes = self._Http("/json/pal")
        self._presetsTime = None
        self._socket.settimeout(self.IDLE_TIMEOUT)
        self.connected = True
        self._Notify(self.onConnect)
        self._Update(message)

    def _Receive(self):
        text = self._socket.recv()
        if not text:
            raise WledError("The light closed the connection")
        if text == "pong":
            return {}
        message = json.loads(text)
        return message if isinstance(message, dict) else {}

    def _Listen(self):
        testSent = False
        while not self._stopEvent.is_set():
            try:
                message = self._Receive()
            except websocket.WebSocketTimeoutException:
                if testSent:
                    raise WledError("The light stopped answering")
                # WLED's own heartbeat, answered with "pong"
                self._socket.send("p")
                testSent = True
                continue
            testSent = False
            if "state" in message:
                self._Update(message)

    def _Update(self, message):
        self.info = message.get("info", self.info)
        presetsTime = self.info.get("fs", {}).get("pmt")
        if self._presetsTime is None or presetsTime != self._presetsTime:
            try:
                self._LoadPresets()
                self._presetsTime = presetsTime or 0
            except WledError as exc:
                self._Notify(self.onError, "Cannot read presets: %s" % exc)
        old, self.state = self.state, message["state"]
        if old:
            for kind, value in Changes(old, self.state):
                self._Notify(self.onChange, kind, value)
