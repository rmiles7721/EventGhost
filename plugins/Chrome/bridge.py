# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
A WebSocket server on this PC that EventGhost's Chrome extension connects to.

This module does not import eg or wx, so it can be tested on its own.
"""

import asyncio
import hmac
import itertools
import json
import threading

import tornado.httpserver
import tornado.netutil
import tornado.web
import tornado.websocket


class ChromeError(Exception):
    pass


class Bridge:
    """
    :param onConnect: called without arguments
    :param onDisconnect: called without arguments
    :param onEvent: called with the name and the data of an event
    """

    def __init__(self, port, key, onConnect, onDisconnect, onEvent):
        if not key:
            raise ValueError("a key is needed")
        self._key = key.encode("utf-8")
        self._onConnect = onConnect
        self._onDisconnect = onDisconnect
        self._onEvent = onEvent
        self._socket = None
        self._waiting = {}
        self._ids = itertools.count(1)
        # raises OSError here if the port is in use
        self._listeners = tornado.netutil.bind_sockets(port, "127.0.0.1")
        self.port = self._listeners[0].getsockname()[1]
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(
            target=self._Run, name="Chrome", daemon=True
        )

    @property
    def connected(self):
        return self._socket is not None

    def Start(self):
        self._thread.start()

    def Stop(self):
        self._onConnect = self._onDisconnect = lambda: None
        self._onEvent = lambda name, data: None
        self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join(2)

    def Call(self, command, timeout=10, **data):
        """Send a command to the extension and return its answer."""
        socket = self._socket
        if socket is None:
            raise ChromeError(
                "Chrome is not connected. Check that it is running and that "
                "the EventGhost extension has the right key."
            )
        callId = next(self._ids)
        done, box = threading.Event(), {}
        self._waiting[callId] = (done, box)
        text = json.dumps(dict(data, id=callId, command=command))
        try:
            self._loop.call_soon_threadsafe(self._Send, socket, text)
            if not done.wait(timeout):
                raise ChromeError("Chrome does not answer")
        finally:
            self._waiting.pop(callId, None)
        if box.get("error"):
            raise ChromeError(box["error"])
        return box.get("result")

    @staticmethod
    def _Send(socket, text):
        try:
            socket.write_message(text)
        except tornado.websocket.WebSocketClosedError:
            pass

    def _Run(self):
        # Windows' standard loop lacks functions that tornado needs, unless
        # tornado's own selector thread is used, which it does by itself
        asyncio.set_event_loop(self._loop)
        server = None

        async def Begin():
            nonlocal server
            app = tornado.web.Application(
                [("/", _Handler, {"bridge": self})],
                log_function=lambda handler: None,
                websocket_ping_interval=0,
                websocket_max_message_size=4 * 1024 * 1024,
            )
            server = tornado.httpserver.HTTPServer(app)
            server.add_sockets(self._listeners)

        self._loop.run_until_complete(Begin())
        try:
            self._loop.run_forever()
        finally:
            server.stop()
            if self._socket is not None:
                self._socket.close()
            self._loop.run_until_complete(asyncio.sleep(0.1))
            for task in asyncio.all_tasks(self._loop):
                task.cancel()
            self._loop.run_until_complete(asyncio.sleep(0))
            self._loop.close()

    def _Opened(self, socket):
        old, self._socket = self._socket, socket
        if old is not None:
            old.close()
        else:
            self._onConnect()

    def _Closed(self, socket):
        if socket is not self._socket:
            return
        self._socket = None
        for done, box in list(self._waiting.values()):
            box["error"] = "Chrome was closed"
            done.set()
        self._onDisconnect()

    def _Received(self, message):
        if "event" in message:
            self._onEvent(str(message["event"]), message.get("data"))
        elif message.get("id") in self._waiting:
            done, box = self._waiting[message["id"]]
            box.update(message)
            done.set()


class _Handler(tornado.websocket.WebSocketHandler):
    def initialize(self, bridge):
        self.bridge = bridge
        self.accepted = False

    def check_origin(self, origin):
        # Web pages cannot fake this, so no website can connect
        return origin.startswith("chrome-extension://")

    def on_message(self, text):
        try:
            message = json.loads(text)
            if not isinstance(message, dict):
                raise ValueError
        except ValueError:
            self.close()
            return
        if self.accepted:
            self.bridge._Received(message)
            return
        # The first message has to be the key
        key = str(message.get("key", "")).encode("utf-8")
        if not hmac.compare_digest(key, self.bridge._key):
            self.close(4001, "wrong key")
            return
        self.accepted = True
        self.write_message('{"accepted": true}')
        self.bridge._Opened(self)

    def on_close(self):
        self.bridge._Closed(self)
