import base64, json, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit
import pytest
import Homeseer as h
from Homeseer.client import BaseUrl, Client, PlainText

def dev(ref, name, loc, value, status, assoc=()):
    return {"ref": ref, "name": name, "location": loc, "location2": "", "value": value, "status": status,
            "last_change": "/Date(1)/", "relationship": 4, "associated_devices": list(assoc)}
def pair(label, use, value): return {"Label": label, "ControlUse": use, "ControlValue": value}

class Fake:
    """Answers in the format shown in HomeSeer's documentation."""
    def __init__(self):
        self.devs = {d["ref"]: d for d in (dev(1, "Lamp", "Kitchen", 0, "Off", [2, 3]), dev(2, "Battery", "Kitchen", 90, "90%"),
            dev(3, "Dimmer", "Kitchen", 0, "Off"), dev(4, "Lamp", "Office", 255, "On"), dev(5, "Temp", "Office", 20.5, "<b>20.5&deg;</b> C"))}
        self.ctl = {3: [pair("On Last Level", 4, 255), pair("On", 1, 99), pair("Off", 2, 0), pair("Dim (value)%", 3, 1)],
                    4: [pair("On", 0, 255), pair("Off", 0, 0)]}
        self.changes, self.log, self.down, self.auth = {}, [], False, None
        fake = self
        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def do_GET(self):
                if fake.down: self.send_error(503); return
                fake.auth = self.headers.get("Authorization")
                q = {k: v[0] for k, v in parse_qs(urlsplit(self.path).query).items()}
                body = fake.answer(q).encode("utf-8"); self.send_response(200); self.end_headers(); self.wfile.write(body)
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), H); self.addr = "127.0.0.1:%d" % self.srv.server_port
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
    def set(self, ref, value, status, when="/Date(2)/"):
        self.devs[ref].update(value=value, status=status, last_change=when)
        for c in self.changes.values(): c.add(ref)
    def answer(self, q):
        r = q.pop("request")
        if r == "getdeviceschanged":
            refs = sorted(self.changes.get(q["devicechangeid"], ())); self.changes[q["devicechangeid"]] = set()
            return json.dumps({"refs": refs})
        if r == "getstatus":
            refs = [int(x) for x in q["ref"].split(",")] if "ref" in q else list(self.devs)
            return json.dumps({"Name": "HomeSeer Devices", "Version": "1.0", "Devices": [self.devs[x] for x in refs if x in self.devs]})
        self.log.append((r, q))
        if r == "getcontrol2": self.log.pop(); return json.dumps({"ref": int(q["ref"]), "ControlPairs": self.ctl.get(int(q["ref"]), [])})
        if r == "getevents": self.log.pop(); return json.dumps({"Name": "", "Version": "1.0", "Events": [{"Group": "Lighting", "Name": "Lights Off"}]})
        if r == "controldevicebyvalue": self.set(int(q["ref"]), float(q["value"]), "On" if float(q["value"]) else "Off", str(time.time())); return "{}"
        if r == "controldevicebylabel" and q["label"] == "zzz": return "error"
        return "ok"

def wait(f, t=5):
    end = time.time() + t
    while time.time() < end:
        if f(): return
        time.sleep(.01)
    raise AssertionError("timeout")

@pytest.fixture
def hs():
    f = Fake(); p = h.HomeseerPlugin(); p.events, p.errors = [], []
    p.__start__(f.addr, "me", "pw", "kitchen.*, 5", False, .2); wait(lambda: ("Connected", None) in p.events); p.events.clear()
    yield p, f
    p.__stop__(); f.srv.shutdown()

def test_helpers():
    assert BaseUrl("localhost") == "http://localhost" and BaseUrl(" https://h:8/ ") == "https://h:8"
    for bad in ("", "ftp://x", "a b", "h/x"):
        with pytest.raises(ValueError): BaseUrl(bad)
    assert PlainText("<b>20.5&deg;</b> C") == "20.5° C"

def test_events(hs):
    p, f = hs
    f.set(3, 50, "Dim 50%"); f.set(4, 0, "Off"); f.set(5, 21, "21 C"); wait(lambda: len(p.events) == 2)
    assert [e[0] for e in p.events] == ["Device.Kitchen.Dimmer.Dim 50%", "Device.Office.Temp.21 C"]
    assert p.events[0][1] == {"ref": 3, "name": "Dimmer", "location": "Kitchen", "location2": "", "value": 50, "status": "Dim 50%", "old_value": 0, "old_status": "Off"}
    f.set(3, 50, "Dim 50%", "/Date(3)/"); time.sleep(.5); assert len(p.events) == 2
    p.repeats = True; f.set(3, 50, "Dim 50%", "/Date(4)/"); wait(lambda: len(p.events) == 3)
    assert f.auth == "Basic " + base64.b64encode(b"me:pw").decode()

def test_switch(hs):
    p, f = hs
    h.OnCommand()("Kitchen.Lamp"); assert f.log[-1] == ("controldevicebyvalue", {"ref": "3", "value": "99"})   # found the feature, not the battery
    h.OnOffCommand()("1 (Kitchen.Lamp)"); assert f.log[-1][1]["value"] == "0"
    h.OnOffCommand()("1"); assert f.log[-1][1]["value"] == "99"
    h.OffCommand()("office.lamp"); assert f.log[-1][1] == {"ref": "4", "value": "0"}   # found by label
    for bad, msg in (("Lamp", "several"), ("Nope", "named"), ("77", "number"), ("A1", "named"), ("5", "no On")):
        with pytest.raises(Exception, match=msg): h.OnCommand()(bad)

def test_other_actions(hs):
    p, f = hs
    h.SetValue()("Dimmer", "{40+2}"); assert f.log[-1] == ("controldevicebyvalue", {"ref": "3", "value": "42"})
    with pytest.raises(Exception, match="number"): h.SetValue()("3", "x")
    assert h.GetValue()("Dimmer") == 42 and h.GetValue()("5", True) == "20.5° C"
    h.PressControl()("3", "On Last Level"); assert f.log[-1][1]["label"] == "On Last Level"
    with pytest.raises(Exception, match="refused"): h.PressControl()("3", "zzz")
    assert p.client.GetLabels(3)[1] == "On"
    h.RunEvent()("lighting", "lights off"); assert f.log[-1] == ("runevent", {"group": "lighting", "name": "lights off"})
    with pytest.raises(Exception, match="no event"): h.RunEvent()("lighting", "zzz")
    h.Speak()("a & b"); assert f.log[-1] == ("speak", {"phrase": "a & b"})
    h.Speak()("x", "H:A"); assert f.log[-1][1]["host"] == "H:A"

def test_reconnect(hs, monkeypatch):
    p, f = hs
    monkeypatch.setattr(Client, "RETRY_DELAYS", (.05,))
    f.down = True; wait(lambda: ("Disconnected", None) in p.events); f.set(3, 9, "Dim 9%"); f.down = False
    wait(lambda: len(p.events) == 3); assert [e[0] for e in p.events] == ["Disconnected", "Connected", "Device.Kitchen.Dimmer.Dim 9%"]

def test_offline(monkeypatch):
    monkeypatch.setattr(Client, "RETRY_DELAYS", (.05,))
    p = h.HomeseerPlugin(); p.events, p.errors = [], []; p.__start__("127.0.0.1:1", "default", "default")
    wait(lambda: p.errors); time.sleep(.3); assert len(p.errors) == 1
    with pytest.raises(Exception, match="Not connected"): h.OnCommand()("Lamp")
    t = time.time(); p.__stop__(); assert time.time() - t < 1.5
    with pytest.raises(Exception, match="not started"): h.OnCommand()("1")
