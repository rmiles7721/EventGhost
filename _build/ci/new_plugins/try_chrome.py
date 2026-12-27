"""
Try the Chrome plugin with a real Chrome.

    python try_chrome.py PATH_OF_CHROME [OPTIONS_FOR_CHROME...]

Uses an empty profile and pages served on this machine.
"""
import faulthandler
import http.server
import itertools
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import time

import conftest  # noqa: F401  (stand-in for eg)
import Chrome as cr

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAGE = b"<title>Page %s</title><h1>x</h1>"


class Pages(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(PAGE % self.path.encode())


class Browser:
    """Chrome's debugging protocol over a pair of pipes."""

    def __init__(self, command):
        toRead, self._out = os.pipe()
        self._in, toWrite = os.pipe()
        # Chrome reads from descriptor 3 and writes to descriptor 4
        self.process = subprocess.Popen(
            ["bash", "-c", 'exec "$@" 3<&%d 4>&%d' % (toRead, toWrite), "bash"]
            + command + ["--remote-debugging-pipe", "--enable-unsafe-extension-debugging"],
            pass_fds=(toRead, toWrite), stderr=subprocess.DEVNULL,
        )
        self._ids = itertools.count(1)
        self._buffer = b""

    def Call(self, method, session=None, **params):
        message = {"id": next(self._ids), "method": method, "params": params}
        if session:
            message["sessionId"] = session
        os.write(self._out, json.dumps(message).encode() + b"\0")
        while True:
            while b"\0" not in self._buffer:
                data = os.read(self._in, 65536)
                if not data:
                    raise RuntimeError("Chrome ended")
                self._buffer += data
            raw, self._buffer = self._buffer.split(b"\0", 1)
            answer = json.loads(raw)
            if answer.get("id") == message["id"]:
                if "error" in answer:
                    raise RuntimeError(answer["error"])
                return answer["result"]


def Wait(function, what, timeout=15):
    end = time.time() + timeout
    while time.time() < end:
        result = function()
        if result:
            return result
        time.sleep(0.05)
    raise AssertionError("timeout: " + what)


def Main():
    faulthandler.dump_traceback_later(120, exit=True)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Pages)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    site = "http://127.0.0.1:%d" % server.server_port
    plugin = cr.Chrome()
    plugin.events, plugin.errors = [], []
    plugin.__start__(0, "secret")
    names = lambda: [event[0] for event in plugin.events]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        browser = Browser(sys.argv[1:] + [
            "--user-data-dir=" + profile, "--no-first-run", "about:blank",
        ])
        try:
            extension = browser.Call(
                "Extensions.loadUnpacked",
                path=str(ROOT / "plugins" / "Chrome" / "extension"),
            )["id"]
            target = browser.Call(
                "Target.createTarget",
                url="chrome-extension://%s/options.html" % extension,
            )["targetId"]
            session = browser.Call(
                "Target.attachToTarget", targetId=target, flatten=True
            )["sessionId"]

            def Evaluate(code):
                return browser.Call(
                    "Runtime.evaluate", session, expression=code,
                    awaitPromise=True, returnByValue=True,
                )["result"].get("value")

            def Save(key):
                Evaluate(
                    "document.getElementById('port').value = %d;"
                    "document.getElementById('key').value = '%s';"
                    "document.querySelector('form button').click()"
                    % (plugin.bridge.port, key)
                )

            def Status(text):
                Wait(lambda: text in (Evaluate(
                    "document.getElementById('status').textContent"
                ) or ""), text)

            Wait(lambda: Evaluate("document.getElementById('port').value"), "options")
            Save("wrong")
            Status("refused")
            assert names() == []
            Save("secret")
            Status("Connected")
            assert names() == ["Connected"]

            cr.OpenPage()(site + "/one")
            Wait(lambda: "PageLoaded.127.0.0.1" in names(), "page loaded")
            cr.OpenPage()(site + "/two")
            tabs = lambda: {tab["url"]: tab for tab in cr.GetTabs()()}
            Wait(lambda: tabs().get(site + "/two", {}).get("active"), "two")
            count = len(tabs())
            cr.OpenPage()(site + "/one", True)
            assert len(tabs()) == count and tabs()[site + "/one"]["active"]
            cr.ActivateTab()("page /TWO")
            assert tabs()[site + "/two"]["active"]
            cr.MuteTab()("/two")
            Wait(lambda: tabs()[site + "/two"]["muted"], "muted")
            cr.ReloadTab()("")
            for action, tab, text in (
                (cr.PlayPause, "/two", "Allow media control"),
                (cr.ActivateTab, "zzz", "No tab contains"),
            ):
                try:
                    action()(tab)
                except conftest.eg.Exception as exc:
                    assert text in str(exc), exc
                else:
                    raise AssertionError("no error: " + text)
            cr.CloseTab()("/one")
            Wait(lambda: "TabClosed" in names(), "closed")
            assert site + "/one" not in tabs()
            time.sleep(35)  # longer than Chrome lets an idle extension run
            assert plugin.bridge.connected and tabs()
        finally:
            browser.process.terminate()
            browser.process.wait(10)
        Wait(lambda: names()[-1] == "Disconnected", "disconnected")
    plugin.__stop__()
    print("PASS Chrome", names())


if __name__ == "__main__":
    Main()
