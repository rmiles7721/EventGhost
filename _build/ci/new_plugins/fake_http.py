"""A small web server that answers with what a test tells it to."""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, unquote, urlsplit

from websockets.exceptions import WebSocketException
from websockets.sync.client import connect


class FakeHttp:
    def __init__(self, answer):
        """answer(method, path, query, body) returns (status, data)."""
        self.log = []
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def handle_all(self):
                url = urlsplit(self.path)
                raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                body = json.loads(raw) if raw else None
                query = dict(parse_qsl(url.query))
                self.server.lastHeaders = self.headers
                fake.log.append((self.command, unquote(url.path), query, body))
                status, data = answer(self.command, unquote(url.path), query, body)
                text = data if isinstance(data, str) else json.dumps(data)
                self.send_response(status)
                self.end_headers()
                if status != 204:
                    self.wfile.write(text.encode("utf-8"))

            do_GET = do_POST = do_PATCH = handle_all

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self.server.server_port
        self.address = "127.0.0.1:%d" % self.port
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def Close(self):
        self.server.shutdown()
        self.server.server_close()


class FakeSignalRgb(FakeHttp):
    """Answers as shown in SignalRGB's documentation."""

    def __init__(self):
        self.state = {"name": "Neon Shift", "enabled": True, "global_brightness": 50}
        self.effects = {"Neon Shift": "-A b/1", "Rain": "-B"}
        self.layouts = ["Desk", "All"]
        self.pro = True
        super().__init__(self.Answer)

    def Answer(self, method, path, query, body):
        if not self.pro:
            return 403, {"errors": [{"title": "Forbidden"}]}
        assert path.startswith(("/api/v1/lighting", "/api/v1/scenes"))
        parts = path[len("/api/v1/"):].split("/", 2)
        if method == "GET" and parts == ["lighting"]:
            return self.Ok({"attributes": dict(self.state), "id": "x"})
        if parts == ["scenes", "layouts"]:
            return self.Ok({"items": [{"id": name} for name in self.layouts]})
        if parts == ["scenes", "current_layout"]:
            return self.Ok({"current_layout": {"id": body["layout"]}})
        if parts[1:] == ["effects"]:
            return self.Ok({"items": [
                {"id": key, "attributes": {"name": name}}
                for name, key in self.effects.items()
            ]})
        if parts[1] == "effects":
            effect, command = parts[2].rsplit("/", 1)
            name = next(n for n, key in self.effects.items() if key == effect)
            if command == "apply":
                self.state["name"] = name
            elif body["preset"] != "Red":
                return 404, {"errors": [{"title": "x", "detail": "no such preset", "code": "404"}]}
            return self.Ok({})
        if parts[1] in ("enabled", "global_brightness"):
            self.state.update(body)
        if parts[1] == "previous":
            return 409, {"errors": [{"title": "no previous effect"}]}
        return self.Ok({})

    @staticmethod
    def Ok(data):
        return 200, {"status": "ok", "data": data}


class FakeJoin(FakeHttp):
    def __init__(self):
        super().__init__(self.Answer)
        self.url = "http://%s/" % self.address

    def Answer(self, method, path, query, body):
        if query["apikey"] != "key":
            return 200, {"success": False, "userAuthError": True}
        if path.endswith("listDevices"):
            return 200, {"success": True, "records": [
                {"deviceName": "Pixel", "deviceId": "p1"},
                {"deviceName": "Tablet", "deviceId": "t1"},
            ]}
        if query.get("text") == "fail":
            return 200, {"success": False, "errorMessage": "No devices to send to"}
        return 200, {"success": True}


class FakeLibreHardwareMonitor(FakeHttp):
    """Builds data.json the way HttpServer.cs does."""

    def __init__(self):
        self.temperature = 40.5
        super().__init__(self.Answer)

    def Answer(self, method, path, query, body):
        assert (method, path) == ("GET", "/data.json")

        def Sensor(kind, number, text, value):
            return {
                "Text": text, "SensorId": "/cpu/0/%s/%d" % (kind.lower(), number),
                "Type": kind, "Value": "x", "RawValue": value, "Children": [],
            }

        return 200, {"Text": "Sensor", "Children": [{"Text": "PC", "Children": [
            {"Text": "Test CPU", "HardwareId": "/cpu/0", "Children": [
                {"Text": "Temperatures", "Children": [
                    Sensor("Temperature", 0, "CPU Package", self.temperature),
                    Sensor("Temperature", 1, "Broken", None),
                ]},
                {"Text": "Fans", "Children": [
                    Sensor("Fan", 0, "Fan #1", 900), Sensor("Fan", 1, "Same", 1),
                    Sensor("Control", 0, "Same", 30),
                ]},
            ]},
        ]}]}


class FakeMarquee(FakeHttp):
    def __init__(self):
        super().__init__(
            lambda method, path, query, body:
            (400, "too many keys") if "custom.bad" in body else (204, "")
        )


class FakeTaskerPhone(FakeHttp):
    def __init__(self):
        super().__init__(
            lambda method, path, query, body:
            (200, {"battery": 80}) if path == "/eventghost" else (404, "")
        )


class FakeChrome:
    """Behaves like the extension: reconnects and answers every command."""

    def __init__(self, port, key):
        self.commands = []
        self.url = "ws://127.0.0.1:%d/" % port
        self.key = key
        threading.Thread(target=self.Run, daemon=True).start()

    def Run(self):
        while True:
            try:
                with connect(self.url, origin="chrome-extension://abc") as ws:
                    ws.send(json.dumps({"key": self.key}))
                    for text in ws:
                        message = json.loads(text)
                        if message.get("accepted"):
                            ws.send(json.dumps({
                                "event": "PageLoaded.example.com",
                                "data": {"title": "x"},
                            }))
                            continue
                        self.commands.append(message)
                        answer = {"id": message["id"], "result": [message["command"]]}
                        if message.get("tab") == "zzz":
                            answer = {"id": message["id"], "error": "No tab"}
                        ws.send(json.dumps(answer))
            except (OSError, WebSocketException):
                pass
            time.sleep(0.2)
