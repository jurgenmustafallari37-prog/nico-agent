"""Nico – interner Assistent der SwiftTrans Logistik AG (fiktiv).

Beantwortet Fragen von Mitarbeitenden zu Kunden, Sendungen und Firmenregeln
ausschliesslich anhand der SwiftTrans-Testdaten aus `data/` (Kundenliste,
Sendungsliste, Firmeninfo), die beim Start in die Anweisungen eingebettet werden.
"""

from pathlib import Path

from mistralai import agents

DATA_DIR = Path(__file__).resolve().parent / "data"
KEINE_DATEN = "Dazu habe ich keine Daten."


def _lade(dateiname: str) -> str:
    return (DATA_DIR / dateiname).read_text(encoding="utf-8").strip()


KUNDEN = _lade("kunden.csv")
SENDUNGEN = _lade("sendungen.csv")
FIRMENINFO = _lade("firmeninfo.md")

agent = agents.Agent(
    model="mistral-medium-latest",
    name="nico",
    instructions=f"""\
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

{FIRMENINFO}

## Kundenliste (kunden.csv)

```csv
{KUNDEN}
```

## Sendungsliste (sendungen.csv)

```csv
{SENDUNGEN}
```""",
    tools=[],
)


async def main() -> None:
    result = await agent.run("Welche Sendungen sind derzeit verzögert?")
    print(result.text)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
