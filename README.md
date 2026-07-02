# CI/CD-Demo-Projekt 🚀

Ein minimales Python-Projekt mit einer **vollautomatischen CI/CD-Pipeline** über GitHub Actions.

## Was passiert automatisch?

Bei jedem `git push` auf den `main`-Branch läuft die Pipeline durch 4 Stufen:

| Stufe | Was passiert | Werkzeug |
|-------|--------------|----------|
| 1️⃣ Lint | Code-Stil wird geprüft | flake8 |
| 2️⃣ Test | Alle Unit-Tests + Coverage | pytest |
| 3️⃣ Build | Docker-Image wird gebaut & getestet | Docker |
| 4️⃣ Deploy | Image wird in die GitHub Container Registry hochgeladen | ghcr.io |

Schlägt eine Stufe fehl (z. B. ein Test), **stoppt die Pipeline sofort** – fehlerhafter Code wird also nie deployed. Genau das ist der Sinn von CI/CD.

## Projektstruktur

```
ci-cd-demo/
├── .github/workflows/ci-cd.yml   <- Die Pipeline-Definition
├── src/calculator.py             <- Das Beispiel-Codestück
├── tests/test_calculator.py      <- Die Unit-Tests
├── requirements.txt              <- Python-Abhängigkeiten
├── Dockerfile                    <- Bauanleitung fürs Docker-Image
└── README.md
```

## Einrichtung (einmalig, ca. 5 Minuten)

1. **Neues Repository auf GitHub erstellen** (z. B. `ci-cd-demo`), ohne README anlegen.

2. **Dieses Projekt hochladen** – im Projektordner im Terminal:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: CI/CD-Pipeline"
   git branch -M main
   git remote add origin https://github.com/DEIN-USERNAME/ci-cd-demo.git
   git push -u origin main
   ```

3. **Fertig!** Öffne auf GitHub den Tab **"Actions"** – die Pipeline läuft bereits.

> Hinweis: Die Deploy-Stufe nutzt den automatischen `GITHUB_TOKEN`. Du musst **keine Secrets oder Accounts** einrichten. Falls der Push nach ghcr.io scheitert: In den Repo-Einstellungen unter *Settings → Actions → General → Workflow permissions* auf **"Read and write permissions"** stellen.

## Die Pipeline in Aktion sehen (für die Abgabe/Demo)

1. Ändere etwas am Code, z. B. füge in `src/calculator.py` eine neue Funktion hinzu:
   ```python
   def power(a: float, b: float) -> float:
       """Potenziert a hoch b."""
       return a ** b
   ```
2. Committe und pushe:
   ```bash
   git add .
   git commit -m "Neue Funktion: power"
   git push
   ```
3. Gehe auf GitHub → **Actions** und schaue live zu, wie die 4 Stufen nacheinander durchlaufen. ✅

**Bonus-Demo:** Baue absichtlich einen Fehler in einen Test ein (z. B. `assert add(2, 3) == 6`) und pushe – die Pipeline schlägt in Stufe 2 fehl und Build/Deploy werden übersprungen. Das zeigt perfekt, wie CI/CD fehlerhaften Code abfängt.

## Lokal testen (optional)

```bash
pip install -r requirements.txt
flake8 src/ tests/ --max-line-length=100   # Lint
pytest tests/ -v --cov=src                 # Tests
```
