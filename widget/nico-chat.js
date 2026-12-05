/**
 * Nico-Chat-Widget für die SwiftTrans Firmenwebsite.
 *
 * Einbindung: Dieses Script vor </body> einbinden:
 *   <script src="/js/nico-chat.js"></script>
 *
 * Optional vor dem Script konfigurieren:
 *   <script>window.NICO_CHAT_URL = "https://chat.mistral.ai/managed-agents/nico?...";</script>
 *   <script>window.NICO_CHAT_TITLE = "Nico – Ihr Assistent";</script>
 */
(function () {
  "use strict";

  var NICO_URL =
    window.NICO_CHAT_URL ||
    "https://chat.mistral.ai/managed-agents/nico?source=agents_api&shareContext=%7B%22organizationId%22%3A%22d9ea83b9-15b7-4e6d-84dd-ec51ac1bc8bf%22%2C%22workspaceId%22%3A%22876d9e00-8352-4b68-9b0c-b526a01a1d6c%22%7D";
  var TITEL = window.NICO_CHAT_TITLE || "Nico – interner Assistent";

  var style = document.createElement("style");
  style.textContent = [
    "#nico-chat-btn{position:fixed;right:24px;bottom:24px;z-index:99999;width:64px;height:64px;border-radius:50%;",
    "background:#0b3d6e;color:#fff;border:none;cursor:pointer;box-shadow:0 4px 16px rgba(0,0,0,.3);",
    "font-size:26px;display:flex;align-items:center;justify-content:center}",
    "#nico-chat-btn:hover{background:#12518f}",
    "#nico-chat-panel{position:fixed;right:24px;bottom:100px;z-index:99999;width:420px;max-width:calc(100vw - 32px);",
    "height:600px;max-height:calc(100vh - 140px);background:#fff;border-radius:12px;overflow:hidden;",
    "box-shadow:0 8px 32px rgba(0,0,0,.35);display:none;flex-direction:column}",
    "#nico-chat-panel.open{display:flex}",
    "#nico-chat-head{background:#0b3d6e;color:#fff;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;font-family:sans-serif}",
    "#nico-chat-head strong{font-size:14px}",
    "#nico-chat-head button{background:none;border:none;color:#fff;font-size:18px;cursor:pointer}",
    "#nico-chat-frame{flex:1;border:none;width:100%}",
    "#nico-chat-fallback{padding:8px 12px;font-family:sans-serif;font-size:12px;background:#f2f5f9}",
    "#nico-chat-fallback a{color:#0b3d6e}",
    "@media (max-width:480px){#nico-chat-panel{right:16px;bottom:96px}}"
  ].join("");
  document.head.appendChild(style);

  var panel = document.createElement("div");
  panel.id = "nico-chat-panel";
  panel.innerHTML =
    '<div id="nico-chat-head"><strong>' + TITEL + '</strong>' +
    '<button id="nico-chat-close" aria-label="Schliessen">&#10005;</button></div>' +
    '<iframe id="nico-chat-frame" title="' + TITEL + '" src="' + NICO_URL + '" allow="clipboard-write"></iframe>' +
    '<div id="nico-chat-fallback">Chat wird nicht angezeigt? ' +
    '<a href="' + NICO_URL + '" target="_blank" rel="noopener">In neuem Fenster öffnen</a></div>';

  var btn = document.createElement("button");
  btn.id = "nico-chat-btn";
  btn.setAttribute("aria-label", "Chat mit Nico öffnen");
  btn.textContent = "💬";

  function toggle() {
    panel.classList.toggle("open");
  }
  btn.addEventListener("click", toggle);
  panel.querySelector("#nico-chat-close").addEventListener("click", function () {
    panel.classList.remove("open");
  });

  document.body.appendChild(panel);
  document.body.appendChild(btn);
})();
