"""Executed inside EventGhost by the tree that try_plugins.py writes."""
import json
import os
import sys
import threading
import time
import traceback
import urllib.request

OUT = os.environ["EG_TRY_OUT"]


def Write(**record):
    with open(os.environ["EG_TRY_RECORDS"], "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def Record(eg):
    Write(event=eg.event.string)
    if not hasattr(sys, "egTryPlugins"):
        sys.egTryPlugins = threading.Thread(target=Run, args=(eg,), daemon=True)
        sys.egTryPlugins.start()


def Wait(function, what, timeout=15):
    end = time.time() + timeout
    while time.time() < end:
        result = function()
        if result:
            return result
        time.sleep(0.05)
    raise RuntimeError("timeout: " + what)


def Check(name, function, *args):
    try:
        function(*args)
    except BaseException:
        Write(check=name, error=traceback.format_exc())
    else:
        Write(check=name, error="")


def Run(eg):
    try:
        Try(eg)
    except BaseException:
        Write(check="run", error=traceback.format_exc())
    for line, icon, *_ in list(eg.log.data):
        Write(log=line, isError=icon is eg.Icons.ERROR_ICON)
    Write(finished=True)


def Try(eg):
    import wx

    def InMain(function):
        """Call a function in the main thread and return its result."""
        done, box = threading.Event(), {}

        def Call():
            try:
                box["result"] = function()
            except BaseException:
                box["error"] = traceback.format_exc()
            done.set()

        wx.CallAfter(Call)
        if not done.wait(15):
            raise RuntimeError("the main thread does not answer")
        if "error" in box:
            raise RuntimeError(box["error"])
        return box.get("result")

    def Connected():
        try:
            return (
                eg.plugins.HomeAssistant.plugin.client.connected
                and all(
                    light.connected and light.presets
                    for light in eg.plugins.WLED.plugin.lights.values()
                )
                and eg.plugins.HomeseerPlugin.plugin.client.devices
                and eg.plugins.Chrome.plugin.bridge.connected
                and eg.plugins.SignalRGB.plugin.api.state
                and eg.plugins.HardwareMonitor.plugin.monitor.sensors
            )
        except AttributeError:
            return False

    Check("connected", Wait, Connected, "connections", 40)

    # Join must not use its real service here, so it gets the simulated one
    eg.plugins.Join.plugin.client._apiKey = "key"
    eg.plugins.Join.plugin.client.baseUrl = os.environ["EG_TRY_JOIN"]

    def FromPhone():
        request = urllib.request.Request(
            "http://127.0.0.1:18220/Doorbell", b"ding", {"Password": "pw"}
        )
        urllib.request.urlopen(request, timeout=10).close()

    Check("event from Tasker", FromPhone)

    macro = next(
        item for item in eg.document.root.childs if item.name == "Actions to try"
    )
    actions = list(macro.childs)

    def Execute(item):
        executable = item.executable
        result = eg.actionThread.Func(lambda: executable(*item.args), 15)()
        Write(action=item.GetLabel(), result=repr(result)[:200])

    for item in actions:
        Check("action " + item.GetLabel(), Execute, item)
        time.sleep(0.5)

    def OpenWindow(item, fileName):
        def Plain(args):
            return tuple(
                str(arg) if isinstance(arg, eg.Password) else arg for arg in args
            )

        before = Plain(item.GetArguments())
        InMain(lambda: eg.document.OnCmdConfigure(item) or True)

        def Shown():
            dialog = item.openConfigDialog
            return dialog if dialog and dialog.setupFinished else None

        dialog = Wait(Shown, "window")
        InMain(dialog.Raise)
        time.sleep(0.7)

        def Picture():
            from PIL import ImageGrab
            rect = dialog.GetScreenRect()
            ImageGrab.grab((
                rect.x, rect.y, rect.x + rect.width, rect.y + rect.height
            )).save(os.path.join(OUT, fileName))
            if not dialog.buttonRow.okButton.IsEnabled():
                raise RuntimeError("the OK button is disabled")

        InMain(Picture)
        button = dialog.buttonRow.okButton
        wx.CallAfter(
            button.Command, wx.CommandEvent(wx.wxEVT_BUTTON, wx.ID_OK)
        )
        Wait(lambda: item.openConfigDialog is None, "window did not close")
        time.sleep(0.3)
        after = Plain(item.GetArguments())
        if after != before:
            raise RuntimeError("settings changed: %r -> %r" % (before, after))

    plugins = [
        item for item in eg.document.autostartMacro.childs
        if item.xmlTag == "Plugin"
    ]
    for number, item in enumerate(actions + plugins):
        kind = type(item.executable).__name__
        Check(
            "window %s %s" % (item.GetTypeName(), kind),
            OpenWindow, item, "window-%02d-%s.png" % (number, kind),
        )
    Check("connected after pressing OK", Wait, Connected, "connections", 40)
