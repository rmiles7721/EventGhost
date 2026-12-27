"""Imported by the macro in smoke.egtree; records what EventGhost did."""
import json
import os

OUT = os.environ["EG_SMOKE_OUT"]


def Record(eg):
    plugins = [
        {
            "name": info.name,
            "started": bool(info.isStarted),
            "error": str(info.lastException or ""),
        }
        for info in list(eg.pluginList)
    ]
    line = {"event": eg.event.string, "plugins": plugins}
    with open(OUT, "a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")
