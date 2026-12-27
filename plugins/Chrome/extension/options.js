"use strict";

const get = (id) => document.getElementById(id);
const pages = { origins: ["http://*/*", "https://*/*"] };

async function showMedia() {
  const allowed = await chrome.permissions.contains(pages);
  get("media").textContent = allowed ? "Stop allowing media control" : "Allow media control";
  get("media").onclick = async () => {
    await (allowed ? chrome.permissions.remove(pages) : chrome.permissions.request(pages));
    showMedia();
  };
}

chrome.storage.local.get({ port: 18765, key: "" }).then(({ port, key }) => {
  get("port").value = port;
  get("key").value = key;
});
chrome.storage.session.get({ status: "Not connected" }).then(({ status }) => {
  get("status").textContent = status;
});
chrome.storage.session.onChanged.addListener(({ status }) => {
  if (status) get("status").textContent = status.newValue;
});
get("form").addEventListener("submit", (event) => {
  event.preventDefault();
  chrome.storage.local.set({ port: Number(get("port").value), key: get("key").value.trim() });
});
showMedia();
