# Nico-Webinterface (Docker)

Eigenstaendige Chat-Web-App fuer den Nico-Bot – gleiches Prinzip wie eine
klassische Docker+HTML-Loesung: Der Container stellt eine HTML-Seite bereit
und beantwortet Chat-Anfragen serverseitig ueber die Mistral-API.

**Wichtig:** Der `MISTRAL_API_KEY` bleibt im Container (Umgebungsvariable) –
er steht nie im HTML und gelangt nie in den Browser.

## Dateien

- `app.py` – HTTP-Server (nur Python-Stdlib, keine Abhaengigkeiten): liefert `index.html`, Endpoint `POST /api/chat`
- `index.html` – Chat-Oberflaeche (Header, Nachrichtenverlauf, Eingabefeld)
- `data/` – SwiftTrans-Testdaten (werden beim Start in den Systemprompt eingebettet)
- `Dockerfile` – schlankes Python-3.12-Image

## Lokal starten (ohne Docker)

```bash
cd webapp
MISTRAL_API_KEY=<dein-key> python3 app.py
# -> http://localhost:8000
```

## Mit Docker starten

```bash
cd webapp
docker build -t nico-web .
docker run -d --name nico-web -p 8000:8000 -e MISTRAL_API_KEY=<dein-key> nico-web
# -> http://localhost:8000
```

Log ansehen / stoppen:

```bash
docker logs -f nico-web
docker stop nico-web && docker rm nico-web
```

## Konfiguration (Umgebungsvariablen)

| Variable   | Default                 | Bedeutung                          |
|------------|-------------------------|------------------------------------|
| `MISTRAL_API_KEY` | – (Pflicht)      | Mistral API-Key                    |
| `NICO_MODEL`      | `mistral-medium-latest` | Modell                             |
| `PORT`            | `8000`            | Port im Container                  |

## Verhalten (identisch zum Agenten Nico)

- Antworten nur anhand der SwiftTrans-Testdaten (15 Kunden, 60 Sendungen, Firmeninfo)
- Fehlende Information -> «Dazu habe ich keine Daten.» (nichts erfunden)
- Jede Antwort nennt die relevante S-/K-Nummer
- Kurzer, sachlicher Stil auf Deutsch

## Sicherheit

- Key nur serverseitig im Container – nie ins HTML einsetzen
- Fuer den Einsatz im Firmennetz: Container hinter Reverse Proxy / HTTPS betreiben
- Den Key nicht direkt in der Shell-History hinterlassen; besser eine `.env`-Datei
  mit `docker run --env-file .env` uebergeben
