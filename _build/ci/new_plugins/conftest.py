"""A small stand-in for EventGhost, so the plugins can be tested without it."""
import sys, types, pathlib, re
root = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / "plugins"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
eg = types.ModuleType("eg")
class EgException(Exception): pass
eg.Exception = EgException
eg.globals = types.SimpleNamespace(result="42")
eg.RegisterPlugin = lambda **k: None
class PluginBase:
    Exception = EgException
    info = types.SimpleNamespace()
    def AddAction(self, cls): cls.plugin = self
    def AddEvents(self, *a): pass
    def TriggerEvent(self, suffix, payload=None): self.events.append((suffix, payload))
    def PrintError(self, msg): self.errors.append(msg)
class ActionBase:
    Exception = EgException
eg.PluginBase, eg.ActionBase = PluginBase, ActionBase
# the real eg.ParseString, copied out of the port
src = open(root / "eg" / "Utils.py", encoding="utf-8").read()
exec(re.search(r"def ParseString.*?(?=\ndef )", src, re.S).group(0), eg.__dict__)
eg.eg = eg; eg.globals.eg = eg
sys.modules["eg"] = eg
sys.modules["wx"] = types.ModuleType("wx")
