"""
Run the Home Assistant, WLED and Homeseer plugins inside a real EventGhost.

    python try_plugins.py OUTPUT_DIR COMMAND [ARGS...]

The devices are simulated on this machine by the Fake classes of the unit
tests. try_plugins_hook.py runs inside EventGhost: it calls every action and
opens every settings window, saves a picture of it and presses OK.
"""
import base64
import json
import os
import pickle
import shutil
import subprocess
import sys
import time
from os.path import abspath, dirname, exists, join
from xml.sax.saxutils import escape, quoteattr

HERE = dirname(abspath(__file__))
sys.path.insert(0, HERE)

import conftest  # noqa: F401, E402  (stand-in for eg, needed by the tests)
import test_ha  # noqa: E402
import test_hs  # noqa: E402
import test_wled  # noqa: E402
from fake_http import (  # noqa: E402
    FakeChrome, FakeJoin, FakeLibreHardwareMonitor, FakeMarquee, FakeSignalRgb,
    FakeTaskerPhone,
)

ACTIONS = """
HomeAssistant.TurnOn('light.kitchen')
HomeAssistant.TurnOff('light.kitchen')
HomeAssistant.Toggle('light.kitchen')
HomeAssistant.CallService('light.turn_on', 'light.kitchen', '{"brightness_pct": 50}', True)
HomeAssistant.GetState('light.kitchen', '')
HomeAssistant.FireEvent('eventghost', '{"a": 1}')
WLED.TurnOn('Desk')
WLED.TurnOff('Desk')
WLED.Toggle('Desk')
WLED.SetBrightness('Desk', 40)
WLED.ChangeBrightness('Desk', -10)
WLED.SetColour('Desk', (1, 2, 3))
WLED.SetEffect('Desk', 'Rainbow', 'Lava', 50, 50)
WLED.RunPreset('Desk', 'Movie')
WLED.Nightlight('Desk', 10, 0)
WLED.GetState('Desk')
WLED.SendCommand('Desk', '{"np": true}')
HomeseerPlugin.OnCommand('Kitchen.Dimmer')
HomeseerPlugin.OffCommand('Kitchen.Dimmer')
HomeseerPlugin.OnOffCommand('Kitchen.Dimmer')
HomeseerPlugin.SetValue('Kitchen.Dimmer', '42')
HomeseerPlugin.PressControl('Kitchen.Dimmer', 'On Last Level')
HomeseerPlugin.GetValue('Kitchen.Dimmer', True)
HomeseerPlugin.RunEvent('Lighting', 'Lights Off')
HomeseerPlugin.Speak('Hello', '')
Tasker.SendEvent('Pixel', 'Hello', '{"a": 1}')
Join.Notify('Pixel', 'Title', 'Text', '')
Join.SendCommand('Pixel', 'command=:=1')
Join.Speak('Pixel', 'Hello', '')
Join.SetClipboard('Pixel', '{eg.WinApi.Clipboard.GetClipboardText()}')
Join.OpenUrl('Pixel', 'https://example.com')
Join.OpenApp('Pixel', 'Maps')
Join.Ring('Pixel')
Join.SendSms('Pixel', '5550100', 'Hello')
Join.Media('Pixel', 'next', '')
Join.SetVolume('Pixel', 'ringVolume', '3')
SignalRGB.ApplyEffect('Rain')
SignalRGB.ApplyPreset('Neon Shift', 'Red')
SignalRGB.NextEffect()
SignalRGB.RandomEffect()
SignalRGB.TurnOff()
SignalRGB.TurnOn()
SignalRGB.Toggle()
SignalRGB.SetBrightness(80)
SignalRGB.SetLayout('Desk')
SignalRGB.GetState()
HardwareMonitor.GetSensor('CPU Package')
HardwareMonitor.GetAll()
Marquee.ShowValue('door', 'open', 30)
Marquee.SetTheme('Night')
Marquee.SetOrientation('portrait')
Marquee.SetRing('#3A7BFF')
Marquee.GetTheme()
Chrome.OpenPage('https://example.com', True)
Chrome.ActivateTab('example')
Chrome.CloseTab('example')
Chrome.ReloadTab('')
Chrome.GoBack('')
Chrome.GoForward('')
Chrome.MuteTab('')
Chrome.PlayPause('')
Chrome.GetTabs()
DeskScapes.ApplyWallpaper('{eg.plugins.DeskScapes.plugin.programs.folder}\\\\a.png')
DeskScapes.RandomWallpaper('{eg.plugins.DeskScapes.plugin.programs.folder}')
DeskScapes.MakePicture('A lake', '', '', '%TEMP%\\\\lake.png', True, False)
DeskScapes.OpenSettings()
""".strip().splitlines()

WANTED_EVENTS = (
    "HomeAssistant.Connected",
    "HomeAssistant.State.light.kitchen.off",
    "WLED.Desk.Connected",
    "WLED.Desk.On",
    "WLED.Desk.Off",
    "WLED.Desk.Brightness",
    "WLED.Desk.Effect.Rainbow",
    "WLED.Desk.Preset.Movie",
    "Homeseer.Connected",
    "Tasker.Doorbell",
    "Chrome.Connected",
    "DeskScapes.PictureFailed",
    "Chrome.PageLoaded.example.com",
    "SignalRGB.Connected",
    "SignalRGB.Effect.Rain",
    "SignalRGB.Off",
    "HardwareMonitor.Connected",
    "HardwareMonitor.CPU hot",
    "Homeseer.Device.Kitchen.Dimmer.On",
    "Homeseer.Device.Kitchen.Dimmer.Off",
)


def WriteTree(path, plugins):
    lines = [
        '<?xml version="1.0" encoding="UTF-8" ?>',
        '<EventGhost Name="Configuration Tree" Version="1392" '
        'Guid="{7AD4EBCE-2775-4417-B088-C62BBFEF3F01}" Time="1209908057.33">',
        '<Autostart Name="Autostart">',
    ]
    for name, identifier, args in plugins:
        data = base64.b64encode(pickle.dumps(args, 2)).decode("ascii")
        lines.append(
            "<Plugin File=%s Identifier=%s>%s</Plugin>"
            % (quoteattr(name), quoteattr(identifier), data)
        )
    lines += [
        "</Autostart>",
        '<Macro Name="Record every event"><Event Name="*" /><Action>',
        "EventGhost.PythonCommand(u'(lambda d: (exec(open(__import__(\"os\")"
        ".environ[\"EG_TRY_HOOK\"]).read(), d), d[\"Record\"](eg)))({})')",
        '</Action></Macro><Macro Name="Actions to try">',
    ]
    lines += ["<Action>%s</Action>" % escape(action) for action in ACTIONS]
    lines.append("</Macro></EventGhost>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def ReadLines(path):
    if not exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def Main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    out = abspath(sys.argv[1])
    os.makedirs(out, exist_ok=True)
    ha, wled, hs = test_ha.Fake(), test_wled.Fake(), test_hs.Fake()
    phone, signalRgb, lhm = (
        FakeTaskerPhone(), FakeSignalRgb(), FakeLibreHardwareMonitor()
    )
    lhm.temperature = 90
    FakeChrome(18765, "key")
    marquee, joinService = FakeMarquee(), FakeJoin()
    marqueeFolder = join(out, "marquee")
    os.makedirs(join(marqueeFolder, "themes", "Night"))
    with open(join(marqueeFolder, "config.yaml"), "w", encoding="utf-8") as f:
        f.write("theme: Day  # keep this\nfps: 30\n")
    # harmless programs that end at once stand in for those of DeskScapes
    deskScapes = join(out, "deskscapes")
    os.makedirs(deskScapes)
    for name in ("DreamTasks.exe", "DeskscapesConfig.exe"):
        shutil.copy(
            join(os.environ["SystemRoot"], "System32", "whoami.exe"),
            join(deskScapes, name),
        )
    open(join(deskScapes, "a.png"), "wb").close()
    tree = join(out, "try_plugins.egtree")
    WriteTree(tree, (
        ("HomeAssistant", "HomeAssistant", (
            "http://127.0.0.1:%d" % ha.port, "good", True, "light.*", False,
            "zha_event",
        )),
        ("WLED", "WLED", ("Desk = " + wled.addr,)),
        ("Homeseer", "HomeseerPlugin", (hs.addr, "me", "pw", "kitchen.*", False, 0.2)),
        ("Tasker", "Tasker", ("Pixel = " + phone.address, "pw", True, 18220)),
        ("Join", "Join", ("",)),
        ("SignalRGB", "SignalRGB", (signalRgb.port, 0.5)),
        ("HardwareMonitor", "HardwareMonitor", (
            lhm.address, "", "", "CPU hot = CPU Package > 85, 80", 1.0,
        )),
        ("Chrome", "Chrome", (18765, "key")),
        ("Marquee", "Marquee", (marquee.port, marqueeFolder)),
        ("DeskScapes", "DeskScapes", (deskScapes,)),
    ))
    records = join(out, "records.jsonl")
    env = dict(
        os.environ, EG_TRY_JOIN=joinService.url, EG_TRY_OUT=out, EG_TRY_RECORDS=records,
        EG_TRY_HOOK=join(HERE, "try_plugins_hook.py"),
        PYTHONIOENCODING="utf-8",
    )
    command = sys.argv[2:] + [
        "-debug", "-configdir", join(out, "config"), "-file", tree,
    ]
    with open(join(out, "eventghost.log"), "wb") as log:
        eg = subprocess.Popen(
            command, stdout=log, stderr=subprocess.STDOUT, env=env
        )
        changed = False
        end = time.time() + 420
        while time.time() < end and eg.poll() is None:
            if not changed and any(
                message.get("service") == "turn_off" for message in ha.got
            ):
                changed = True
                ha.event(
                    "state_changed", test_ha.change("light.kitchen", "on", "off")
                )
            if any("finished" in record for record in ReadLines(records)):
                break
            time.sleep(0.2)
        running = eg.poll() is None
        subprocess.call(["taskkill", "/F", "/T", "/PID", str(eg.pid)])

    lines = ReadLines(records)
    log = [line for line in lines if "log" in line]
    print("::group::EventGhost log")
    for line in log:
        print("ERROR" if line["isError"] else "     ", line["log"])
    print("::endgroup::")
    events = [line["event"] for line in lines if "event" in line]
    print("events:", events)
    checks = {
        "still running": running,
        "finished": any("finished" in line for line in lines),
        "no errors in the log": log and not any(
            line["isError"]
            # Join starts without a key, so that it calls nobody
            and "Enter the API key in the Join" not in line["log"]
            for line in log
        ),
        "all actions reported":
            sum(line.get("check", "").startswith("action ") for line in lines)
            == len(ACTIONS),
        "all windows reported":
            sum(line.get("check", "").startswith("window ") for line in lines)
            == len(ACTIONS) + 10,
        "HomeSeer event started": ("runevent", {
            "group": "Lighting", "name": "Lights Off",
        }) in hs.log,
        "WLED command arrived": {"np": True} in wled.posts,
        "Home Assistant event arrived": any(
            message["type"] == "fire_event" for message in ha.got
        ),
    }
    with open(join(marqueeFolder, "config.yaml"), encoding="utf-8") as f:
        config = f.read()
    checks["Marquee settings changed as expected"] = config.split() == (
        "theme: Night # keep this fps: 30 orientation: portrait ring: '#3A7BFF'"
    ).split()
    for name in WANTED_EVENTS:
        checks["event " + name] = name in events
    for line in lines:
        if "check" in line:
            checks[line["check"]] = not line["error"]
            if line["error"]:
                print(line["check"], "->", line["error"])
    for name, passed in checks.items():
        print("PASS" if passed else "FAIL", name)
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    Main()
