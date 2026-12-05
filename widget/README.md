# Nico-Chat-Widget für die Firmenwebsite

Einbindbarer Chat (schwebender Button unten rechts), der Nico in einem
Panel über der Website anzeigt.

## Dateien

- `nico-chat.js` – das Widget (selbstgenügend, keine Abhängigkeiten)
- `demo.html` – Demoseite zum lokalen Testen (`python3 -m http.server` im Ordner `widget/`, dann http://localhost:8000/demo.html)

## Einbindung

1. `nico-chat.js` auf den Webserver legen, z. B. nach `/js/nico-chat.js`
2. Auf allen Seiten (oder im zentralen Footer-Template) **vor `</body>`** einfügen:

```html
<script src="/js/nico-chat.js"></script>
```

Das reicht. Standard-Titel («Nico – interner Assistent») und Chat-URL sind im Script gesetzt.

## Konfiguration (optional)

Vor dem Widget-Script lassen sich URL und Titel überschreiben:

```html
<script>
  window.NICO_CHAT_URL = "https://chat.mistral.ai/managed-agents/nico?source=agents_api&shareContext=...";
  window.NICO_CHAT_TITLE = "Nico – Ihr Logistik-Assistent";
</script>
<script src="/js/nico-chat.js"></script>
```

## Verhalten

- Klick auf 💬 öffnet/schliesst das Chat-Panel (420 × 600 px, mobil angepasst)
- Zeigt die Nico-Chat-Seite in einem iframe
- Falls die Plattform das Einbetten verhindert (X-Frame-Options/CSP), erscheint unten im
  Panel automatisch der Link «In neuem Fenster öffnen»

## Wichtige Hinweise

- **Der Chat funktioniert nur, solange der Nico-Worker läuft.** Aktuell läuft er im
  Serve-Modus (`agents serve`) in der Sandbox dieser Vibe-Session. Für den
  Dauerbetrieb muss der Worker dauerhaft laufen (Managed Deployment – benötigt
  ein angehobenes Abo-Limit – oder ein eigener Server mit `uv run agents serve`).
- Das Embedding greift nur, wenn `chat.mistral.ai` iframes erlaubt; der
  Fallback-Link deckt den gegenteiligen Fall ab. Vor dem Rollout einmal im
  Browser auf der echten Website testen.
- Der Chat-Link enthält einen `shareContext` mit Organisation/Workspace. Wenn der
  Link nur für interne Mitarbeitende gedacht ist, das Widget nur auf internen
  Seiten einbinden.
