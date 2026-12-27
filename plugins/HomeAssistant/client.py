# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.
"""
Connection to Home Assistant's WebSocket API.

This module does not import eg or wx, so it can be tested on its own.
API reference: https://developers.home-assistant.io/docs/api/websocket
"""

import json
import ssl
import threading
from urllib.parse import urlsplit

import websocket


class HomeAssistantError(Exception):
    """A request failed or could not be sent."""


class AuthenticationError(HomeAssistantError):
    """Home Assistant rejected the access token."""


def WebSocketUrl(address):
    """
    Turn the address a user would type into the WebSocket address.

    >>> WebSocketUrl("homeassistant.local:8123")
    'ws://homeassistant.local:8123/api/websocket'
    """
    address = address.strip()
    if "://" not in address:
        address = "http://" + address
    parts = urlsplit(address)
    schemes = {"http": "ws", "https": "wss", "ws": "ws", "wss": "wss"}
    scheme = schemes.get(parts.scheme.lower())
    if scheme is None or not parts.hostname:
        raise ValueError("Not a valid Home Assistant address: " + address)
    path = parts.path.rstrip("/")
    if not path.endswith("/api/websocket"):
        path += "/api/websocket"
    return "%s://%s%s" % (scheme, parts.netloc, path)


class Client:
    """
    Keeps one connection open and reconnects when it is lost.

    The callbacks run on the connection's own thread:

    * onConnect()
    * onDisconnect(reason)
    * onAuthFailed(message): no further attempts are made after this
    * onEvent(eventType, data)
    * onError(message)
    """

    CONNECT_TIMEOUT = 10
    REPLY_TIMEOUT = 10
    # Silence after which the connection is tested with a ping. If the ping
    # stays unanswered for as long again, the connection counts as lost.
    IDLE_TIMEOUT = 30
    RETRY_DELAYS = (2, 5, 10, 30, 60)

    def __init__(
        self,
        address,
        token,
        eventTypes=(),
        verifyCertificate=True,
        onConnect=None,
        onDisconnect=None,
        onAuthFailed=None,
        onEvent=None,
        onError=None,
    ):
        self.url = WebSocketUrl(address)
        self.token = token
        # state_changed is always needed to keep self.states current
        self.eventTypes = ["state_changed"] + [
            name for name in dict.fromkeys(eventTypes)
            if name != "state_changed"
        ]
        self.verifyCertificate = verifyCertificate
        self.onConnect = onConnect
        self.onDisconnect = onDisconnect
        self.onAuthFailed = onAuthFailed
        self.onEvent = onEvent
        self.onError = onError
        self.states = {}
        self.connected = False
        self._socket = None
        self._lock = threading.Lock()
        self._lastId = 0
        self._pending = {}
        self._stopEvent = threading.Event()
        self._thread = None

    def Start(self):
        self._thread = threading.Thread(
            target=self._Run, name="HomeAssistant", daemon=True
        )
        self._thread.start()

    def Stop(self):
        """Close the connection. No callbacks are made after this."""
        self._stopEvent.set()
        connection = self._socket
        if connection is not None:
            # wakes up the thread, which may be waiting for data
            try:
                connection.abort()
            except OSError:
                pass  # already closed
        if self._thread and self._thread is not threading.current_thread():
            self._thread.join(2)

    def Send(self, message, callback=None):
        """
        Send a command without waiting.

        :param callback: called as callback(result, error); one is None.
        """
        with self._lock:
            if not self.connected:
                raise HomeAssistantError("Not connected to Home Assistant")
            self._SendLocked(message, callback)

    def Request(self, message, timeout=None):
        """
        Send a command and return its result.

        Must not be called from one of the callbacks.
        """
        done = threading.Event()
        answer = []

        def OnAnswer(result, error):
            answer.extend((result, error))
            done.set()

        self.Send(message, OnAnswer)
        if not done.wait(self.REPLY_TIMEOUT if timeout is None else timeout):
            raise HomeAssistantError("Home Assistant did not answer in time")
        result, error = answer
        if error is not None:
            raise HomeAssistantError(error)
        return result

    def _SendLocked(self, message, callback=None):
        # Ids must increase in the order in which they are sent, so taking
        # the id and sending happen under the same lock.
        self._lastId += 1
        messageId = self._lastId
        if callback is not None:
            self._pending[messageId] = callback
        try:
            self._socket.send(json.dumps(dict(message, id=messageId)))
        except (OSError, websocket.WebSocketException) as exc:
            self._pending.pop(messageId, None)
            raise HomeAssistantError("Sending failed: %s" % exc) from exc
        return messageId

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

    def _Run(self):
        attempt = 0
        lastReason = None
        while not self._stopEvent.is_set():
            wasConnected = False
            try:
                self._Connect()
                wasConnected = True
                attempt = 0
                lastReason = None
                self._Notify(self.onConnect)
                self._Listen()
                reason = "Connection closed"
            except AuthenticationError as exc:
                self._Close()
                self._Notify(self.onAuthFailed, str(exc))
                return
            except (
                OSError,
                ValueError,
                HomeAssistantError,
                websocket.WebSocketException,
            ) as exc:
                reason = str(exc) or type(exc).__name__
            self._Close()
            if wasConnected:
                self._Notify(self.onDisconnect, reason)
            elif reason != lastReason:
                # report each cause once, not on every retry
                self._Notify(
                    self.onError, "Cannot connect to %s: %s" % (
                        self.url, reason
                    )
                )
                lastReason = reason
            delay = self.RETRY_DELAYS[min(attempt, len(self.RETRY_DELAYS) - 1)]
            attempt += 1
            self._stopEvent.wait(delay)

    def _Connect(self):
        options = {}
        if not self.verifyCertificate:
            options = {"cert_reqs": ssl.CERT_NONE, "check_hostname": False}
        connection = websocket.create_connection(
            self.url,
            timeout=self.CONNECT_TIMEOUT,
            sslopt=options,
            enable_multithread=True,
        )
        self._socket = connection
        if self._stopEvent.is_set():
            raise HomeAssistantError("Stopped")

        if self._Receive().get("type") != "auth_required":
            raise HomeAssistantError("Unexpected greeting from the server")
        connection.send(
            json.dumps({"type": "auth", "access_token": self.token})
        )
        reply = self._Receive()
        if reply.get("type") == "auth_invalid":
            raise AuthenticationError(
                reply.get("message", "Access token rejected")
            )
        if reply.get("type") != "auth_ok":
            raise HomeAssistantError("Unexpected answer to the access token")

        with self._lock:
            self._lastId = 0
            # Subscribe before asking for the states, so no change is missed
            # in between. Events arrive in order with the answer.
            for eventType in self.eventTypes:
                self._SendLocked(
                    {"type": "subscribe_events", "event_type": eventType},
                    self._ReportFailure("Cannot listen for " + eventType),
                )
            statesId = self._SendLocked({"type": "get_states"})
        early = []
        while True:
            message = self._Receive()
            if message.get("id") == statesId:
                break
            if message.get("type") == "event":
                early.append(message)
            else:
                self._Handle(message)
        if not message.get("success"):
            raise HomeAssistantError(self._ErrorText(message))
        self.states = {
            state["entity_id"]: state for state in message["result"]
        }
        connection.settimeout(self.IDLE_TIMEOUT)
        self.connected = True
        for message in early:
            self._Handle(message)

    def _Receive(self):
        text = self._socket.recv()
        if not text:
            raise HomeAssistantError("Connection closed by Home Assistant")
        return json.loads(text)

    def _Listen(self):
        pingSent = False
        while not self._stopEvent.is_set():
            try:
                message = self._Receive()
            except websocket.WebSocketTimeoutException:
                if pingSent:
                    raise HomeAssistantError("Home Assistant stopped answering")
                self.Send({"type": "ping"})
                pingSent = True
                continue
            pingSent = False
            self._Handle(message)

    def _Handle(self, message):
        kind = message.get("type")
        if kind == "event":
            event = message.get("event") or {}
            eventType = event.get("event_type")
            data = event.get("data") or {}
            if eventType == "state_changed":
                entityId = data.get("entity_id")
                if data.get("new_state") is None:
                    self.states.pop(entityId, None)
                else:
                    self.states[entityId] = data["new_state"]
            self._Notify(self.onEvent, eventType, data)
        elif kind == "result":
            callback = self._pending.pop(message.get("id"), None)
            if callback is None:
                return
            if message.get("success"):
                callback(message.get("result"), None)
            else:
                callback(None, self._ErrorText(message))

    @staticmethod
    def _ErrorText(message):
        error = message.get("error") or {}
        return error.get("message") or error.get("code") or "Unknown error"

    def _ReportFailure(self, prefix):
        def OnAnswer(dummyResult, error):
            if error is not None:
                self._Notify(self.onError, "%s: %s" % (prefix, error))
        return OnAnswer

    def _Close(self):
        with self._lock:
            self.connected = False
            connection, self._socket = self._socket, None
            pending, self._pending = self._pending, {}
        if connection is not None:
            try:
                connection.close(timeout=1)
            except (OSError, websocket.WebSocketException):
                pass
        for callback in pending.values():
            callback(None, "The connection to Home Assistant was lost")
