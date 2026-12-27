"""Runs against a real mosquitto broker started on local ports."""
import queue
import shutil
import socket
import subprocess
import time

import pytest
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "plugins", "MQTT Client"))

from mqtt_connection import (
    BrokerSettings, MqttError, Publisher, PublisherPool, RepeatFilter,
    Subscription,
)

pytestmark = pytest.mark.skipif(
    not shutil.which("mosquitto"), reason="needs mosquitto"
)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def publish(settings, *args, **kwargs):
    publisher = Publisher(settings)
    publisher.start()
    try:
        publisher.publish(*args, **kwargs)
    finally:
        publisher.stop()


class Broker:
    def __init__(self, folder, extra="allow_anonymous true\n"):
        self.port = free_port()
        self.conf = folder / "m.conf"
        self.conf.write_text(
            "listener %d 127.0.0.1\nuser root\n%s" % (self.port, extra))
        self.start()

    def start(self):
        self.proc = subprocess.Popen(
            # pytest shows the output of the broker if a test fails.
            ["mosquitto", "-c", str(self.conf)])
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", self.port), 1).close()
                return
            except OSError:
                time.sleep(0.05)
        raise RuntimeError("broker did not start")

    def stop(self):
        self.proc.terminate()
        self.proc.wait()


@pytest.fixture
def make_broker(tmp_path):
    made = []

    def make(*args):
        made.append(Broker(tmp_path, *args))
        return made[-1]
    yield make
    for b in made:
        b.stop()


@pytest.fixture
def subscribe():
    subs = []

    def make(settings, topic, **kw):
        messages, status = queue.Queue(), queue.Queue()
        sub = Subscription(
            settings, topic, lambda *a: messages.put(a),
            lambda *a: status.put(a), max_retry=1, **kw)
        subs.append(sub)
        sub.start()
        return messages, status, sub
    yield make
    for s in subs:
        s.stop()


def test_text_binary_and_wildcard(make_broker, subscribe):
    s = BrokerSettings("127.0.0.1", make_broker().port)
    messages, status, _ = subscribe(s, "home/#")
    assert status.get(timeout=5) == (True, "Connected")
    publish(s, "home/a", "Grüße, 1")
    publish(s, "home/b", b"\x00\xff", qos=2)
    assert messages.get(timeout=5) == ("home/a", "Grüße, 1".encode())
    assert messages.get(timeout=5) == ("home/b", b"\x00\xff")


def test_repeat_filter():
    now = [0.0]
    f = RepeatFilter(clock=lambda: now[0])
    assert not f.is_repeat("t", b"x", 5)
    now[0] = 4.9
    assert f.is_repeat("t", b"x", 5)
    assert not f.is_repeat("other", b"x", 5)
    now[0] = 5.0
    assert not f.is_repeat("t", b"x", 5)
    assert not f.is_repeat("t", b"y", 5)
    assert not f.is_repeat("t", b"y", 0)


def test_reconnects_and_reports_once(make_broker, subscribe):
    b = make_broker()
    s = BrokerSettings("127.0.0.1", b.port)
    messages, status, _ = subscribe(s, "t")
    assert status.get(timeout=5)[0]
    b.stop()
    lost = status.get(timeout=5)
    assert not lost[0] and "lost" in lost[1]
    time.sleep(3)   # several failed attempts
    assert [status.get_nowait() for _ in range(status.qsize())] == [
        (False, "Cannot reach the broker")]
    b.start()
    assert status.get(timeout=10) == (True, "Connected")
    publish(s, "t", "back")
    assert messages.get(timeout=5) == ("t", b"back")


def test_starts_before_the_broker(make_broker, subscribe):
    b = make_broker()
    b.stop()
    _, status, _ = subscribe(BrokerSettings("127.0.0.1", b.port), "t")
    assert not status.get(timeout=5)[0]
    b.start()
    assert status.get(timeout=10) == (True, "Connected")


def test_persistent_session_keeps_messages(make_broker, subscribe):
    b = make_broker()
    s = BrokerSettings("127.0.0.1", b.port, client_id="eg1")
    _, status, sub = subscribe(s, "t", persistent=True)
    status.get(timeout=5)
    sub.stop()
    publish(BrokerSettings("127.0.0.1", b.port), "t", "missed", qos=1)
    messages, _, _ = subscribe(s, "t", persistent=True)
    assert messages.get(timeout=5) == ("t", b"missed")


def test_login(make_broker, subscribe, tmp_path):
    pw = tmp_path / "pw"
    subprocess.run(
        ["mosquitto_passwd", "-b", "-c", str(pw), "me", "a,b"], check=True)
    b = make_broker("allow_anonymous false\npassword_file %s\n" % pw)
    good = BrokerSettings("127.0.0.1", b.port, username="me", password="a,b")
    bad = BrokerSettings("127.0.0.1", b.port, username="me", password="secret")
    assert "secret" not in repr(bad)
    _, status, _ = subscribe(bad, "t")
    assert "refused" in status.get(timeout=5)[1]
    time.sleep(2.5)
    assert status.empty()       # no log spam
    with pytest.raises(MqttError, match="refused"):
        publish(bad, "t", "x")
    _, status, _ = subscribe(good, "t")
    assert status.get(timeout=5)[0]
    publish(good, "t", "x", qos=1)


def test_tls(make_broker, tmp_path):
    def cert(name):
        subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-days", "2", "-subj", "/CN=localhost", "-addext",
             "subjectAltName=DNS:localhost,IP:127.0.0.1",
             "-keyout", str(tmp_path / (name + ".key")),
             "-out", str(tmp_path / (name + ".crt"))],
            check=True, capture_output=True)
        return str(tmp_path / (name + ".crt"))
    server, other = cert("server"), cert("other")
    b = make_broker(
        "allow_anonymous true\ncertfile %s\nkeyfile %s\n"
        % (server, server[:-3] + "key"))

    def settings(ca):
        return BrokerSettings("127.0.0.1", b.port, use_tls=True, ca_cert=ca)
    publish(settings(server), "t", "x", qos=1)
    with pytest.raises(MqttError, match="certificate"):
        publish(settings(other), "t", "x")
    with pytest.raises(MqttError, match="CA certificate"):
        publish(settings(str(tmp_path / "missing.crt")), "t", "x")


def test_publish_errors(make_broker):
    with pytest.raises(MqttError, match="Cannot connect"):
        publish(BrokerSettings("127.0.0.1", free_port()), "t", "x")
    s = BrokerSettings("127.0.0.1", make_broker().port)
    with pytest.raises(MqttError, match="Cannot publish"):
        publish(s, "bad/#", "x")


def test_stop_is_quick_while_unreachable(subscribe):
    _, status, sub = subscribe(BrokerSettings("127.0.0.1", free_port()), "t")
    status.get(timeout=5)
    start = time.monotonic()
    sub.stop()
    assert time.monotonic() - start < 3


def test_publisher_keeps_one_connection(make_broker, subscribe):
    b = make_broker()
    s = BrokerSettings("127.0.0.1", b.port, client_id="same")
    messages, status, _ = subscribe(s, "t")
    assert status.get(timeout=5)[0]
    pool = PublisherPool()
    for i in range(20):
        # Every action has its own id; one is even that of the subscription.
        other = BrokerSettings(
            "127.0.0.1", b.port, client_id="same" if i % 2 else str(i))
        pool.publish(other, "t", str(i))
    assert [messages.get(timeout=5)[1] for _ in range(20)] == [
        str(i).encode() for i in range(20)]
    assert len(pool._publishers) == 1
    assert status.empty()       # the subscription was never thrown out
    pool.stop()


def test_publisher_recovers(make_broker, subscribe):
    b = make_broker()
    s = BrokerSettings("127.0.0.1", b.port)
    p = Publisher(s, max_retry=1)
    p.start()
    p.publish("t", "x")
    b.stop()
    end = time.monotonic() + 5
    while True:
        try:
            p.publish("t", "x")
        except MqttError as err:
            if "Cannot connect" in str(err):
                break
        assert time.monotonic() < end
        time.sleep(0.05)
    start = time.monotonic()
    with pytest.raises(MqttError):
        p.publish("t", "x")
    assert time.monotonic() - start < 0.5   # does not hold up the macros
    b.start()
    end = time.monotonic() + 10
    while True:
        try:
            p.publish("t", "x", qos=1)
            break
        except MqttError:
            assert time.monotonic() < end
            time.sleep(0.05)
    p.stop()


def test_no_buffer_space_is_reported(monkeypatch):
    p = Publisher(BrokerSettings("127.0.0.1", 1))

    def fail():
        raise OSError(10055, "no buffer space")
    monkeypatch.setattr(p._client, "loop_start", fail)
    with pytest.raises(MqttError, match="buffer space"):
        p.start()


def test_refused_picture_does_not_disturb_sensors(make_broker, subscribe):
    s = BrokerSettings("127.0.0.1", make_broker(
        "allow_anonymous true\nmax_packet_size 1000000\n").port)
    messages, status, _ = subscribe(s, "t/#")
    assert status.get(timeout=5) == (True, "Connected")
    reports = queue.Queue()
    pool = PublisherPool(reports.put)
    try:
        for i in range(3):
            pool.publish(s, "t/sensor", "a%d" % i)
            try:
                pool.publish(s, "t/picture", b"x" * 2400000)
            except MqttError:
                pass  # depends on how much Windows or Linux buffers
            pool.publish(s, "t/sensor", "b%d" % i)
        pool.publish(s, "t/picture", b"x" * 500000)
        got = [messages.get(timeout=5) for _ in range(7)]
        assert [m[1] for m in got[:6]] == [
            b"a0", b"b0", b"a1", b"b1", b"a2", b"b2"]
        assert len(got[6][1]) == 500000
        assert "2.4 MB" in reports.get(timeout=5)
        assert reports.empty()
    finally:
        pool.stop()
