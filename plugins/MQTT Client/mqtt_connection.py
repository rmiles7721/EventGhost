# -*- coding: utf-8 -*-
#
# This file is part of the MQTT Client plugin for EventGhost.
# Based on the MQTT Client plugin, Copyright (C) 2016 Walter Kraembring.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License version 2 as published by the
# Free Software Foundation.
"""Broker connections for the MQTT Client plugin.

This module does not import EventGhost, so it can be tested on its own.
Callbacks run on the MQTT network thread.
"""

import ssl
import sys
import threading
import time
import uuid
from dataclasses import dataclass, field, replace

import paho.mqtt.client as mqtt

CONNECT_TIMEOUT = 5.0
KEEPALIVE = 60
LARGE_MESSAGE = 128 * 1024  # bytes


class MqttError(Exception):
    """A connection or publish problem, worded for the user."""


@dataclass(frozen=True)
class BrokerSettings:
    host: str
    port: int = 1883
    client_id: str = ""
    username: str = ""
    password: str = field(default="", repr=False)
    use_tls: bool = False
    ca_cert: str = ""       # empty: trust the Windows certificate store
    client_cert: str = ""
    client_key: str = ""


def create_client(settings, clean_session=True):
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id=settings.client_id,
        # MQTT requires a clean session when the client has no id.
        clean_session=clean_session or not settings.client_id,
        protocol=mqtt.MQTTv311,
    )
    client.connect_timeout = CONNECT_TIMEOUT
    if settings.username:
        client.username_pw_set(settings.username, settings.password or None)
    if settings.use_tls:
        client.tls_set_context(create_tls_context(settings))
    return client


def start_network_thread(client):
    try:
        client.loop_start()
    except OSError as err:
        raise MqttError("Cannot start a connection: %s" % err) from err


def create_tls_context(settings):
    try:
        context = ssl.create_default_context(cafile=settings.ca_cert or None)
    except (OSError, ssl.SSLError) as err:
        raise MqttError(
            "Cannot read CA certificate %r: %s" % (settings.ca_cert, err)
        ) from err
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    if settings.client_cert:
        try:
            context.load_cert_chain(
                settings.client_cert, settings.client_key or None
            )
        except (OSError, ssl.SSLError) as err:
            raise MqttError(
                "Cannot read client certificate %r or its key: %s"
                % (settings.client_cert, err)
            ) from err
    return context


class RepeatFilter:
    """Tells whether a message repeats the last one on its topic too soon."""

    def __init__(self, clock=time.monotonic):
        self.clock = clock
        self.last = {}

    def is_repeat(self, topic, payload, seconds):
        now = self.clock()
        previous = self.last.get(topic)
        if (
            previous is not None
            and previous[0] == payload
            and now - previous[1] < seconds
        ):
            return True
        self.last[topic] = (payload, now)
        return False


class Subscription:
    """Keeps one subscription running until stop() is called.

    on_message(topic, payload) receives the topic as str and payload as bytes.
    on_status(connected, text) is called once for each change of state, not
    for every failed attempt to reconnect.
    """

    def __init__(
        self,
        settings,
        topic,
        on_message,
        on_status,
        persistent=False,
        min_retry=1,
        max_retry=60,
    ):
        self.settings = settings
        self.topic = topic
        self.qos = 2 if persistent else 0
        self.on_message = on_message
        self.on_status = on_status
        self._status = None
        self._stopping = False
        self._client = client = create_client(settings, not persistent)
        client.reconnect_delay_set(min_retry, max_retry)
        client.on_connect = self._on_connect
        client.on_connect_fail = self._on_connect_fail
        client.on_disconnect = self._on_disconnect
        client.on_subscribe = self._on_subscribe
        client.on_message = self._on_message

    def start(self):
        self._client.connect_async(
            self.settings.host, self.settings.port, KEEPALIVE
        )
        start_network_thread(self._client)

    def stop(self, wait=True):
        """Stop; without wait, the network thread ends in the background."""
        self._stopping = True
        self._client.disconnect()
        if wait:
            self._client.loop_stop()

    def _set_status(self, connected, text):
        if self._stopping or self._status == (connected, text):
            return
        self._status = (connected, text)
        self.on_status(connected, text)

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            self._set_status(False, "Broker refused: %s" % reason_code)
        else:
            client.subscribe(self.topic, self.qos)

    def _on_subscribe(self, client, userdata, mid, reason_codes, properties):
        if any(code.is_failure for code in reason_codes):
            self._set_status(
                False, "Broker refused the subscription to %r" % self.topic
            )
        else:
            self._set_status(True, "Connected")

    def _on_connect_fail(self, client, userdata):
        self._set_status(False, "Cannot reach the broker")

    def _on_disconnect(
        self, client, userdata, flags, reason_code, properties
    ):
        # A refused login also ends here; its own message is the useful one.
        if self._status is not None and self._status[0]:
            self._set_status(False, "Connection lost: %s" % reason_code)

    def _on_message(self, client, userdata, message):
        if self._stopping:
            return
        self.on_message(message.topic, message.payload)


class Publisher:
    """Publishes over one connection that stays open until stop() is called.

    A connection for each message would use up several of Windows' network
    ports and buffers every time, which are only freed minutes later.
    """

    # Short, to notice soon that the connection died, e.g. in standby.
    KEEPALIVE = 15
    # A broker that hangs up this soon after a large message refused it.
    REFUSAL_TIME = 10.0

    def __init__(self, settings, min_retry=1, max_retry=30, report=None):
        # The connection stays open, so its id must not be used elsewhere. The
        # broker would disconnect one of the two.
        settings = replace(
            settings, client_id="eventghost-" + uuid.uuid4().hex[:12]
        )
        self.settings = settings
        self.last_used = time.monotonic()
        self._changed = threading.Condition()
        self._connected = False
        self._problem = None  # why the last attempt to connect failed
        self._report = report  # called once if a large message is refused
        self._large = None  # size and time of the last large message
        self._client = client = create_client(settings)
        client.reconnect_delay_set(min_retry, max_retry)
        client.on_connect = self._on_connect
        client.on_connect_fail = self._on_connect_fail
        client.on_disconnect = self._on_disconnect

    def start(self):
        self._client.connect_async(
            self.settings.host, self.settings.port, self.KEEPALIVE
        )
        start_network_thread(self._client)

    def stop(self, wait=True):
        """Stop; without wait, the network thread ends in the background."""
        self._client.disconnect()
        if wait:
            self._client.loop_stop()

    def publish(self, topic, payload, qos=0, retain=False, timeout=10.0):
        """Publish a message (str or bytes) and wait until it has been sent.

        With qos 1 or 2 this waits for the broker to confirm it. Raises
        MqttError, at once if the broker is known to be unreachable.
        """
        self.last_used = time.monotonic()
        deadline = self.last_used + timeout
        with self._changed:
            self._changed.wait_for(
                lambda: self._connected or self._problem, timeout
            )
            if not self._connected:
                raise MqttError(
                    self._problem or "The broker did not answer in time"
                )
        size = len(payload.encode() if isinstance(payload, str) else payload)
        if size >= LARGE_MESSAGE:
            self._large = (size, time.monotonic())
        try:
            info = self._client.publish(topic, payload, qos, retain)
            info.wait_for_publish(max(0.0, deadline - time.monotonic()))
        except (ValueError, RuntimeError) as err:
            raise MqttError("Cannot publish: %s" % err) from err
        if not info.is_published():
            raise MqttError("The broker did not confirm the message in time")

    def _set_state(self, connected, problem=None):
        with self._changed:
            self._connected = connected
            self._problem = problem
            self._changed.notify_all()

    def _on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            self._set_state(False, "Broker refused: %s" % reason_code)
        else:
            self._set_state(True)

    def _on_connect_fail(self, client, userdata):
        # Paho calls this while it handles the exception.
        self._set_state(False, "Cannot connect to %s:%s: %s" % (
            self.settings.host, self.settings.port,
            sys.exc_info()[1] or "unknown reason",
        ))

    def _on_disconnect(
        self, client, userdata, flags, reason_code, properties
    ):
        # A refused login also ends here; its own message is the useful one.
        if self._connected:
            self._set_state(False)
            self._report_refusal(reason_code)

    def _report_refusal(self, reason_code):
        """Tell once that the broker hung up because of a large message.

        Without qos the message counts as sent by then, so publish() cannot
        notice it.
        """
        if not (self._report and self._large and reason_code.is_failure):
            return
        size, sent = self._large
        if time.monotonic() - sent < self.REFUSAL_TIME:
            report, self._report = self._report, None
            report(
                "The broker closed the connection after a message of %.1f MB."
                " It may not accept messages that large." % (size / 1e6)
            )


class PublisherPool:
    """One Publisher for each broker and login, and one for large messages.

    Many brokers hang up on a message that is too large for them. Other
    messages must not get lost with that connection.
    """

    MAX_IDLE = 600.0

    def __init__(self, report=None):
        self._report = report
        self._lock = threading.Lock()
        self._publishers = {}

    def publish(self, settings, topic, payload, *args, **kwargs):
        publisher = self._get(settings, len(payload) >= LARGE_MESSAGE)
        publisher.publish(topic, payload, *args, **kwargs)

    def _get(self, settings, large=False):
        settings = replace(settings, client_id="")
        key = (settings, large)
        with self._lock:
            limit = time.monotonic() - self.MAX_IDLE
            for other, publisher in list(self._publishers.items()):
                if other != key and publisher.last_used < limit:
                    del self._publishers[other]
                    publisher.stop(wait=False)
            publisher = self._publishers.get(key)
            if publisher is None:
                publisher = Publisher(settings, report=self._report)
                publisher.start()
                self._publishers[key] = publisher
            return publisher

    def stop(self):
        with self._lock:
            for publisher in self._publishers.values():
                publisher.stop(wait=False)
            self._publishers.clear()
