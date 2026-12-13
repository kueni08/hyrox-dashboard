# Hyrox Trainingscoach

Trainings-App als Claude-Artifact: https://claude.ai/artifact/4fUDpHS6d2dQxerSb5y9X9

| Datei | Inhalt |
|---|---|
| `index.html` | Die App (Seite, Styles, Logik). Wird als Artifact veröffentlicht. |
| `build_plan.py` → `plan.json` | Strukturierter Trainingsplan bis HYROX Basel. Plan ändern heisst: Skript anpassen, ausführen, neu veröffentlichen. |
| `exercises.json` | Übungsbibliothek: Technik, typische Fehler, Video-Suche, Technik-Link. |
| `demos.json` | Animierte Bewegungs-Skizzen: Schlüsselposen pro Übung (Hüfte, Füsse, Hände), gezeichnet von `HXDemo` in `index.html`. |
| `build_seed.py` | Baut die Start-Daten aus dem alten Kraft-Tracker und aus `../log.json`. |

Einträge (Sätze, Zeiten, Notizen) liegen in der Datenbank des Artifacts, Sammlung `logs`, ein Dokument pro Einheit.
Eigene Clips zu Übungen liegen als Artifact-Assets, die Zuordnung in der Sammlung `media`.
