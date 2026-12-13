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
| Beinpresse | [Woman using a leg press machine in the gym](https://mixkit.co/free-stock-video/woman-using-a-leg-press-machine-in-the-gym-100520/) | Mixkit | Mixkit Free License |
| Lockerer Lauf, Laufintervalle | [People running on treadmills at the gym](https://mixkit.co/free-stock-video/people-running-on-treadmills-at-the-gym-100530/) | Mixkit | Mixkit Free License |
| Rudern am Kabel | [Man exercising on a rowing machine in the gym](https://mixkit.co/free-stock-video/man-exercising-on-a-rowing-machine-in-the-gym-100550/) | Mixkit | Mixkit Free License |
| Wall Balls | [Athletic woman working out throwing a weighted ball](https://mixkit.co/free-stock-video/athletic-woman-working-out-throwing-a-weighted-ball-44425/) | Mixkit | Mixkit Free License |
| Bike Z2 | [A young athletic man pedaling on a stationary bike](https://mixkit.co/free-stock-video/a-young-athletic-man-pedaling-on-a-stationary-bike-against-50984/) | Mixkit | Mixkit Free License |
| Sandbag Lunges (ohne Sandbag gezeigt) | [A young woman doing lunges at the gym](https://mixkit.co/free-stock-video/a-young-woman-clad-in-snugly-black-sportswear-doing-lunges-52112/) | Mixkit | Mixkit Free License |
| Thruster (mit Kurzhanteln, von unten gefilmt) | [A strong muscular man with dumbbells](https://mixkit.co/free-stock-video/a-strong-shirtless-muscular-man-doing-lunges-with-dumbbells-on-52098/) | Mixkit | Mixkit Free License |
| Thruster (mit Ball gezeigt) | [Woman doing squats](https://mixkit.co/free-stock-video/woman-doing-squats-752/) | Mixkit | Mixkit Free License |
| Rudern am Kabel (Seitenansicht) | [Two people working out](https://mixkit.co/free-stock-video/two-people-working-out-1318/) | Mixkit | Mixkit Free License |
| Erg locker (Air Bike gezeigt) | [Young woman using an air bike in her workout](https://mixkit.co/free-stock-video/young-woman-using-an-air-bike-in-her-workout-40249/) | Mixkit | Mixkit Free License |
| Warm-up | wie Lockerer Lauf | Mixkit | Mixkit Free License |
| Farmers Carry (mit einer Kettlebell gezeigt) | [Kettlebell Farmer Walks](https://commons.wikimedia.org/wiki/File:Kettlebell_Farmer_Walks.webm) | Taco fleur | CC BY-SA 4.0 |
| Burpee Broad Jumps (Burpee-Teil gezeigt) | [CrossFit Burpee](https://commons.wikimedia.org/wiki/File:CrossFit_Burpee.webm) | Taco fleur | CC BY-SA 4.0 |

Ohne gefilmtes Video (keine frei nutzbare Quelle gefunden; geprüft: Wikimedia Commons, Mixkit, Coverr, archive.org): Sled Push, Sled Pull, SkiErg, RowErg, Hip Thrust, Rumänisches Kreuzheben, Bulgarian Split Squat, Step-up, Wadenheben, Spanish Squat, Steigerungsläufe. Diese Übungen zeigen die Animation und einen YouTube-Link; eigene Clips lassen sich in der App pro Übung hochladen.

## Geprüft

- Artifact-Anzeige in der Sitzung (Emulator), 400×650 und 1200×800: Laden, Eintragen, Speichern, Video in der Einheit, Neuladen.
- Chromium mit Geräteprofil «Pixel 7» (Touch, mobile Kennung): Bedienung per Tippen, Gewicht eintragen, alle 15 Übungen mit Video laden ihr Video, kein seitliches Scrollen.
- Installations-Knopf gegen eine nachgebildete Desktop-Schnittstelle (Zustand `available` → `installed`).
- Nicht geprüft: echtes Handy, Claude-App auf dem Handy, echte Installation in der Claude-Desktop-App, Safari.
