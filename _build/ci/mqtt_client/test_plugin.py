"""Runs the plugin with a stand-in for eg, wxPython 4 and a real broker."""
import importlib
import importlib.util
import os
import queue
import shutil
import sys
import time
import types

import wx
import pytest

from test_mqtt_connection import Broker, make_broker, subscribe  # noqa: F401

HERE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "plugins"))
app = wx.App()
needs_broker = pytest.mark.skipif(
    not shutil.which("mosquitto"), reason="needs mosquitto"
)


class Row:
    def __init__(self, frame):
        self.okButton = wx.Button(frame, -1, "OK")


class Panel(wx.Panel):
    results = []
    edit = None

    def __init__(self, executable=None, resizable=True):
        self.frame = wx.Frame(None)
        wx.Panel.__init__(self, self.frame)
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.dialog = types.SimpleNamespace(buttonRow=Row(self.frame))
        self.asked = False

    def SpinIntCtrl(self, value, **kwargs):
        return sys.modules["eg"].SpinIntCtrl(self, -1, value, **kwargs)

    def SpinNumCtrl(self, value, **kwargs):
        return sys.modules["eg"].SpinNumCtrl(self, -1, value, **kwargs)

    def Affirmed(self):
        if self.asked:
            self.frame.Destroy()
            return False
        self.asked = True
        self.SetSizerAndFit(self.sizer)
        if Panel.edit:
            Panel.edit(self)
        button = self.dialog.buttonRow.okButton
        button.ProcessEvent(wx.CommandEvent(wx.EVT_BUTTON.typeId, button.Id))
        return True

    def SetResult(self, *args):
        Panel.results.append(args)


class Locale:
    def GetInfo(self, kind):
        return "," if kind == wx.LOCALE_THOUSANDS_SEP else "."


def add_real_controls(eg):
    """Load EventGhost's own controls, which check the values they get."""
    eg.app = types.SimpleNamespace(locale=Locale())
    icons = types.ModuleType("eg.Icons")
    icons.GetInternalBitmap = lambda name: wx.Bitmap(16, 16)
    sys.modules["eg.Icons"] = icons
    for name in ("SpinNumCtrl", "SpinIntCtrl", "FileBrowseButton"):
        path = os.path.join(HERE, "..", "eg", "Classes", name + ".py")
        spec = importlib.util.spec_from_file_location("real_" + name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        setattr(eg, name, getattr(module, name))


class PluginClass:
    def AddAction(self, action):
        a = action()
        a.plugin = self
        self.__dict__.setdefault("actions", {})[action.__name__] = a


@pytest.fixture
def plugin():
    eg = types.ModuleType("eg")
    eg.events, eg.errors = queue.Queue(), []
    eg.RegisterPlugin = lambda **kw: None
    eg.PluginClass, eg.ActionClass = PluginClass, object
    eg.ConfigPanel = Panel
    eg.PrintError = eg.errors.append
    eg.ParseString = lambda s: s
    eg.configDir = HERE
    eg.text = types.SimpleNamespace(
        General=types.SimpleNamespace(browse="Browse"))
    eg.TriggerEvent = lambda suffix, payload=None, prefix="Main": \
        eg.events.put((prefix, suffix, payload))
    pkg = types.ModuleType("plugins_under_test")
    pkg.__path__ = [HERE]
    sys.modules.update({"eg": eg, "plugins_under_test": pkg})
    add_real_controls(eg)
    sys.modules.pop("plugins_under_test.MQTT Client", None)
    mod = importlib.import_module("plugins_under_test.MQTT Client")
    p = mod.MQTTthreads()
    p.mod, p.eg = mod, eg
    Panel.results, Panel.edit = [], None
    p.__start__()
    yield p
    p.__stop__()


def old_args(port, topic, trigger=False, name="sub"):
    """The 15 arguments that version 1.2.3 saved."""
    return (name, "127.0.0.1", port, topic, trigger, "c" + name, False, False,
            "username", "password", False, "", "", "", "TLSv1.2")


def pub(p, port, topic, message):
    assert p.actions["publishMQTT"](
        "pub", "127.0.0.1", port, topic, message, 1, False, "cpub", False,
        "username", "password", False, "", "", "", "TLSv1.2") is True


def wait_connected(p, name="sub"):
    end = time.time() + 5
    while p.subscribers[name].status != "Connected":
        assert time.time() < end, p.eg.errors
        time.sleep(0.02)


@needs_broker
def test_saved_v1_settings_and_events(plugin, make_broker, tmp_path):
    port = make_broker().port
    plugin.actions["MQTTclient"](*old_args(port, "home/#", True))
    wait_connected(plugin)
    get = lambda: plugin.eg.events.get(timeout=5)
    pub(plugin, port, "home/a", "Grüße")
    pub(plugin, port, "home/a", "Grüße")      # repeat: ignored as in 1.2.3
    pub(plugin, port, "home/b", "x")
    assert get() == ("MQTT", "home/a.Grüße", "Grüße")
    assert get() == ("MQTT", "home/b.x", "x")
    f = tmp_path / "f.bin"
    f.write_bytes(b"\xff\x00")
    a = ("pub", "127.0.0.1", port, "home/f", str(f)) + (
        0, False, "cpub", False, "", "", False, "", "", "", "TLSv1.2")
    assert plugin.actions["publishBinaryMQTT"](*a) is True
    assert get() == ("MQTT", "home/f", b"\xff\x00")


@needs_broker
def test_plus_wildcard_triggers(plugin, make_broker):
    port = make_broker().port
    plugin.actions["MQTTclient"](*old_args(port, "+/state"))
    wait_connected(plugin)
    pub(plugin, port, "lamp/state", "on")
    assert plugin.eg.events.get(timeout=5) == ("MQTT", "lamp/state", "on")


def test_domoticz(plugin):
    parse = plugin.mod.ParseDomoticz
    msg = ('{"Battery":255,"RSSI":12,"dtype":"Light","id":"1","idx":7,'
           '"name":"Lamp","nvalue":1,"stype":"AC","svalue1":"0",'
           '"switchType":"On/Off","unit":1,"extra":true}')
    assert parse(msg)[0] == "/Light/7/1"
    assert parse("hello") is None and parse("[1]") is None


def test_errors_are_shown(plugin):
    a = old_args(1, "t")
    assert plugin.actions["publishMQTT"](
        "pub", "127.0.0.1", 1, "t", "m", *(0, False) + a[5:6] + a[7:]) is False
    assert "Cannot connect" in plugin.eg.errors[-1]
    plugin.actions["MQTTclient"](*a[:10] + (True, "missing.crt") + a[12:])
    assert "CA certificate" in plugin.eg.errors[-1]


def test_dialogs_keep_saved_settings(plugin):
    a = old_args(1, "home/#")
    plugin.actions["MQTTclient"].Configure(*a)
    assert Panel.results.pop() == a + (None,)
    assert list(plugin.subscribers) == ["sub"]
    plugin.actions["MQTTclient"].Configure(*a + (3600.0,))
    assert Panel.results.pop() == a + (3600.0,)
    for name, body in (("publishMQTT", "msg"), ("publishBinaryMQTT", "f.bin")):
        b = ("pub", "h", 1883, "t", body, 2, True, "cid", True, "me", "a,b",
             True, "ca", "crt", "key", "TLSv1.1")
        plugin.actions[name].Configure(*b)
        assert Panel.results.pop() == b


def test_new_subscription_dialog(plugin):
    plugin.actions["MQTTclient"].Configure()
    r = Panel.results.pop()
    assert r[5].isdigit() and r[15] == 0.0
    plugin.Configure()
    assert Panel.results.pop() == ()


@needs_broker
def test_abort_and_restart(plugin, make_broker):
    port = make_broker().port
    plugin.actions["MQTTclient"](*old_args(port, "t"))
    wait_connected(plugin)
    plugin.AbortAll()
    assert not plugin.subscribers
    plugin.RestartAll()
    wait_connected(plugin)
