import json
import subprocess
import time
import types

import eg
import pytest

import DeskScapes as ds
from DeskScapes import program


@pytest.fixture
def plugin(tmp_path, monkeypatch):
    for name in ("DreamTasks.exe", "a.Dream", "b.mp4", "notes.txt"):
        (tmp_path / name).touch()
    plugin = ds.DeskScapes()
    plugin.events, plugin.errors, plugin.started = [], [], []
    monkeypatch.setattr(subprocess, "Popen", plugin.started.append)
    plugin.__start__(str(tmp_path))
    plugin.folder = tmp_path
    return plugin


def answer(monkeypatch, plugin, stdout=b"", stderr=b"", makes=True):
    def run(command, **kwargs):
        plugin.command = command
        if makes:
            open(command[command.index("--out") + 1], "wb").close()
        return types.SimpleNamespace(stdout=stdout, stderr=stderr)
    monkeypatch.setattr(subprocess, "run", run)


def make(plugin, *args):
    ds.MakePicture()(*args)
    plugin.pictureThread.join(5)
    return plugin.events.pop()


def test_apply(plugin):
    path = str(plugin.folder / "a.Dream")
    assert ds.ApplyWallpaper()(path) == path
    assert plugin.started == [[str(plugin.folder / "DreamTasks.exe"), path]]
    for name, error in (("c.png", "not found"), ("notes.txt", "Not a wall")):
        with pytest.raises(eg.Exception, match=error):
            ds.ApplyWallpaper()(str(plugin.folder / name))
    assert len(plugin.started) == 1


def test_random_never_repeats(plugin):
    shown = [ds.RandomWallpaper()(str(plugin.folder)) for _ in range(20)]
    assert all(one != two for one, two in zip(shown, shown[1:]))
    assert len(set(shown)) == 2
    (plugin.folder / "empty").mkdir()
    with pytest.raises(eg.Exception, match="No wallpapers"):
        ds.RandomWallpaper()(str(plugin.folder / "empty"))


def test_picture(plugin, monkeypatch):
    target = str(plugin.folder / "new" / "lake.png")
    status = json.dumps({"status": "ok", "seed": 1, "output": target})
    answer(monkeypatch, plugin, b"GENERATE: 5%\r\n" + status.encode() + b"\r\n")
    assert make(plugin, "A lake", "", "", target) == ("PictureReady", target)
    assert plugin.command[1:] == [
        "--generate", "--prompt", "A lake", "--out", target, "--no-download",
    ]
    assert plugin.started[-1][1] == target
    source = str(plugin.folder / "b.mp4")
    make(plugin, "Snow", "photographic", source, target, False, True)
    assert plugin.command[1:] == [
        "--restyle", "--input", source, "--prompt", "Snow", "--out", target,
        "--style", "photographic",
    ]
    assert len(plugin.started) == 1


@pytest.mark.parametrize("stdout, stderr, reason", [
    (b'{"status":"error","message":"model not downloaded"}', b"",
     "model not downloaded"),
    (b"", b"ERROR: DeskScapes is not activated\r\n",
     "DeskScapes is not activated"),
    (b"hello\n5\n", b"", "DeskScapes gave no answer"),
    (b'{"status":"ok"}', b"", "DeskScapes made no picture"),
])
def test_picture_fails(plugin, monkeypatch, stdout, stderr, reason):
    answer(monkeypatch, plugin, stdout, stderr, makes=False)
    target = str(plugin.folder / "x.png")
    assert make(plugin, "A", "", "", target) == ("PictureFailed", reason)
    assert plugin.started == []


def test_one_picture_at_a_time_and_none_after_stop(plugin, monkeypatch):
    target = str(plugin.folder / "x.png")
    monkeypatch.setattr(program, "ReadStatus", lambda *a: target)
    monkeypatch.setattr(
        subprocess, "run",
        lambda *a, **k: time.sleep(.3) or types.SimpleNamespace(
            stdout=b"", stderr=b""
        ),
    )
    ds.MakePicture()("A", "", "", target)
    with pytest.raises(eg.Exception, match="still making"):
        ds.MakePicture()("A", "", "", target)
    plugin.__stop__()
    plugin.pictureThread.join(5)
    assert plugin.events == [] and plugin.started == []


def test_missing_program(tmp_path):
    with pytest.raises(eg.Exception, match="not found"):
        ds.DeskScapes().__start__(str(tmp_path))
