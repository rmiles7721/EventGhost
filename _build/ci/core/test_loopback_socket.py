"""The local port runs only the commands on its list, and never code."""
import importlib.util
import os
import socket
import sys
import types

import pytest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", ".."))


@pytest.fixture
def loopback(monkeypatch):
    calls = []
    eg = types.ModuleType("eg")
    eg.PrintDebugNotice = lambda *args: None
    eg.TriggerEvent = lambda *args: calls.append(args)
    eg.document = types.SimpleNamespace(
        IsDirty=lambda: True,
        Open=lambda path: calls.append(path),
        Close=lambda: calls.append("closed"),
    )
    monkeypatch.setitem(sys.modules, "eg", eg)
    spec = importlib.util.spec_from_file_location(
        "loopback_socket", os.path.join(ROOT, "eg", "LoopbackSocket.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.calls = calls
    server = module.Start()
    # The port opens in the server thread.
    for _ in range(50):
        if module.is_eg_running():
            break
    yield module
    server.Stop()


def raw(data):
    """Send data as it is, and return the whole answer."""
    with socket.create_connection(("127.0.0.1", 38765), 5) as sock:
        sock.sendall(data)
        answer = b""
        try:
            while chunk := sock.recv(4096):
                answer += chunk
        except ConnectionResetError:
            pass
        return answer


def test_commands_of_a_second_instance(loopback):
    assert loopback.send_message("eg.document.IsDirty, ()") is True
    path = "C:\\Dir, with (odd) = name\\ü.egtree"
    loopback.send_message(f"eg.document.Open, {(path,)}")
    event = ("Test", ["a=b", "c"], "Main")
    loopback.send_message(f"eg.TriggerEvent, {event}")
    assert loopback.calls == [path, event]


@pytest.mark.parametrize("message", [
    'eval, ("MARK.append(1)",)',
    'eg.document.Close, ()',
    'eg.document.IsDirty.__class__, ()',
    '__import__("os").getcwd, ()',
    'eg.TriggerEvent, (eg.document.Close(),)',
    'eg.TriggerEvent, dict(suffix="x")',
    'eg.TriggerEvent, "x"',
    'eg.TriggerEvent, (',
])
def test_everything_else_is_refused(loopback, message):
    # The valid command after it must not run either.
    data = f"{message}\reg.TriggerEvent, ('after',)\r".encode()
    assert raw(data) in (b"?\r", b"")
    assert loopback.calls == []


def test_web_page_cannot_send_commands(loopback):
    body = b"x\reg.TriggerEvent, ('web',)\r"
    raw(b"POST / HTTP/1.1\r\nHost: 127.0.0.1:38765\r\n"
        b"Content-Type: text/plain\r\nContent-Length: %d\r\n\r\n%s"
        % (len(body), body))
    assert loopback.calls == []
