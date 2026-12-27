import time
import urllib.error
import urllib.request

import eg
import pytest
from websockets.exceptions import ConnectionClosed, InvalidStatus
from websockets.sync.client import connect

import HardwareMonitor as hw
import Chrome as cr
import Join as jn
import Marquee as mq
import SignalRGB as sr
import Tasker as tk
from fake_http import (
    FakeChrome, FakeJoin, FakeLibreHardwareMonitor, FakeMarquee,
    FakeSignalRgb, FakeTaskerPhone,
)
from HardwareMonitor.sensors import ParseAlarms
from Marquee.settings import ChangeSetting, GetSetting, MarqueeError
from SignalRGB.api import SignalRgbError


def wait(function, timeout=5):
    end = time.time() + timeout
    while time.time() < end:
        if function():
            return
        time.sleep(.01)
    raise AssertionError("timeout")


def start(cls, *args):
    plugin = cls()
    plugin.events, plugin.errors = [], []
    plugin.__start__(*args)
    return plugin


def fails(match):
    return pytest.raises(eg.Exception, match=match)


# ---- Tasker

def post(plugin, path, body, password="pw"):
    request = urllib.request.Request(
        "http://127.0.0.1:%d/%s" % (plugin.server.port, path), body.encode(),
        {"Password": password}, method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=5) as answer:
            return answer.status
    except urllib.error.HTTPError as exc:
        exc.close()
        return exc.code


def test_tasker():
    phone = FakeTaskerPhone()
    plugin = start(tk.Tasker, "Pixel = " + phone.address, "pw", True, 0)
    assert tk.SendEvent()("", "Hello", '{"a": 1}') == {"battery": 80}
    assert phone.log[-1] == ("POST", "/eventghost", {}, {"event": "Hello", "payload": {"a": 1}, "password": "pw"})
    tk.SendEvent()("pixel", "Hello", "{eg.globals.result}!")
    assert phone.log[-1][3]["payload"] == "42!"
    with fails("no phone"):
        tk.SendEvent()("zzz", "x")
    assert post(plugin, "Door/Bell%20Two", '{"x": 1}') == 200
    assert post(plugin, "Plain", "text") == 200
    assert plugin.events == [("Door.Bell Two", {"x": 1}), ("Plain", "text")]
    assert post(plugin, "Bad", "", "wrong") == 403 and post(plugin, "", "") == 400
    assert len(plugin.events) == 2
    plugin.__stop__()
    phone.Close()
    with fails("not started"):
        tk.SendEvent()("", "x")


def test_tasker_settings():
    for bad in ("A", "A = 1.2.3.4", "A = :5", "A = b:99999", "A=b:1\na=c:2"):
        with pytest.raises(ValueError):
            tk.ParsePhones(bad)
    plugin = start(tk.Tasker, "A = 127.0.0.1:1", "", True, 0)
    assert plugin.server is None and "password" in plugin.errors[0]
    with fails("no connection"):
        tk.SendEvent()("", "x")


# ---- Join

def test_join():
    fake = FakeJoin()
    plugin = jn.Join()
    plugin.events, plugin.errors = [], []
    plugin.client = jn.Client("key")
    plugin.client.baseUrl = fake.url
    jn.Notify()("pixel", "T", "{eg.globals.result} & more")
    assert fake.log[-1][2] == {"title": "T", "text": "42 & more", "deviceId": "p1", "apikey": "key"}
    jn.Ring()("group.all")
    assert fake.log[-1][2] == {"find": "true", "deviceId": "group.all", "apikey": "key"}
    jn.Media()("t1", "next", "Spotify")
    assert fake.log[-1][2]["next"] == "true" and fake.log[-1][2]["mediaApp"] == "Spotify"
    jn.SetVolume()("Pixel", "ringVolume", "3")
    assert fake.log[-1][2]["ringVolume"] == "3"
    with fails("number"):
        jn.SetVolume()("Pixel", "ringVolume", "x")
    with fails("no device"):
        jn.Ring()("Nope")
    with fails("No devices"):
        jn.SendCommand()("Pixel", "fail")
    plugin.client = jn.Client("secret-key")
    plugin.client.baseUrl = fake.url
    with fails("API key"):
        jn.Ring()("Pixel")
    fake.Close()
    with pytest.raises(eg.Exception) as info:
        jn.Ring()("group.all")
    assert "secret-key" not in str(info.value)


# ---- SignalRGB

def test_signalrgb():
    fake = FakeSignalRgb()
    plugin = start(sr.SignalRGB, fake.port, 0.5)
    plugin.api._interval = .05
    wait(lambda: ("Connected", None) in plugin.events)
    plugin.events.clear()
    sr.ApplyEffect()("rain")
    wait(lambda: ("Effect.Rain", None) in plugin.events)
    sr.ApplyPreset()("Neon Shift", "Red")
    assert ("PATCH", "/api/v1/lighting/effects/-A b/1/presets", {}, {"preset": "Red"}) in fake.log
    with fails("no such preset"):
        sr.ApplyPreset()("Rain", "Blue")
    with fails("no effect named"):
        sr.ApplyEffect()("zzz")
    sr.Toggle()()
    wait(lambda: ("Off", None) in plugin.events)
    sr.SetBrightness()(130)
    wait(lambda: ("Brightness", 100) in plugin.events)
    sr.SetLayout()("Desk")
    sr.NextEffect()()
    with fails("no previous"):
        sr.PreviousEffect()()
    assert sr.GetState()()["on"] is False
    with pytest.raises(SignalRgbError, match="Not a lighting"):
        plugin.api.Request("GET", "cooling/fans")
    fake.pro = False
    wait(lambda: ("Disconnected", None) in plugin.events)
    assert len(plugin.errors) == 1 and "Pro" in plugin.errors[0]
    plugin.__stop__()
    fake.Close()


# ---- Hardware Monitor

def test_hardware_monitor():
    fake = FakeLibreHardwareMonitor()
    plugin = start(
        hw.HardwareMonitor, fake.address, "me", "pw",
        "Hot = CPU Package > 85, 80\nSlow = /cpu/0/fan/0 < 500\nOdd = Nope > 1", 1,
    )
    plugin.monitor._interval = .05
    wait(lambda: ("Connected", None) in plugin.events)
    assert hw.GetSensor()("CPU Package") == 40.5
    assert hw.GetSensor()("Test CPU / Fan / Fan #1 [/cpu/0/fan/0]") == 900
    assert hw.GetSensor()("Broken") is None
    with fails("Several"):
        hw.GetSensor()("Same")
    assert hw.GetAll()()[0]["unit"] == "°C"
    for value in (90, 82, 79, 86):
        count = len(fake.log)
        fake.temperature = value
        wait(lambda: len(fake.log) > count + 2)
    assert plugin.events[1:] == [("Hot", 90), ("Hot.Cleared", 79), ("Hot", 86)]
    wait(lambda: plugin.errors)
    assert plugin.errors == ["Odd: There is no sensor named Nope"]
    assert {entry[0] for entry in fake.log} == {"GET"}
    fake.Close()
    wait(lambda: ("Disconnected", None) in plugin.events, 10)
    with fails("no readings"):
        hw.GetSensor()("CPU Package")
    plugin.__stop__()


def test_alarm_lines():
    alarm = ParseAlarms("A b = Fan #1 < 300.5 , 400")[0]
    assert (alarm.name, alarm.sensor, alarm.above, alarm.limit, alarm.reset) == ("A b", "Fan #1", False, 300.5, 400)
    for bad in ("x", "A = b", "A = b > c", "A = b > 80, 90", "A = b < 80, 70"):
        with pytest.raises(ValueError):
            ParseAlarms(bad)


# ---- Marquee

CONFIG = (
    "# mine\r\ntheme: 'It''s me'   # keep\r\nfps: 30\r\n"
    "lconnect: { handover: off }\r\nring: \"#3A7BFF\"\r\n"
)


def test_marquee(tmp_path):
    fake = FakeMarquee()
    (tmp_path / "themes" / "Night").mkdir(parents=True)
    config = tmp_path / "config.yaml"
    config.write_bytes(CONFIG.encode())
    plugin = start(mq.Marquee, fake.port, str(tmp_path))
    mq.ShowValue()("door", "open", 30)
    assert fake.log[-1] == ("POST", "/values", {}, {"custom.door": "open", "ttl": 30})
    mq.ShowValue()("custom.n", "{eg.globals.result}")
    assert fake.log[-1][3] == {"custom.n": 42}
    mq.ShowValue()("n", "nan")
    assert fake.log[-1][3] == {"custom.n": "nan"}
    with fails("too many"):
        mq.ShowValue()("bad", "1")
    with fails("letters"):
        mq.ShowValue()("a b", "1")
    assert mq.GetTheme()() == "It's me" and plugin.config.GetThemes() == ["Night"]
    mq.SetTheme()("Night")
    assert config.read_bytes().decode() == CONFIG.replace("'It''s me'", "Night")
    mq.SetTheme()("Night")
    mq.SetRing()("off")
    mq.SetOrientation()("portrait")
    assert config.read_bytes().decode() == CONFIG.replace("'It''s me'", "Night").replace('"#3A7BFF"', "off") + "orientation: portrait\r\n"
    backups = sorted((tmp_path / "EventGhost backups").iterdir())
    assert len(backups) == 3
    assert CONFIG.encode() in [backup.read_bytes() for backup in backups]
    with fails("colour"):
        mq.SetRing()("blue")
    config.unlink()
    with fails("Cannot read"):
        mq.SetTheme()("Night")
    assert not config.exists()
    plugin.__stop__()
    fake.Close()


@pytest.mark.parametrize("text", [
    "theme: |\n  x\n", "theme: x\ntheme: y\n", "theme: &a x\n",
    "theme:\n  - x\n", "theme: x\n  y\n", "{ fps: 30 }\n", "--- \nfps: 3\n",
])
def test_marquee_leaves_unusual_files_alone(text):
    with pytest.raises(MarqueeError):
        ChangeSetting(text, "theme", "new")


@pytest.mark.parametrize("value", ["Night", "off", "a: b #c", "C:\\x y", "it's", "007"])
def test_marquee_round_trip(value):
    yaml = pytest.importorskip("yaml")
    for text in ("", "fps: 30", "theme:\nfps: 30\n", "theme: old # c\nfps: 30\n", "# theme: no\nx:\n  theme: 1\n"):
        new = ChangeSetting(text, "theme", value)
        assert GetSetting(new, "theme") == value
        before = yaml.safe_load(text) or {}
        assert yaml.safe_load(new) == dict(before, theme=value)


# ---- Chrome

def test_chrome():
    plugin = start(cr.Chrome, 0, "key")
    with fails("not connected"):
        cr.GetTabs()()
    url = "ws://127.0.0.1:%d/" % plugin.bridge.port
    with pytest.raises(InvalidStatus):
        connect(url, origin="https://example.com")
    with connect(url, origin="chrome-extension://x") as ws:
        ws.send('{"key": "wrong"}')
        with pytest.raises(ConnectionClosed):
            ws.recv(timeout=5)
    assert plugin.events == []
    fake = FakeChrome(plugin.bridge.port, "key")
    wait(lambda: len(plugin.events) == 2)
    assert plugin.events == [("Connected", None), ("PageLoaded.example.com", {"title": "x"})]
    assert cr.GetTabs()() == ["list"]
    cr.OpenPage()("example.com", True)
    assert fake.commands[-1]["url"] == "https://example.com" and fake.commands[-1]["reuse"]
    with fails("Not a web address"):
        cr.OpenPage()("file:///c:/x")
    with fails("No tab"):
        cr.CloseTab()("zzz")
    port = plugin.bridge.port
    begin = time.time()
    plugin.__stop__()
    assert time.time() - begin < 2
    again = start(cr.Chrome, port, "key")  # the port is free again
    wait(lambda: again.bridge.connected)
    again.__stop__()
    with fails("create a key"):
        start(cr.Chrome, 0, "")
