# Nico-Webinterface – schlankes Image ohne Build-Schritte.
# Nur Python-Stdlib: keine pip-Installation noetig.
FROM python:3.12-slim

WORKDIR /app

# Nur das noetige kopieren. Die Testdaten liegen mit im Bild.
COPY app.py index.html ./
COPY data/ ./data/

# Container laeuft nicht als root
RUN useradd --create-home --shell /usr/sbin/nologin nico && chown -R nico:nico /app
USER nico

ENV PORT=8000
EXPOSE 8000

# MISTRAL_API_KEY wird beim Start als Umgebungsvariable uebergeben (nicht einbacken!)
CMD ["python3", "app.py"]
