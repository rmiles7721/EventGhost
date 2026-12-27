"""Executed by the macro in smoke.egtree; records what EventGhost did."""
import json
import os

OUT = os.environ["EG_SMOKE_OUT"]


def Record(eg):
    if eg.event.string == "Main.OnInit":
        Speak(eg)
    plugins = [
        {
            "name": info.name,
            "started": bool(info.isStarted),
            "error": str(info.lastException or ""),
        }
        for info in [plugin.info for plugin in list(eg.pluginList)]
    ]
    line = {"event": eg.event.string, "plugins": plugins}
    with open(OUT, "a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")


def Speak(eg):
    """Speak with a voice and a device that do not exist (default is used)."""
    speech = eg.plugins.Speech
    info = {
        "voices": speech.plugin.GetVoices(),
        "devices": speech.plugin.GetAudioOutputs(),
    }
    with open(OUT, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": "", "plugins": [], "speech": info}) + "\n")
    speech.TextToSpeech("No such voice", 0, "Test", "", 100, "No such device")
