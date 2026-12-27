import json, threading, time
import pytest
from websockets.sync.server import serve
import HomeAssistant as ha
from HomeAssistant.client import Client, WebSocketUrl

STATES = [{"entity_id": "light.kitchen", "state": "off", "attributes": {"brightness": 5}}]

class Fake:
    def __init__(self):
        self.got, self.conns, self.subs, self.mute = [], [], {}, False
        self.srv = serve(self.handle, "127.0.0.1", 0)
        self.port = self.srv.socket.getsockname()[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
    def handle(self, ws):
        ws.send(json.dumps({"type": "auth_required"}))
        if json.loads(ws.recv())["access_token"] != "good":
            ws.send(json.dumps({"type": "auth_invalid", "message": "bad token"})); return
        ws.send(json.dumps({"type": "auth_ok"}))
        self.conns.append(ws)
        for raw in ws:
            m = json.loads(raw); self.got.append(m)
            if self.mute: continue
            r = {"id": m["id"], "type": "result", "success": True, "result": None}
            t = m["type"]
            if t == "subscribe_events": self.subs[m["event_type"]] = m["id"]
            if t == "get_states":
                self.event("state_changed", change("light.kitchen", "off", "on")); r["result"] = STATES
            if t == "ping": r = {"id": m["id"], "type": "pong"}
            if t == "call_service":
                if m["service"] == "bad": r = {**r, "success": False, "error": {"message": "nope"}}
                else: r["result"] = {"response": {"x": 1}}
            ws.send(json.dumps(r))
    def event(self, kind, data):
        self.conns[-1].send(json.dumps({"id": self.subs[kind], "type": "event", "event": {"event_type": kind, "data": data}}))

def change(e, a, b, attrs=None):
    return {"entity_id": e, "old_state": {"entity_id": e, "state": a, "attributes": {}},
            "new_state": {"entity_id": e, "state": b, "attributes": attrs or {}}}

def wait(f, t=5):
    end = time.time() + t
    while time.time() < end:
        if f(): return
        time.sleep(.01)
    raise AssertionError("timeout")

@pytest.fixture
def fake(): 
    f = Fake(); yield f; f.srv.shutdown()

@pytest.fixture
def plugin(fake):
    p = ha.HomeAssistant(); p.events, p.errors = [], []
    p.__start__("127.0.0.1:%d" % fake.port, "good", True, "light.*", False, "zha_event")
    wait(lambda: ("Connected", None) in p.events)
    yield p
    p.__stop__()

@pytest.mark.parametrize("a,b", [("h:8123", "ws://h:8123/api/websocket"), ("https://x.y/", "wss://x.y/api/websocket"),
    ("http://h/ha", "ws://h/ha/api/websocket"), ("http://[::1]:8123", "ws://[::1]:8123/api/websocket")])
def test_url(a, b): assert WebSocketUrl(a) == b
@pytest.mark.parametrize("a", ["", "ftp://x"])
def test_bad_url(a):
    with pytest.raises(ValueError): WebSocketUrl(a)

def test_events(fake, plugin):
    # the change sent before the get_states answer is not lost
    assert plugin.client.states["light.kitchen"]["state"] == "on"
    plugin.events.clear()
    fake.event("state_changed", change("switch.a", "off", "on"))      # not watched
    fake.event("state_changed", change("light.a", "on", "on", {"b": 1}))  # attribute only
    fake.event("state_changed", change("light.a", "on", "off"))
    fake.event("zha_event", {"k": 1})
    wait(lambda: len(plugin.events) == 2)
    assert plugin.events[0][0] == "State.light.a.off" and plugin.events[0][1]["old_state"] == "on"
    assert plugin.events[1] == ("Event.zha_event", {"k": 1})

def test_actions(fake, plugin):
    ha.TurnOn()("light.a, light.b")
    wait(lambda: fake.got[-1]["type"] == "call_service")
    assert fake.got[-1]["target"] == {"entity_id": ["light.a", "light.b"]}
    assert ha.CallService()("light.turn_on", "light.{eg.globals.result}", '{"a": "{eg.globals.result}", "b": [1]}', True) == {"x": 1}
    assert fake.got[-1]["service_data"] == {"a": "42", "b": [1]} and fake.got[-1]["target"]["entity_id"] == ["light.42"]
    ha.CallService()("light.bad")
    wait(lambda: plugin.errors == ["light.bad: nope"])
    with pytest.raises(Exception, match="nope"): ha.CallService()("light.bad", "", "", True)
    with pytest.raises(Exception, match="JSON"): ha.CallService()("light.x", "", "{a}")
    with pytest.raises(Exception, match="domain"): ha.CallService()("light")
    assert ha.GetState()("light.kitchen") == "on"
    with pytest.raises(Exception, match="no entity"): ha.GetState()("light.zzz")
    with pytest.raises(Exception, match="no attribute"): ha.GetState()("light.kitchen", "zzz")
    ha.FireEvent()("evt", '{"a": 1}')
    assert fake.got[-1]["event_data"] == {"a": 1}

def test_reconnect(fake, plugin, monkeypatch):
    monkeypatch.setattr(Client, "RETRY_DELAYS", (.05,))
    fake.conns[-1].close()
    wait(lambda: [e[0] for e in plugin.events].count("Connected") == 2)
    assert "Disconnected" in [e[0] for e in plugin.events]

def test_silence_detected(fake, monkeypatch):
    monkeypatch.setattr(Client, "IDLE_TIMEOUT", .2); monkeypatch.setattr(Client, "RETRY_DELAYS", (9,))
    out = []
    c = Client("127.0.0.1:%d" % fake.port, "good", onDisconnect=out.append, onConnect=lambda: out.append("up"))
    c.Start(); wait(lambda: out == ["up"]); time.sleep(.7); assert out == ["up"]  # pings answered
    fake.mute = True; wait(lambda: len(out) == 2); assert "stopped answering" in out[1]; c.Stop()

def test_bad_token(fake):
    p = ha.HomeAssistant(); p.events, p.errors = [], []
    p.__start__("127.0.0.1:%d" % fake.port, "wrong")
    wait(lambda: p.errors); assert "bad token" in p.errors[0]
    p.client._thread.join(2); assert not p.client._thread.is_alive()

def test_stop_is_quick_and_silent(fake, plugin):
    n = len(plugin.events); t = time.time(); th = plugin.client._thread
    plugin.__stop__(); assert time.time() - t < 1.5 and not th.is_alive() and len(plugin.events) == n
    with pytest.raises(Exception, match="not started"): ha.TurnOn()("light.a")
