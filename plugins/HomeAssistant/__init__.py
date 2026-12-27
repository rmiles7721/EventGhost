# -*- coding: utf-8 -*-
#
# This file is a plugin for EventGhost.
#
# EventGhost is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free
# Software Foundation, either version 2 of the License, or (at your option)
# any later version.

import eg

eg.RegisterPlugin(
    name="Home Assistant",
    author="rmiles7721",
    version="0.1.0",
    kind="external",
    guid="{29E72131-6C9A-40AF-A09A-59A2D21864B5}",
    canMultiLoad=True,
    description=(
        "Controls Home Assistant and turns its state changes and events "
        "into EventGhost events."
    ),
    help="""
        You need a long-lived access token. In Home Assistant, open your user
        profile, choose Security, and create one under Long-lived access
        tokens.

        State changes arrive as <b>HomeAssistant.State.light.kitchen.on</b>.
        The payload is a dictionary with the keys entity_id, state, old_state
        and attributes.

        Other events arrive as <b>HomeAssistant.Event.</b> followed by the
        event type, with the event's data as payload.
    """,
    url="https://developers.home-assistant.io/docs/api/websocket",
)

import json
from fnmatch import fnmatchcase

import wx

from .client import Client, HomeAssistantError, WebSocketUrl


class Text:
    address = "Address:"
    addressHint = "For example http://homeassistant.local:8123"
    token = "Access token:"
    verify = "Check the security certificate (https only)"
    connectionBox = "Connection"
    eventsBox = "Events"
    entities = "Entities to watch:"
    entitiesHint = (
        "Separate with commas. * matches anything, for example "
        "light.*, binary_sensor.front_door. Empty means none."
    )
    attributes = "Also trigger when only an attribute changes"
    eventTypes = "Other event types:"
    eventTypesHint = "Separate with commas, for example zha_event, tag_scanned"
    connected = "Connected to Home Assistant"
    disconnected = "Lost the connection to Home Assistant: %s"
    authFailed = (
        "Home Assistant rejected the access token: %s. Enter a new token in "
        "the plugin's settings."
    )
    notStarted = "The Home Assistant plugin is not started"
    unknownEntity = "Home Assistant has no entity named %s"
    unknownAttribute = "%s has no attribute named %s"
    badService = "Enter the action as domain.name, for example light.turn_on"
    badData = "The data must be a JSON object, for example {\"brightness_pct\": 50}"
    entityLabel = "Entity:"
    noEntity = "Enter an entity"


def SplitList(text):
    return [item.strip() for item in text.split(",") if item.strip()]


def ParseData(text):
    """
    Read a JSON object and replace {expressions} inside its text values.

    The replacement happens after parsing, because JSON uses braces too.
    """
    if not text.strip():
        return {}
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise ValueError("%s (%s)" % (Text.badData, exc)) from exc
    if not isinstance(data, dict):
        raise ValueError(Text.badData)

    def Replace(value):
        if isinstance(value, str):
            return eg.ParseString(value)
        if isinstance(value, list):
            return [Replace(item) for item in value]
        if isinstance(value, dict):
            return {key: Replace(item) for key, item in value.items()}
        return value

    return Replace(data)


def AddRows(panel, *rows):
    """Like panel.AddLine, which would make all rows as high as the highest."""
    grid = wx.FlexGridSizer(cols=2, vgap=6, hgap=5)
    for label, ctrl in rows:
        grid.Add(panel.StaticText(label), 0, wx.ALIGN_CENTER_VERTICAL)
        grid.Add(ctrl)
    panel.sizer.Add(grid)


class HomeAssistant(eg.PluginBase):
    text = Text

    def __init__(self):
        self.client = None
        self.entityPatterns = []
        self.attributeChanges = False
        self.AddEvents(
            ("Connected", "The connection to Home Assistant is ready."),
            ("Disconnected", "The connection to Home Assistant was lost."),
        )
        self.AddAction(TurnOn)
        self.AddAction(TurnOff)
        self.AddAction(Toggle)
        self.AddAction(CallService)
        self.AddAction(GetState)
        self.AddAction(FireEvent)

    def __start__(
        self,
        address,
        token,
        verifyCertificate=True,
        entities="",
        attributeChanges=False,
        eventTypes="",
    ):
        self.entityPatterns = SplitList(entities)
        self.attributeChanges = attributeChanges
        self.client = Client(
            address,
            str(token).strip(),
            eventTypes=SplitList(eventTypes),
            verifyCertificate=verifyCertificate,
            onConnect=self.OnConnect,
            onDisconnect=self.OnDisconnect,
            onAuthFailed=self.OnAuthFailed,
            onEvent=self.OnEvent,
            onError=self.PrintError,
        )
        self.client.Start()

    def __stop__(self):
        client, self.client = self.client, None
        if client is not None:
            client.Stop()

    def GetClient(self):
        if self.client is None:
            raise self.Exception(self.text.notStarted)
        return self.client

    def OnConnect(self):
        print(self.text.connected)
        self.TriggerEvent("Connected")

    def OnDisconnect(self, reason):
        self.PrintError(self.text.disconnected % reason)
        self.TriggerEvent("Disconnected")

    def OnAuthFailed(self, message):
        self.PrintError(self.text.authFailed % message)

    def OnEvent(self, eventType, data):
        if eventType == "state_changed":
            self.OnStateChanged(data)
        else:
            self.TriggerEvent("Event." + eventType, data)

    def OnStateChanged(self, data):
        entityId = data["entity_id"]
        newState = data.get("new_state")
        oldState = data.get("old_state")
        # None: the entity was just added or removed, nothing has changed
        if newState is None or oldState is None:
            return
        if not any(
            fnmatchcase(entityId, pattern) for pattern in self.entityPatterns
        ):
            return
        if newState["state"] == oldState["state"] and not (
            self.attributeChanges
            and newState.get("attributes") != oldState.get("attributes")
        ):
            return
        self.TriggerEvent(
            "State.%s.%s" % (entityId, newState["state"]),
            {
                "entity_id": entityId,
                "state": newState["state"],
                "old_state": oldState["state"],
                "attributes": newState.get("attributes", {}),
            },
        )

    def CallService(self, service, entities, data, returnResponse=False):
        domain, dot, name = service.strip().partition(".")
        if not (domain and dot and name):
            raise self.Exception(self.text.badService)
        message = {
            "type": "call_service",
            "domain": domain,
            "service": name,
            "service_data": data,
        }
        if entities:
            message["target"] = {"entity_id": entities}
        client = self.GetClient()
        try:
            if returnResponse:
                message["return_response"] = True
                return client.Request(message)["response"]

            # Home Assistant answers when the action has finished, which can
            # take minutes for a script. Errors are logged when they arrive.
            def OnAnswer(dummyResult, error):
                if error is not None:
                    self.PrintError("%s: %s" % (service, error))

            client.Send(message, OnAnswer)
        except HomeAssistantError as exc:
            raise self.Exception(str(exc)) from exc

    def EntityCtrl(self, panel, value):
        """A text box that also lists the entities, when they are known."""
        states = self.client.states if self.client else {}
        choices = sorted(states.copy())
        return panel.ComboBox(value, choices, size=(320, -1))

    def Configure(
        self,
        address="http://homeassistant.local:8123",
        token="",
        verifyCertificate=True,
        entities="",
        attributeChanges=False,
        eventTypes="",
    ):
        text = self.text
        panel = eg.ConfigPanel()
        addressCtrl = panel.TextCtrl(address, size=(320, -1))
        tokenCtrl = panel.PasswordCtrl(token, size=(320, -1))
        verifyCtrl = panel.CheckBox(verifyCertificate, text.verify)
        entitiesCtrl = panel.TextCtrl(entities, size=(320, -1))
        attributesCtrl = panel.CheckBox(attributeChanges, text.attributes)
        eventTypesCtrl = panel.TextCtrl(eventTypes, size=(320, -1))

        connectionBox = panel.BoxedGroup(
            text.connectionBox,
            (text.address, addressCtrl),
            ("", text.addressHint),
            (text.token, tokenCtrl),
            ("", verifyCtrl),
        )
        entitiesHint = panel.StaticText(text.entitiesHint)
        entitiesHint.Wrap(320)
        eventsBox = panel.BoxedGroup(
            text.eventsBox,
            (text.entities, entitiesCtrl),
            ("", entitiesHint),
            ("", attributesCtrl),
            (text.eventTypes, eventTypesCtrl),
            ("", text.eventTypesHint),
        )
        eg.EqualizeWidths(
            connectionBox.GetColumnItems(0) + eventsBox.GetColumnItems(0)
        )
        panel.sizer.Add(connectionBox, 0, wx.EXPAND)
        panel.sizer.Add(eventsBox, 0, wx.EXPAND | wx.TOP, 10)

        def CheckAddress(event):
            try:
                WebSocketUrl(addressCtrl.GetValue())
            except ValueError:
                panel.EnableButtons(False)
            else:
                panel.EnableButtons(True)
            event.Skip()

        addressCtrl.Bind(wx.EVT_TEXT, CheckAddress)

        while panel.Affirmed():
            panel.SetResult(
                addressCtrl.GetValue(),
                tokenCtrl.GetValue(),
                verifyCtrl.GetValue(),
                entitiesCtrl.GetValue(),
                attributesCtrl.GetValue(),
                eventTypesCtrl.GetValue(),
            )


class EntityAction(eg.ActionBase):
    """Base of the actions that only need an entity."""
    service = None

    def __call__(self, entity=""):
        entities = SplitList(eg.ParseString(entity))
        if not entities:
            raise self.Exception(self.plugin.text.noEntity)
        self.plugin.CallService(self.service, entities, {})

    def Configure(self, entity=""):
        panel = eg.ConfigPanel()
        entityCtrl = self.plugin.EntityCtrl(panel, entity)
        panel.AddLine(self.plugin.text.entityLabel, entityCtrl)
        while panel.Affirmed():
            panel.SetResult(entityCtrl.GetValue())


class TurnOn(EntityAction):
    name = "Turn On"
    description = (
        "Turns on a light, switch, scene, script or any other entity that "
        "can be turned on. Separate several entities with commas."
    )
    service = "homeassistant.turn_on"


class TurnOff(EntityAction):
    name = "Turn Off"
    description = "Turns an entity off. Separate several with commas."
    service = "homeassistant.turn_off"


class Toggle(EntityAction):
    name = "Toggle"
    description = (
        "Switches an entity to the opposite state. Separate several with "
        "commas."
    )
    service = "homeassistant.toggle"


class CallService(eg.ActionBase):
    name = "Perform Action"
    description = (
        "Performs any Home Assistant action (formerly called a service), "
        "with optional data."
    )

    class text:
        service = "Action:"
        serviceHint = "For example light.turn_on"
        entity = "Entities (optional):"
        data = "Data (optional, JSON):"
        dataHint = (
            "For example {\"brightness_pct\": 50}. Text values can contain "
            "EventGhost expressions such as \"{eg.event.payload}\"."
        )
        response = "Wait for an answer and put it in eg.result"

    def __call__(self, service="", entity="", data="", returnResponse=False):
        try:
            values = ParseData(data)
        except ValueError as exc:
            raise self.Exception(str(exc)) from exc
        return self.plugin.CallService(
            eg.ParseString(service),
            SplitList(eg.ParseString(entity)),
            values,
            returnResponse,
        )

    def GetLabel(self, service="", entity="", *dummyArgs):
        label = "%s: %s" % (self.name, service)
        return "%s (%s)" % (label, entity) if entity else label

    def Configure(
        self, service="", entity="", data="", returnResponse=False
    ):
        text = self.text
        panel = eg.ConfigPanel()
        serviceCtrl = panel.TextCtrl(service, size=(320, -1))
        entityCtrl = self.plugin.EntityCtrl(panel, entity)
        dataCtrl = panel.TextCtrl(
            data, size=(320, 90), style=wx.TE_MULTILINE
        )
        hint = panel.StaticText(text.dataHint)
        hint.Wrap(320)
        responseCtrl = panel.CheckBox(returnResponse, text.response)
        AddRows(
            panel,
            (text.service, serviceCtrl),
            ("", panel.StaticText(text.serviceHint)),
            (text.entity, entityCtrl),
            (text.data, dataCtrl),
            ("", hint),
            ("", responseCtrl),
        )
        while panel.Affirmed():
            panel.SetResult(
                serviceCtrl.GetValue(),
                entityCtrl.GetValue(),
                dataCtrl.GetValue(),
                responseCtrl.GetValue(),
            )


class GetState(eg.ActionBase):
    name = "Get State"
    description = (
        "Puts the current state of an entity, or one of its attributes, "
        "in eg.result."
    )

    class text:
        attribute = "Attribute (optional):"

    def __call__(self, entity="", attribute=""):
        entityId = eg.ParseString(entity).strip()
        attribute = eg.ParseString(attribute).strip()
        client = self.plugin.GetClient()
        if not client.connected:
            raise self.Exception("Not connected to Home Assistant")
        state = client.states.get(entityId)
        if state is None:
            raise self.Exception(self.plugin.text.unknownEntity % entityId)
        if not attribute:
            return state["state"]
        try:
            return state["attributes"][attribute]
        except KeyError:
            raise self.Exception(
                self.plugin.text.unknownAttribute % (entityId, attribute)
            ) from None

    def Configure(self, entity="", attribute=""):
        panel = eg.ConfigPanel()
        entityCtrl = self.plugin.EntityCtrl(panel, entity)
        attributeCtrl = panel.TextCtrl(attribute, size=(320, -1))
        panel.AddLine(self.plugin.text.entityLabel, entityCtrl)
        panel.AddLine(self.text.attribute, attributeCtrl)
        while panel.Affirmed():
            panel.SetResult(entityCtrl.GetValue(), attributeCtrl.GetValue())


class FireEvent(eg.ActionBase):
    name = "Fire Event"
    description = (
        "Fires an event in Home Assistant, which can start an automation "
        "there. The access token must belong to an administrator."
    )

    class text:
        eventType = "Event type:"
        data = "Data (optional, JSON):"

    def __call__(self, eventType="eventghost", data=""):
        try:
            values = ParseData(data)
        except ValueError as exc:
            raise self.Exception(str(exc)) from exc
        try:
            self.plugin.GetClient().Request({
                "type": "fire_event",
                "event_type": eg.ParseString(eventType),
                "event_data": values,
            })
        except HomeAssistantError as exc:
            raise self.Exception(str(exc)) from exc

    def Configure(self, eventType="eventghost", data=""):
        panel = eg.ConfigPanel()
        eventTypeCtrl = panel.TextCtrl(eventType, size=(320, -1))
        dataCtrl = panel.TextCtrl(
            data, size=(320, 90), style=wx.TE_MULTILINE
        )
        AddRows(
            panel,
            (self.text.eventType, eventTypeCtrl),
            (self.text.data, dataCtrl),
        )
        while panel.Affirmed():
            panel.SetResult(eventTypeCtrl.GetValue(), dataCtrl.GetValue())
