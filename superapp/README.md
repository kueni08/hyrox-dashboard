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

## Videos in der App

Gefilmte Videos liegen als Artifact-Assets und sind über die Sammlung `media` den Übungen zugeordnet, jeweils mit Quellenangabe.

| Übung | Video | Urheber | Lizenz |
|---|---|---|---|
| Kniebeuge | [Squat – exercise demonstration video](https://commons.wikimedia.org/wiki/File:Squat_-_exercise_demonstration_video.webm) | FitnessScape | CC BY 3.0 |
| Kreuzheben | [Deadlift – exercise demonstration video](https://commons.wikimedia.org/wiki/File:Deadlift_-_exercise_demonstration_video.webm) | FitnessScape | CC BY 3.0 |
| Latzug | [Lat pulldown exercise demonstration](https://commons.wikimedia.org/wiki/File:Lat_pulldown_exercise_demonstration.webm) | Your Move | CC BY-SA 4.0 |
