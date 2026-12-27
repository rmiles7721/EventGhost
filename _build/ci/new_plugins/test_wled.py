import asyncio, copy, json, threading, time
import pytest
from aiohttp import web
import WLED as w
from WLED.light import Light, CleanAddress, Changes

class Fake:
    """Imitates a light, following wled00/ws.cpp and wled00/json.cpp."""
    def __init__(self):
        self.state = {"on": False, "bri": 100, "ps": -1, "mainseg": 0, "seg": [{"id": 0, "fx": 0}]}
        self.pmt, self.presets = 1, {"0": {}, "1": {"n": "Movie"}, "2": {"n": "Party"}}
        self.posts, self.socks, self.mute, self.error = [], [], False, None
        self.loop = asyncio.new_event_loop(); ready = threading.Event()
        def run():
            asyncio.set_event_loop(self.loop)
            app = web.Application()
            app.add_routes([web.get("/ws", self.ws), web.post("/json/state", self.post),
                web.get("/json/state", lambda r: self.js(self.state)), web.get("/json/eff", lambda r: self.js(["Solid", "RSVD", "Rainbow"])),
                web.get("/json/pal", lambda r: self.js(["Default", "Lava"])), web.get("/presets.json", lambda r: self.js(self.presets))])
            async def go():
                r = web.AppRunner(app); await r.setup(); s = web.TCPSite(r, "127.0.0.1", 0); await s.start()
                self.port = s._server.sockets[0].getsockname()[1]; ready.set()
            self.loop.run_until_complete(go()); self.loop.run_forever()
        threading.Thread(target=run, daemon=True).start(); ready.wait(5)
        self.addr = "127.0.0.1:%d" % self.port
    async def js(self, x): return web.json_response(x)
    def full(self): return json.dumps({"state": self.state, "info": {"fs": {"pmt": self.pmt}}})
    async def ws(self, r):
        s = web.WebSocketResponse(); await s.prepare(r); self.socks.append(s); await s.send_str(self.full())
        async for m in s:
            if m.data.startswith("p") and not self.mute: await s.send_str("pong")
        return s
    async def post(self, r):
        c = await r.json(); self.posts.append(c)
        if self.error: return web.json_response({"error": self.error}, status=400)
        s = self.state
        if "on" in c: s["on"] = (not s["on"]) if c["on"] == "t" else c["on"]
        if isinstance(c.get("bri"), str): s["bri"] = max(0, min(255, s["bri"] + int(c["bri"][1:])))
        elif "bri" in c: s["bri"] = c["bri"]
        if "ps" in c: s["ps"] = c["ps"]
        s["seg"][0].update(c.get("seg", {}))
        await self.push(); return web.json_response({"success": True})
    async def push(self):
        for s in self.socks:
            if not s.closed: await s.send_str(self.full())
    def do(self, coro): return asyncio.run_coroutine_threadsafe(coro, self.loop).result(5)

def wait(f, t=5):
    end = time.time() + t
    while time.time() < end:
        if f(): return
        time.sleep(.01)
    raise AssertionError("timeout")

@pytest.fixture
def two():
    a, b = Fake(), Fake()
    p = w.WLED(); p.events, p.errors = [], []
    p.__start__("Desk = http://%s/\n\nShelf=%s" % (a.addr, b.addr))
    wait(lambda: {("Desk.Connected", None), ("Shelf.Connected", None)} <= set(p.events) and all(l.presets for l in p.lights.values()))
    p.events.clear()
    yield p, a, b
    p.__stop__()

def test_parsing():
    assert w.ParseLights("A = 1.2.3.4\n B=x:80 ") == {"A": "1.2.3.4", "B": "x:80"}
    for bad in ("A", "= x", "A=1\na=2"):
        with pytest.raises(ValueError): w.ParseLights(bad)
    assert CleanAddress(" http://wled.local/json ") == "wled.local"

def test_actions_and_events(two):
    p, a, b = two
    w.TurnOn()("desk"); wait(lambda: ("Desk.On", None) in p.events)
    assert b.posts == []
    w.Toggle()(""); wait(lambda: ("Desk.Off", None) in p.events and ("Shelf.On", None) in p.events)
    w.SetBrightness()("Desk", 40); wait(lambda: ("Desk.Brightness", 40) in p.events)
    assert a.posts[-1] == {"on": True, "bri": 102}
    w.SetBrightness()("Desk", 0); assert a.posts[-1] == {"on": False}
    w.ChangeBrightness()("Desk", -10); assert a.posts[-1] == {"bri": "~-26"}
    w.ChangeBrightness()("Desk", 10); assert a.posts[-1] == {"bri": "~26"}
    w.SetColour()("Desk", (1, 2, 3, 255)); assert a.posts[-1]["seg"]["col"] == [[1, 2, 3]]
    w.SetEffect()("Desk", "rainbow", "Lava", 100, 0)
    assert a.posts[-1]["seg"] == {"fx": 2, "sx": 255, "ix": 0, "pal": 1}
    wait(lambda: ("Desk.Effect.Rainbow", 2) in p.events)
    w.RunPreset()("Desk", "movie"); wait(lambda: ("Desk.Preset.Movie", 1) in p.events)
    w.Nightlight()("Desk", 10, 0); assert a.posts[-1]["nl"] == {"on": True, "dur": 10, "mode": 1, "tbri": 0}
    w.SendCommand()("Desk", '{"np": true}'); assert a.posts[-1] == {"np": True}
    assert w.GetState()("Desk")["ps"] == 1 and set(w.GetState()("")) == {"Desk", "Shelf"}
    assert p.Names("effects") == ["Rainbow", "Solid"]
    assert p.errors == []

def test_errors(two):
    p, a, b = two
    for call in (lambda: w.TurnOn()("Nope"), lambda: w.SetEffect()("Desk", "zzz"), lambda: w.RunPreset()("Desk", "zzz"), lambda: w.SendCommand()("Desk", "[1]")):
        with pytest.raises(Exception, match="no|JSON"): call()
    a.error = 9
    with pytest.raises(Exception, match="Desk"): w.TurnOn()("")   # the other light still switches
    assert b.state["on"]

def test_new_preset_is_noticed(two):
    p, a, b = two
    a.presets["3"] = {"n": "New"}; a.pmt = 2; a.do(a.push())
    wait(lambda: 3 in p.lights["Desk"].presets); w.RunPreset()("Desk", "New"); assert a.posts[-1] == {"ps": 3}

def test_reconnect_reports_change(two, monkeypatch):
    p, a, b = two
    monkeypatch.setattr(Light, "RETRY_DELAYS", (.05,))
    a.state["on"] = True; a.do(a.socks[-1].close())
    wait(lambda: ("Desk.On", None) in p.events)
    assert [e[0] for e in p.events] == ["Desk.Disconnected", "Desk.Connected", "Desk.On"]

def test_silence(monkeypatch):
    monkeypatch.setattr(Light, "IDLE_TIMEOUT", .2); f = Fake(); out = []
    l = Light("x", f.addr, onDisconnect=lambda l, r: out.append(r)); l.Start(); wait(lambda: l.connected)
    time.sleep(.7); assert out == []
    f.mute = True; wait(lambda: out); assert "stopped answering" in out[0]; l.RequestStop(); l.Join(2)

def test_offline_reported_once_and_stop_quick(monkeypatch):
    monkeypatch.setattr(Light, "RETRY_DELAYS", (.05,))
    p = w.WLED(); p.events, p.errors = [], []; p.__start__("A = 127.0.0.1:1"); wait(lambda: p.errors); time.sleep(.4)
    assert len(p.errors) == 1
    with pytest.raises(Exception, match="A: "): w.TurnOn()("A")
    t = time.time(); p.__stop__(); assert time.time() - t < 1.5
