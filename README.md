# Nico – interner Assistent der SwiftTrans Logistik AG (fiktiv)

Nico beantwortet Fragen von Mitarbeitenden zu Kunden, Sendungen und Firmenregeln
ausschliesslich anhand der SwiftTrans-Testdaten im Ordner `data/`:

- `data/kunden.csv` – Kundenliste (15 Kunden, K-1001 bis K-1015)
- `data/sendungen.csv` – Sendungsliste (60 Sendungen, S-26001 bis S-26060)
- `data/firmeninfo.md` – Firmeninfo (Dienstleistungen, Servicestufen, Verzögerungsregeln, Kontakte)

Die Daten werden beim Start in die Anweisungen des Agenten eingebettet; Nico nutzt
keine Custom-Tools und läuft daher als Konfigurations-Agent ohne Docker-Build.

## Verhalten

- Antworten nur anhand dieser drei Dokumente.
- Fehlende Information: «Dazu habe ich keine Daten.» – es wird nichts erfunden.
- Jede Antwort nennt die relevante Sendungs- oder Kundennummer.
- Kurz, sachlich, auf Deutsch, ohne Selbstbezug.

## Lokal ausführen

```bash
echo 'MISTRAL_API_KEY=<key>' > .env
uv run agents chat
```

## Deployment

Verwendetes Modell: `mistral-medium-latest` (`mistral-large-4` ist im Abo-Tarif
des Keys nicht verfügbar).

**Serve (ohne GitHub, läuft solange der Prozess läuft):**

```bash
uv run --env-file .env agents serve
```

Registriert den Agenten `nico` im Workspace und gibt einen Chat-Link.

**Managed Deploy (dauerhaft in Studio):** `agents deploy` der SDK-Version 1.1.3
verlangt zwingend einen GitHub-Origin-Remote mit gepushtem Commit (Prüfung in
`resolve_git_context`, auch für Build-freie Agenten). Dafür: GitHub-Connector
verbinden, Repo erstellen, pushen, dann:

```bash
uv run --env-file .env agents deploy
```

Bei Datenänderungen: `data/` aktualisieren und erneut deployen/serve starten.
