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
import threading
import time
from dataclasses import dataclass, field

import paho.mqtt.client as mqtt

CONNECT_TIMEOUT = 5.0
KEEPALIVE = 60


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
        self._client.loop_start()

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


def publish(settings, topic, payload, qos=0, retain=False, timeout=10.0):
    """Publish one message (str or bytes) and wait until it has been sent.

    With qos 1 or 2 this waits for the broker to confirm it. Raises MqttError.
    """
    deadline = time.monotonic() + timeout
    answered = threading.Event()
    refusal = []

    def on_connect(client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            refusal.append(str(reason_code))
        answered.set()

    client = create_client(settings)
    client.on_connect = on_connect
    try:
        client.connect(settings.host, settings.port, KEEPALIVE)
    except (OSError, ValueError) as err:
        raise MqttError(
            "Cannot connect to %s:%s: %s" % (settings.host, settings.port, err)
        ) from err
    client.loop_start()
    try:
        if not answered.wait(max(0.0, deadline - time.monotonic())):
            raise MqttError("The broker did not answer in time")
        if refusal:
            raise MqttError("Broker refused: %s" % refusal[0])
        try:
            info = client.publish(topic, payload, qos, retain)
            info.wait_for_publish(max(0.0, deadline - time.monotonic()))
        except (ValueError, RuntimeError) as err:
            raise MqttError("Cannot publish: %s" % err) from err
        if not info.is_published():
            raise MqttError("The broker did not confirm the message in time")
    finally:
        client.disconnect()
        client.loop_stop()
