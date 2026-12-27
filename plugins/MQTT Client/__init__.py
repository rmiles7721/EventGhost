# -*- coding: utf-8 -*-
#
# plugins/MQTT Client/__init__.py
#
# This file is a plugin for EventGhost.
# Copyright (C) 2016 Walter Kraembring <krambriw>.
#
# EventGhost is free software; you can redistribute it and/or modify it under
# the terms of the GNU General Public License version 2 as published by the
# Free Software Foundation;
#
# EventGhost is distributed in the hope that it will be useful, but WITHOUT ANY
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR
# A PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.
#
# Acknowledgement: All credits to Mr Roger Light <roger@atchoo.org> and
# The Eclipse Foundation project for the Eclipse Paho MQTT Python client
# library
#
# Revision history:
#
# 2026-12-27  2.0.3: large messages have their own connection, so that sensors
#               are not lost if the broker refuses a picture.
# 2026-12-27  2.0.2: publishing keeps one connection for each broker and login
#               instead of opening a new one for every message.
# 2026-12-27  2.0.1: the settings window of a subscription opens again.
# 2026-12-27  2.0.0: ported to Python 3 and wxPython 4, with Paho 2.2.
#             - Connection code rewritten (mqtt_connection.py). Problems are
#               shown in the log, once each.
#             - Topics with a + wildcard now trigger events.
#             - The time during which repeated messages are ignored can be set.
#             - TLS 1.2 is the oldest protocol used, whatever was selected.
# The history of versions up to 1.2.3 is in the original plugin.

import eg

eg.RegisterPlugin(
    name="MQTT Client",
    author="Walter Kraembring (krambriw)",
    version="2.0.3",
    canMultiLoad=False,
    kind="other",
    description=(
        "Connects to MQTT brokers, triggers events from the messages of the "
        "topics you subscribe to, and publishes messages. Uses the Eclipse "
        "Paho MQTT client library and MQTT version 3.1.1."
    ),
    guid="{D5CCABA6-8E20-4B59-A7A7-9C197F91037F}",
)

import json
import os
import random
import sys

import wx

# The Paho library is shipped in this folder.
if os.path.dirname(__file__) not in sys.path:
    sys.path.append(os.path.dirname(__file__))

from .mqtt_connection import (
    BrokerSettings, MqttError, PublisherPool, RepeatFilter, Subscription,
)

EVENT_PREFIX = "MQTT"
PROTOCOLS = ["SSLv3", "TLSv1", "TLSv1.1", "TLSv1.2"]


class Text:
    started = "Plugin started"
    listhl = "Currently active subscriptions:"
    colLabels = (
        "MQTT Subscriber Name",
        "MQTT client id",
        "MQTT broker host/ip",
        "Port",
        "Persistent session",
        "Topic",
        "Status",
    )
    b_abort = "Abort"
    b_abortAll = "Abort all"
    b_restartAll = "Restart All"
    b_refresh = "Refresh"
    starting = "Connecting"
    statusLine = "MQTT Client %s: %s"


class ConnectionText:
    hostName = "Host ip or name: "
    portName = "Port number: "
    topicName = "Topic: "
    ucred = "Use credentials: "
    username = "User name: "
    password = "Password/Key: "
    utls = "Use TLS/SSL: "
    ca_cert = "Path to CA certificate file: "
    cc_cert = "Path to Client certificate file: "
    cc_key = "Path to Client key file: "
    proto = "TLS/SSL protocol (at least TLS 1.2 is used): "
    toolTipFile = "Press button and browse to select a file ..."
    browseFile = "Select the file"


class MQTTclientTxt(ConnectionText):
    name = "Start a new MQTT subscription "
    description = "A MQTT subscriber"
    labelStart = "Start MQTT subscription: %s"
    actionName = "MQTT subscriber name: "
    tTopic = "Check to include payload in event string: "
    pSession = "Check to make a persistent session: "
    repeats = "Ignore repeats of a message for (seconds): "


class publishMQTTtxt(ConnectionText):
    name = "Publish a MQTT message"
    description = "A MQTT message"
    labelStart = "Publish MQTT message: %s"
    actionName = "MQTT publisher name: "
    messageName = "Message: "
    qosName = "QOS: "
    retainName = "Retain: "


class publishBinaryMQTTtxt(ConnectionText):
    name = "Publish a binary file as MQTT message"
    description = "A MQTT binary message"
    labelStart = "Publish file as MQTT message: %s"
    actionName = "MQTT publisher name: "
    fileName = "Select file: "
    qosName = "QOS: "
    retainName = "Retain: "


def NewClientId():
    return str(random.randrange(10 ** 11, 10 ** 12))


def MakeSettings(
    host, port, cid, ucred, username, password,
    utls, ca_cert, cc_cert, cc_key,
):
    return BrokerSettings(
        host=host,
        port=int(port),
        client_id=cid,
        username=username if ucred else "",
        password=password if ucred else "",
        use_tls=utls,
        ca_cert=ca_cert,
        client_cert=cc_cert,
        client_key=cc_key,
    )


def DefaultRepeatTime(subscribed, topic):
    """
    The time (in seconds) version 1 ignored repeats of a message. It is still
    used for subscriptions that were saved without a time of their own.
    """
    if "domoticz" in topic or "/openHAB/" in subscribed:
        return 0.0
    if subscribed == "#" or topic == subscribed:
        return 1.0
    if subscribed.endswith("/#"):
        return 5.0
    if "zwave" in topic:
        return 10.0
    for name in ("rfxtrx", "nethomeserver", "switchking", "NRED"):
        if name in topic:
            return 1.0
    return 5.0


def ParseDomoticz(payload):
    """
    Returns (suffix, values) for a Domoticz device message, or None if the
    payload is something else.
    """
    try:
        event = json.loads(payload)
        result = [
            event[key] for key in (
                "Battery", "RSSI", "dtype", "id", "idx", "name", "nvalue",
                "stype", "svalue1", "svalue2", "switchType", "unit",
            ) if key in event
        ]
        parts = [result[2], result[4]]
        if result[-2] in ("On/Off", "Motion Sensor"):
            parts.append(result[6])
    except (ValueError, TypeError, IndexError):
        return None
    return "/" + "/".join(str(part) for part in parts), result


class Subscriber:
    """One subscription and the events it triggers."""

    def __init__(
        self, plugin, name, host, port, topic, topicTrigger, cid,
        persistentSession, ucred, username, password, utls, ca_cert, cc_cert,
        cc_key, proto, repeatTime=None,
    ):
        self.plugin = plugin
        self.name = name
        self.topic = topic
        self.topicTrigger = topicTrigger
        self.persistentSession = persistentSession
        self.repeatTime = repeatTime
        self.repeatFilter = RepeatFilter()
        self.status = plugin.text.starting
        self.settings = MakeSettings(
            host, port, cid, ucred, username, password,
            utls, ca_cert, cc_cert, cc_key,
        )
        self.subscription = Subscription(
            self.settings, topic, self.OnMessage, self.OnStatus,
            persistent=persistentSession,
        )

    def OnStatus(self, connected, text):
        self.status = text
        line = self.plugin.text.statusLine % (self.name, text)
        if connected:
            print(line)
        else:
            eg.PrintError(line)

    def OnMessage(self, topic, payload):
        repeatTime = self.repeatTime
        if repeatTime is None:
            repeatTime = DefaultRepeatTime(self.topic, topic)
        if self.repeatFilter.is_repeat(topic, payload, repeatTime):
            return
        try:
            payload = payload.decode("utf-8")
        except UnicodeDecodeError:
            # Not text, so the event gets the bytes as they are.
            eg.TriggerEvent(topic, payload=payload, prefix=EVENT_PREFIX)
            return
        if "domoticz" in topic:
            device = ParseDomoticz(payload)
            if device:
                eg.TriggerEvent(
                    topic + device[0], payload=device[1], prefix=EVENT_PREFIX
                )
                return
        suffix = topic + "." + payload if self.topicTrigger else topic
        eg.TriggerEvent(suffix, payload=payload, prefix=EVENT_PREFIX)


class MQTTthreads(eg.PluginClass):
    text = Text

    def __init__(self):
        self.AddAction(MQTTclient)
        self.AddAction(publishMQTT)
        self.AddAction(publishBinaryMQTT)
        self.settings = {}     # subscriber name -> arguments, also if aborted
        self.subscribers = {}  # subscriber name -> running Subscriber
        self.publishers = PublisherPool(
            lambda text: eg.PrintError("MQTT Client: " + text)
        )

    def __start__(self):
        print(self.text.started)
        self.RestartAll()

    def __stop__(self):
        self.AbortAll()
        self.publishers.stop()

    def __close__(self):
        self.AbortAll()
        self.publishers.stop()

    def StartSubscriber(self, name, *args):
        self.Abort(name)
        self.settings[name] = args
        try:
            subscriber = Subscriber(self, name, *args)
            subscriber.subscription.start()
        except (MqttError, ValueError) as err:
            eg.PrintError(self.text.statusLine % (name, err))
            return
        self.subscribers[name] = subscriber

    def Abort(self, name):
        subscriber = self.subscribers.pop(name, None)
        if subscriber:
            subscriber.subscription.stop(wait=False)

    def Forget(self, name):
        self.Abort(name)
        self.settings.pop(name, None)

    def AbortAll(self):
        for name in list(self.subscribers):
            self.Abort(name)

    def RestartAll(self):
        for name, args in list(self.settings.items()):
            self.StartSubscriber(name, *args)

    def Configure(self):
        text = self.text
        panel = eg.ConfigPanel(self, resizable=True)
        listCtrl = wx.ListCtrl(
            panel, -1, style=wx.LC_REPORT | wx.VSCROLL | wx.HSCROLL
        )
        for i, label in enumerate(text.colLabels):
            listCtrl.InsertColumn(i, label)
            listCtrl.SetColumnWidth(i, 130)
        listCtrl.SetMinSize((130 * len(text.colLabels), 200))

        abortButton = wx.Button(panel, -1, text.b_abort)
        abortAllButton = wx.Button(panel, -1, text.b_abortAll)
        restartAllButton = wx.Button(panel, -1, text.b_restartAll)
        refreshButton = wx.Button(panel, -1, text.b_refresh)
        buttons = wx.BoxSizer(wx.HORIZONTAL)
        for button in (
            abortButton, abortAllButton, restartAllButton, refreshButton
        ):
            buttons.Add(button, 0, wx.RIGHT, 5)

        panel.sizer.Add(wx.StaticText(panel, -1, text.listhl), 0, wx.BOTTOM, 5)
        panel.sizer.Add(listCtrl, 1, wx.EXPAND)
        panel.sizer.Add(buttons, 0, wx.TOP, 5)

        def Refresh():
            listCtrl.DeleteAllItems()
            for row, item in enumerate(list(self.subscribers.values())):
                listCtrl.InsertItem(row, item.name)
                for col, value in enumerate((
                    item.settings.client_id, item.settings.host,
                    item.settings.port, item.persistentSession, item.topic,
                    item.status,
                ), 1):
                    listCtrl.SetItem(row, col, str(value))
            abortButton.Enable(False)

        def OnSelection(event):
            abortButton.Enable(listCtrl.GetFirstSelected() != -1)
            event.Skip()

        def OnAbort(event):
            item = listCtrl.GetFirstSelected()
            while item != -1:
                self.Abort(listCtrl.GetItemText(item))
                item = listCtrl.GetNextSelected(item)
            Refresh()

        def OnAbortAll(event):
            self.AbortAll()
            Refresh()

        def OnRestartAll(event):
            self.RestartAll()
            Refresh()

        abortButton.Bind(wx.EVT_BUTTON, OnAbort)
        abortAllButton.Bind(wx.EVT_BUTTON, OnAbortAll)
        restartAllButton.Bind(wx.EVT_BUTTON, OnRestartAll)
        refreshButton.Bind(wx.EVT_BUTTON, lambda event: Refresh())
        listCtrl.Bind(wx.EVT_LIST_ITEM_SELECTED, OnSelection)
        listCtrl.Bind(wx.EVT_LIST_ITEM_DESELECTED, OnSelection)
        Refresh()

        while panel.Affirmed():
            panel.SetResult()


class SettingsGrid:
    """Lays out the rows that the three configuration dialogs share."""

    def __init__(self, panel, text):
        self.panel = panel
        self.text = text
        self.sizer = wx.FlexGridSizer(0, 2, 5, 5)
        panel.sizer.Add(self.sizer, 0, wx.EXPAND)

    def Add(self, label, ctrl):
        self.sizer.Add(
            wx.StaticText(self.panel, -1, label), 0, wx.ALIGN_CENTER_VERTICAL
        )
        self.sizer.Add(ctrl)
        return ctrl

    def AddText(self, label, value, width=450):
        return self.Add(
            label, wx.TextCtrl(self.panel, -1, value, size=(width, -1))
        )

    def AddCheck(self, label, value):
        ctrl = wx.CheckBox(self.panel, -1, "")
        ctrl.SetValue(bool(value))
        return self.Add(label, ctrl)

    def AddFile(self, label, value):
        ctrl = eg.FileBrowseButton(
            self.panel,
            size=(450, -1),
            toolTip=self.text.toolTipFile,
            dialogTitle=self.text.browseFile,
            buttonText=eg.text.General.browse,
            startDirectory=eg.configDir,
        )
        ctrl.SetValue(value)
        return self.Add(label, ctrl)

    def AddBroker(self, name, host, port):
        text = self.text
        ctrls = (
            self.AddText(text.actionName, name, 250),
            self.AddText(text.hostName, host, 250),
            self.Add(
                text.portName,
                self.panel.SpinIntCtrl(port, min=1, max=65535),
            ),
        )
        return lambda: tuple(ctrl.GetValue() for ctrl in ctrls)

    def AddSecurity(
        self, ucred, username, password, utls, ca_cert, cc_cert, cc_key, proto
    ):
        text = self.text
        ctrls = (
            self.AddCheck(text.ucred, ucred),
            self.AddText(text.username, username, 250),
            self.AddText(text.password, password, 250),
            self.AddCheck(text.utls, utls),
        )
        protoCtrl = self.Add(
            text.proto, wx.Choice(self.panel, -1, choices=PROTOCOLS)
        )
        if not protoCtrl.SetStringSelection(proto):
            protoCtrl.SetSelection(len(PROTOCOLS) - 1)
        ctrls += (
            self.AddFile(text.ca_cert, ca_cert),
            self.AddFile(text.cc_cert, cc_cert),
            self.AddFile(text.cc_key, cc_key),
        )
        return lambda: (
            tuple(ctrl.GetValue() for ctrl in ctrls)
            + (protoCtrl.GetStringSelection(),)
        )


class MQTTclient(eg.ActionClass):
    text = MQTTclientTxt

    def __call__(self, name, *args):
        self.plugin.StartSubscriber(name, *args)

    def GetLabel(self, name, *args):
        return self.text.labelStart % name

    def Configure(
        self,
        name="Give this MQTT subscriber a name",
        host="test.mosquitto.org",
        port=1883,
        topic="eventghost",
        topicTrigger=False,
        cid="",
        persistentSession=False,
        ucred=False,
        username="username",
        password="password",
        utls=False,
        ca_cert="",
        cc_cert="",
        cc_key="",
        proto="TLSv1.2",
        repeatTime=None,
    ):
        text = self.text
        plugin = self.plugin
        panel = eg.ConfigPanel(self)
        grid = SettingsGrid(panel, text)
        isNew = not cid
        if isNew:
            cid = NewClientId()
            repeatTime = 0.0
        # What the dialog shows for a subscription without a time of its own
        shownTime = (
            DefaultRepeatTime(topic, topic) if repeatTime is None
            else repeatTime
        )

        getBroker = grid.AddBroker(name, host, port)
        getSecurity = grid.AddSecurity(
            ucred, username, password, utls, ca_cert, cc_cert, cc_key, proto
        )
        topicCtrl = grid.AddText(text.topicName, topic)
        tTopicCtrl = grid.AddCheck(text.tTopic, topicTrigger)
        pSessionCtrl = grid.AddCheck(text.pSession, persistentSession)
        repeatCtrl = grid.Add(
            text.repeats,
            panel.SpinNumCtrl(shownTime, min=0, max=3600, integerWidth=4),
        )

        def GetResult():
            newTime = float(repeatCtrl.GetValue() or 0)
            if repeatTime is None and newTime == shownTime:
                newTime = None
            return getBroker() + (
                topicCtrl.GetValue(),
                tTopicCtrl.GetValue(),
                cid,
                pSessionCtrl.GetValue(),
            ) + getSecurity() + (newTime,)

        def OnOk(event):
            # Use the new settings at once, without running the action.
            event.Skip()
            if not isNew:
                plugin.Forget(name)
            plugin.StartSubscriber(*GetResult())

        panel.dialog.buttonRow.okButton.Bind(wx.EVT_BUTTON, OnOk)

        while panel.Affirmed():
            panel.SetResult(*GetResult())


class PublishBase(eg.ActionClass):

    def Publish(
        self, payload, name, host, port, topic, qos, retain, cid, ucred,
        username, password, utls, ca_cert, cc_cert, cc_key,
    ):
        try:
            self.plugin.publishers.publish(
                MakeSettings(
                    host, port, cid, ucred, username, password,
                    utls, ca_cert, cc_cert, cc_key,
                ),
                topic, payload, qos, retain,
            )
        except (MqttError, ValueError) as err:
            eg.PrintError(self.plugin.text.statusLine % (name, err))
            return False
        return True

    def GetLabel(self, name, *args):
        return self.text.labelStart % name


class publishMQTT(PublishBase):
    text = publishMQTTtxt

    def __call__(
        self, name, host, port, topic, message, qos, retain, cid, ucred,
        username, password, utls, ca_cert, cc_cert, cc_key, proto,
    ):
        return self.Publish(
            eg.ParseString(message) if message else "",
            name, host, port, topic, qos, retain, cid, ucred,
            username, password, utls, ca_cert, cc_cert, cc_key,
        )

    def Configure(
        self,
        name="Give this MQTT message a name",
        host="test.mosquitto.org",
        port=1883,
        topic="eventghost",
        message="{eg.event.string}",
        qos=0,
        retain=False,
        cid="",
        ucred=False,
        username="username",
        password="password",
        utls=False,
        ca_cert="",
        cc_cert="",
        cc_key="",
        proto="TLSv1.2",
    ):
        text = self.text
        panel = eg.ConfigPanel(self)
        grid = SettingsGrid(panel, text)
        cid = cid or NewClientId()
        getBroker = grid.AddBroker(name, host, port)
        getSecurity = grid.AddSecurity(
            ucred, username, password, utls, ca_cert, cc_cert, cc_key, proto
        )
        topicCtrl = grid.AddText(text.topicName, topic)
        messageCtrl = grid.AddText(text.messageName, message)
        qosCtrl = grid.Add(text.qosName, panel.SpinIntCtrl(qos, min=0, max=2))
        retainCtrl = grid.AddCheck(text.retainName, retain)

        while panel.Affirmed():
            panel.SetResult(*getBroker() + (
                topicCtrl.GetValue(),
                messageCtrl.GetValue(),
                qosCtrl.GetValue(),
                retainCtrl.GetValue(),
                cid,
            ) + getSecurity())


class publishBinaryMQTT(PublishBase):
    text = publishBinaryMQTTtxt

    def __call__(
        self, name, host, port, topic, bfile, qos, retain, cid, ucred,
        username, password, utls, ca_cert, cc_cert, cc_key, proto,
    ):
        try:
            with open(bfile, "rb") as stream:
                payload = stream.read()
        except OSError as err:
            eg.PrintError(self.plugin.text.statusLine % (name, err))
            return False
        return self.Publish(
            payload,
            name, host, port, topic, qos, retain, cid, ucred,
            username, password, utls, ca_cert, cc_cert, cc_key,
        )

    def Configure(
        self,
        name="Give this MQTT message a name",
        host="test.mosquitto.org",
        port=1883,
        topic="eventghost",
        bfile="",
        qos=0,
        retain=False,
        cid="",
        ucred=False,
        username="username",
        password="password",
        utls=False,
        ca_cert="",
        cc_cert="",
        cc_key="",
        proto="TLSv1.2",
    ):
        text = self.text
        panel = eg.ConfigPanel(self)
        grid = SettingsGrid(panel, text)
        cid = cid or NewClientId()
        getBroker = grid.AddBroker(name, host, port)
        getSecurity = grid.AddSecurity(
            ucred, username, password, utls, ca_cert, cc_cert, cc_key, proto
        )
        topicCtrl = grid.AddText(text.topicName, topic)
        fileCtrl = grid.AddFile(text.fileName, bfile)
        qosCtrl = grid.Add(text.qosName, panel.SpinIntCtrl(qos, min=0, max=2))
        retainCtrl = grid.AddCheck(text.retainName, retain)

        while panel.Affirmed():
            panel.SetResult(*getBroker() + (
                topicCtrl.GetValue(),
                fileCtrl.GetValue(),
                qosCtrl.GetValue(),
                retainCtrl.GetValue(),
                cid,
            ) + getSecurity())
