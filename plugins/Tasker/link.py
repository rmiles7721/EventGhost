# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

"""
The connection to Tasker: one HTTP request per message, in both directions.

This module does not import eg or wx, so it can be tested on its own.
"""

import hmac
import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

MAX_BODY = 1024 * 1024
PATH = "/eventghost"


class TaskerError(Exception):
    pass


def ParsePhones(text):
    """Read lines of "name = address:port" into a dictionary."""
    phones = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        name, dummy, address = (part.strip() for part in line.partition("="))
        host, dummy, port = address.rpartition(":")
        if not (name and host and port.isdigit() and 0 < int(port) < 65536):
            raise ValueError(
                "This line needs a name, an address and a port: "
                + line.strip()
            )
        if name.lower() in (known.lower() for known in phones):
            raise ValueError("Two phones are named " + name)
        phones[name] = address
    return phones


def Send(address, password, event, payload, timeout=10):
    """
    Start the HTTP Request event on the phone and return Tasker's answer.
    """
    body = json.dumps(
        {"event": event, "payload": payload, "password": password}
    ).encode("utf-8")
    request = urllib.request.Request(
        "http://%s%s" % (address, PATH),
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    # a proxy set in Windows must not get messages for the local network
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(request, timeout=timeout) as answer:
            text = answer.read(MAX_BODY).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        exc.close()
        raise TaskerError(
            "Tasker answered with error %d. Check that a profile with the "
            "HTTP Request event uses this port and the path %s."
            % (exc.code, PATH)
        ) from exc
    except OSError as exc:
        reason = getattr(exc, "reason", None) or exc
        raise TaskerError("no connection to the phone: %s" % reason) from exc
    try:
        return json.loads(text)
    except ValueError:
        return text


class Server:
    """Receives messages from Tasker's HTTP Request action."""

    def __init__(self, port, password, onEvent):
        if not password:
            raise ValueError("a password is needed to receive messages")
        self._password = password.encode("utf-8")
        self._onEvent = onEvent
        self._server = _HttpServer(("", port), self._MakeHandler())
        self.port = self._server.server_port
        self._thread = threading.Thread(
            target=self._server.serve_forever, name="Tasker", daemon=True
        )

    def Start(self):
        self._thread.start()

    def Stop(self):
        self._server.shutdown()
        self._server.server_close()

    def _MakeHandler(self):
        server = self

        class Handler(BaseHTTPRequestHandler):
            timeout = 10

            def log_message(self, *dummyArgs):
                pass

            def do_POST(self):
                status, text = server._Handle(self)
                body = text.encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        return Handler

    def _Handle(self, request):
        given = request.headers.get("Password", "").encode("latin-1")
        if not hmac.compare_digest(given, self._password):
            return 403, "Wrong password"
        try:
            length = int(request.headers.get("Content-Length", 0))
        except ValueError:
            length = -1
        if not 0 <= length <= MAX_BODY:
            return 413, "Too long"
        body = request.rfile.read(length).decode("utf-8", "replace")
        event = unquote(urlsplit(request.path).path).strip("/ ")
        if not event:
            return 400, "Put the event name after the address"
        payload = None
        if body:
            try:
                payload = json.loads(body)
            except ValueError:
                payload = body
        self._onEvent(event.replace("/", "."), payload)
        return 200, "OK"


class _HttpServer(ThreadingHTTPServer):
    daemon_threads = True
    # On Windows, reusing an address would let two programs share the port
    allow_reuse_address = False
