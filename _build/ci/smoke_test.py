"""
Start EventGhost with a small tree and check that it really works.

    python smoke_test.py [--portable] OUTPUT_DIR COMMAND [ARGS...]

COMMAND starts EventGhost, for example `python EventGhost.pyw`. The test
passes if EventGhost stays running, shows its window, starts the plugins of
smoke.egtree and Task Monitor reports a newly opened program. With --portable
it must also use the "config" folder next to COMMAND without being told to.
"""
import ctypes
import json
import os
import subprocess
import sys
import time
from os.path import abspath, dirname, exists, join

HERE = dirname(abspath(__file__))
WANTED = ("Task Monitor", "Winamp", "Speech", "MQTT Client", "Keyboard")
NOTEPAD_32 = r"C:\Windows\SysWOW64\notepad.exe"


def WindowTitles():
    titles = []
    user32 = ctypes.windll.user32

    @ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
    def Callback(hwnd, _):
        if user32.IsWindowVisible(ctypes.c_void_p(hwnd)):
            buf = ctypes.create_unicode_buffer(256)
            user32.GetWindowTextW(ctypes.c_void_p(hwnd), buf, 256)
            if buf.value:
                titles.append(buf.value)
        return 1

    user32.EnumWindows(Callback, None)
    return titles


def ReadRecords(path):
    if not exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def Main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    argv = sys.argv[1:]
    portable = argv[0] == "--portable"
    if portable:
        argv.pop(0)
    out = abspath(argv.pop(0))
    os.makedirs(out, exist_ok=True)
    events = join(out, "events.jsonl")
    env = dict(
        os.environ, EG_SMOKE_OUT=events,
        EG_SMOKE_HOOK=join(HERE, "smoke_hook.py"),
        PYTHONIOENCODING="utf-8",
    )
    if portable:
        config = join(dirname(abspath(argv[0])), "config")
        os.makedirs(config, exist_ok=True)
        open(join(config, "config.py"), "a").close()
        configArgs = []
    else:
        config = join(out, "config")
        configArgs = ["-configdir", config]
    command = argv + ["-debug"] + configArgs + [
        "-file", join(HERE, "smoke.egtree"),
    ]
    with open(join(out, "eventghost.log"), "wb") as log:
        eg = subprocess.Popen(
            command, stdout=log, stderr=subprocess.STDOUT, env=env
        )
        time.sleep(25)
        other = subprocess.Popen(["charmap.exe"])
        time.sleep(5)
        other32 = subprocess.Popen([NOTEPAD_32])
        time.sleep(5)
        # A second instance hands its event to the running one and exits.
        second = subprocess.call(
            argv + ["-event", "Smoke.SecondInstance"],
            stdout=log, stderr=subprocess.STDOUT, env=env, timeout=60,
        )
        time.sleep(2)
        try:
            from PIL import ImageGrab
            ImageGrab.grab().save(join(out, "screenshot.png"))
        except Exception as exc:
            print("no screenshot:", exc)
        titles = WindowTitles()
        running = eg.poll() is None
        other.kill()
        other32.kill()
        time.sleep(2)
        subprocess.call(["taskkill", "/F", "/T", "/PID", str(eg.pid)])

    with open(join(out, "eventghost.log"), encoding="utf-8", errors="replace") as f:
        print("::group::EventGhost log")
        print("".join(f.readlines()[-400:]))
        print("::endgroup::")
    records = ReadRecords(events)
    names = [record["event"] for record in records]
    plugins = {}
    for record in records:
        for plugin in record["plugins"]:
            plugins[plugin["name"]] = plugin
    for record in records:
        if "speech" in record:
            print("speech:", record["speech"])
    print("windows:", titles)
    print("events:", names)
    print("plugins:", json.dumps(plugins, indent=1))
    checks = {
        "still running": running,
        "window visible": any("EventGhost" in title for title in titles),
        "task events, 64-bit program":
            any("charmap" in name.lower() for name in names),
        "task events, 32-bit program":
            any("notepad" in name.lower() for name in names),
        "event from a second instance":
            second == 0 and "Smoke.SecondInstance" in names,
        "settings folder": exists(join(config, "win32com_gen_py")),
    }
    if any(record.get("speech", {}).get("devices") for record in records):
        checks["speech finished"] = any(
            name.startswith("Speech.SpeakingFinished") for name in names
        )
    else:
        print("SKIP speech finished (this machine has no sound output)")
    for name in WANTED:
        plugin = plugins.get(name, {})
        checks["plugin " + name] = (
            plugin.get("started", False) and not plugin.get("error")
        )
    for name, passed in checks.items():
        print("PASS" if passed else "FAIL", name)
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    Main()
