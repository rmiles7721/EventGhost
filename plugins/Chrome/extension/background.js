// Connects to the Chrome plugin of EventGhost on this PC.
"use strict";

let socket = null;
let accepted = false;

async function connect() {
  if (socket && socket.readyState <= WebSocket.OPEN) return;
  const { port, key } = await chrome.storage.local.get(["port", "key"]);
  if (!port || !key || (socket && socket.readyState <= WebSocket.OPEN)) return;
  const current = new WebSocket(`ws://127.0.0.1:${port}/`);
  socket = current;
  accepted = false;
  current.onopen = () => current.send(JSON.stringify({ key }));
  current.onmessage = async ({ data }) => {
    const message = JSON.parse(data);
    if (message.accepted) {
      accepted = true;
      chrome.storage.session.set({ status: "Connected to EventGhost" });
      return;
    }
    const answer = { id: message.id };
    try {
      answer.result = (await run(message)) ?? null;
    } catch (error) {
      answer.error = String(error.message || error);
    }
    if (current.readyState === WebSocket.OPEN) {
      current.send(JSON.stringify(answer));
    }
  };
  current.onclose = ({ code }) => {
    if (socket !== current) return;
    socket = null;
    accepted = false;
    chrome.storage.session.set({
      status: code === 4001 ? "EventGhost refused the key" : "Not connected",
    });
  };
}

function sendEvent(name, data) {
  if (accepted && socket.readyState === WebSocket.OPEN) {
    socket.send(JSON.stringify({ event: name, data }));
  }
}

async function findTab(text) {
  if (!text) {
    const [tab] = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
    if (!tab) throw new Error("No tab is open");
    return tab;
  }
  const wanted = text.toLowerCase();
  const tab = (await chrome.tabs.query({})).find(
    (item) =>
      (item.url || "").toLowerCase().includes(wanted) ||
      (item.title || "").toLowerCase().includes(wanted)
  );
  if (!tab) throw new Error(`No tab contains ${text}`);
  return tab;
}

async function activate(tab) {
  await chrome.tabs.update(tab.id, { active: true });
  await chrome.windows.update(tab.windowId, { focused: true });
}

// Runs inside the page
function playPause() {
  const media = [...document.querySelectorAll("video, audio")];
  const playing = media.filter((item) => !item.paused && !item.ended);
  if (playing.length) {
    playing.forEach((item) => item.pause());
    return "paused";
  }
  const next = media.find((item) => item.currentTime > 0) || media[0];
  if (!next) return null;
  next.play();
  return "playing";
}

async function run(message) {
  if (message.command === "list") {
    return (await chrome.tabs.query({})).map((tab) => ({
      id: tab.id,
      url: tab.url,
      title: tab.title,
      active: tab.active,
      muted: tab.mutedInfo?.muted ?? false,
      audible: tab.audible ?? false,
    }));
  }
  if (message.command === "open") {
    if (message.reuse) {
      const open = (await chrome.tabs.query({})).find(
        (tab) => tab.url === message.url || tab.url === message.url + "/"
      );
      if (open) return activate(open);
    }
    if ((await chrome.windows.getAll({ windowTypes: ["normal"] })).length) {
      await activate(await chrome.tabs.create({ url: message.url }));
    } else {
      await chrome.windows.create({ url: message.url });
    }
    return;
  }
  const tab = await findTab(message.tab);
  switch (message.command) {
    case "activate":
      return activate(tab);
    case "close":
      return chrome.tabs.remove(tab.id);
    case "reload":
      return chrome.tabs.reload(tab.id);
    case "back":
      return chrome.tabs.goBack(tab.id);
    case "forward":
      return chrome.tabs.goForward(tab.id);
    case "mute":
      await chrome.tabs.update(tab.id, { muted: !tab.mutedInfo?.muted });
      return;
    case "playpause": {
      const allowed = await chrome.permissions.contains({
        origins: ["http://*/*", "https://*/*"],
      });
      if (!allowed) {
        throw new Error("Allow media control in the extension's options first");
      }
      const results = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: playPause,
      });
      if (!results[0]?.result) throw new Error("The page has no video or music");
      return results[0].result;
    }
    default:
      throw new Error(`Unknown command ${message.command}`);
  }
}

function hostOf(tab) {
  try {
    const url = new URL(tab.url);
    return url.protocol.startsWith("http") ? url.hostname : null;
  } catch {
    return null;
  }
}

function describe(tab) {
  return { id: tab.id, url: tab.url, title: tab.title };
}

chrome.tabs.onUpdated.addListener((tabId, change, tab) => {
  const host = hostOf(tab);
  if (change.status === "complete" && host) {
    sendEvent(`PageLoaded.${host}`, describe(tab));
  }
});

chrome.tabs.onActivated.addListener(async ({ tabId }) => {
  const tab = await chrome.tabs.get(tabId).catch(() => null);
  const host = tab && hostOf(tab);
  if (host) sendEvent(`TabActivated.${host}`, describe(tab));
});

chrome.tabs.onRemoved.addListener((tabId) => sendEvent("TabClosed", { id: tabId }));

chrome.storage.onChanged.addListener((changes, area) => {
  if (area !== "local") return;
  const old = socket;
  socket = null;
  accepted = false;
  if (old) old.close();
  connect();
});

// Chrome stops an extension after 30 idle seconds. A message keeps it running
// while EventGhost is there; the alarm looks for EventGhost again otherwise.
setInterval(() => {
  if (accepted && socket.readyState === WebSocket.OPEN) socket.send("{}");
  else connect();
}, 20000);
chrome.alarms.create("connect", { periodInMinutes: 0.5 });
chrome.alarms.onAlarm.addListener(connect);
chrome.runtime.onStartup.addListener(connect);
chrome.runtime.onInstalled.addListener(connect);
connect();
