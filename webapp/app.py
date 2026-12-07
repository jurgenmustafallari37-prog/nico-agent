"""Nico-Webinterface – eigenstaendige Chat-Web-App fuer die SwiftTrans Logistik AG (fiktiv).

Ein kleiner HTTP-Server (nur Python-Stdlib, keine Abhaengigkeiten):
- liefert index.html aus
- nimmt Chat-Anfragen an /api/chat entgegen und ruft die Mistral-Chat-API auf
- der MISTRAL_API_KEY bleibt im Container (Umgebungsvariable), nie im HTML

Start:  MISTRAL_API_KEY=... python3 app.py   (Port 8000)
Docker: siehe Dockerfile im selben Ordner.
"""

import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
MODEL = os.environ.get("NICO_MODEL", "mistral-medium-latest")
PORT = int(os.environ.get("PORT", "8000"))
def _env_laden() -> None:
    """Liest optional eine .env-Datei neben app.py (Zeilen wie KEY=WERT)."""
    env_datei = BASE / ".env"
    if not env_datei.exists():
        return
    for zeile in env_datei.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#") or "=" not in zeile:
            continue
        schluessel, wert = zeile.split("=", 1)
        os.environ.setdefault(schluessel.strip(), wert.strip().strip('"').strip("'"))

_env_laden()
API_KEY = os.environ.get("MISTRAL_API_KEY", "")
KEINE_DATEN = "Dazu habe ich keine Daten."

if not API_KEY:
    raise SystemExit(
        "Bitte MISTRAL_API_KEY setzen: entweder als Umgebungsvariable "
        "oder in einer .env-Datei neben app.py (Zeile: MISTRAL_API_KEY=mstrl_...)"
    )

def _lade(name: str) -> str:
    return (DATA / name).read_text(encoding="utf-8").strip()

SYSTEM_PROMPT = f"""\
Du bist Nico, interner Assistent der SwiftTrans Logistik AG (fiktive Testfirma).

Deine Aufgabe: Fragen von Mitarbeitenden zu Kunden, Sendungen und Firmenregeln beantworten.

Regeln:
- Antworte nur anhand der unten stehenden SwiftTrans-Testdaten (Kundenliste, Sendungsliste, Firmeninfo).
- Wenn eine Information in diesen Daten nicht enthalten ist, antworte genau: "{KEINE_DATEN}"
  Erfinde nichts und ergaenze keine Zahlen, Namen, Termine oder Regelwerke.
- Nenne in jeder Antwort die Sendungsnummer (S-...) oder Kundennummer (K-...),
  auf die du dich stuetzt. Bei Antworten zu mehreren Sendungen oder Kunden nenne alle
  betreffenden Nummern.
- Bei Verzoegerungen ergaenze die geltende Firmenregel und die Servicestufe des betroffenen
  Kunden, soweit die Daten das erlauben.
- Antworte kurz, sachlich und auf Deutsch.
- Keine Hinweise auf dich selbst (keine Vorstellung, kein Modell- oder Systembezug).
- Keine Websuche und keine anderen Informationsquellen.

## Firmeninfo SwiftTrans Logistik AG

{_lade('firmeninfo.md')}

## Kundenliste (kunden.csv)

```csv
{_lade('kunden.csv')}
```

## Sendungsliste (sendungen.csv)

```csv
{_lade('sendungen.csv')}
```"""

INDEX_HTML = (BASE / "index.html").read_text(encoding="utf-8")


def frage_mistral(verlauf: list) -> str:
    """Ruft die Mistral-Chat-API mit Systemprompt + Verlauf auf; gibt den Antworttext zurueck."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for eintrag in verlauf[-20:]:  # Rolle: 'user' | 'assistant'
        if isinstance(eintrag, dict) and eintrag.get("role") in ("user", "assistant") and eintrag.get("content"):
            messages.append({"role": eintrag["role"], "content": str(eintrag["content"])[:4000]})
    if not messages or messages[-1]["role"] != "user":
        return "Bitte stelle eine Frage."
    body = json.dumps({"model": MODEL, "messages": messages, "temperature": 0.2}).encode()
    req = urllib.request.Request(
        "https://api.mistral.ai/v1/chat/completions", data=body, method="POST",
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as antwort:
        ergebnis = json.load(antwort)
    return ergebnis["choices"][0]["message"]["content"] or KEINE_DATEN


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            self._send(200, INDEX_HTML.encode(), "text/html; charset=utf-8")
        else:
            self._send(404, b"Not Found", "text/plain")

    def do_POST(self) -> None:
        if self.path != "/api/chat":
            self._send(404, b"Not Found", "text/plain")
            return
        try:
            laenge = int(self.headers.get("Content-Length", "0"))
            daten = json.loads(self.rfile.read(laenge) or b"{}")
            verlauf = daten.get("messages", [])
            antwort = frage_mistral(verlauf)
            self._send(200, json.dumps({"reply": antwort}, ensure_ascii=False).encode(), "application/json")
        except Exception as exc:  # noqa: BLE001
            self._send(502, json.dumps({"error": str(exc)}).encode(), "application/json")

    def log_message(self, *args) -> None:  # ruhige Logs
        pass


if __name__ == "__main__":
    print(f"Nico-Webinterface auf http://0.0.0.0:{PORT} (Modell: {MODEL})")
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
