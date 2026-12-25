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
| Sled Push | [Intense sled push competition at indoor event](https://www.pexels.com/video/intense-sled-push-competition-at-indoor-event-41618894/) | Zain Alabdeen Hammoudi | Pexels License |
| RowErg | [Man pulling a rowing machine](https://www.pexels.com/video/man-pulling-a-rowing-machine-6547818/) | Andres Ayrton | Pexels License |
| Step-up | [A woman doing a step up and down exercise](https://www.pexels.com/video/a-woman-doing-a-step-up-and-down-exercise-6739968/) | Mikhail Nilov | Pexels License |
| Step-up (mit Kurzhanteln) | [A woman doing weighted box step-ups](https://www.pexels.com/video/a-woman-doing-weighted-box-step-ups-8402107/) | RDNE Stock project | Pexels License |
| Wadenheben | [Intense calf workout in gym setting](https://www.pexels.com/video/intense-calf-workout-in-gym-setting-32115656/) | Gaurav Kumar | Pexels License |
| Rumänisches Kreuzheben (Hüftbeuge bis zum Boden gezeigt) | [A woman lifting a barbell](https://www.pexels.com/video/a-woman-lifting-a-barbell-7674502/) | cottonbro studio | Pexels License |
| Steigerungsläufe (Antritt auf der Bahn gezeigt) | [A male athlete running at a track](https://www.pexels.com/video/a-male-athlete-running-at-a-track-8533476/) | KoolShooters | Pexels License |
| Hip Thrust | [Man, Gym, Barbell, Hip-Thrust](https://pixabay.com/videos/man-gym-barbell-hip-thrust-66367/) | tixonov_valentin | Pixabay Content License |
| Bulgarian Split Squat | [Woman, Athlete, Bulgarian-Split-Squat](https://pixabay.com/videos/woman-athlete-bulgarian-split-squat-327412/) | u_kxgnw6g0jw | Pixabay Content License |
| ISO · Leg Extension (Gerät und Bewegung, beidbeinig gezeigt) | [Focused Workout with Leg Extension Machine](https://www.pexels.com/video/focused-workout-with-leg-extension-machine-36539451/) | NoomaN YolchU | Pexels License |
| Sled Pull (Wettkampf, vom Schlitten aus gefilmt, Schlitten nicht im Bild) | [Intense Rope Workout by Muscular Man in Gym](https://www.pexels.com/video/intense-rope-workout-by-muscular-man-in-gym-41618576/) | Zain Alabdeen Hammoudi | Pexels License |
| Rennen / Simulation (derselbe Wettkampf-Clip wie beim Sled Push) | [Intense sled push competition at indoor event](https://www.pexels.com/video/intense-sled-push-competition-at-indoor-event-41618894/) | Zain Alabdeen Hammoudi | Pexels License |

Ohne gefilmtes Video (keine frei nutzbare Quelle gefunden; geprüft: Wikimedia Commons, Mixkit, Coverr, Pexels, Pixabay, archive.org; YouTube lässt sich im Artifact nicht einbetten, weil die Seite fremde Rahmen sperrt): SkiErg und Spanish Squat / Wandsitz. Dort stehen Bilder statt Videos, dazu die Animation und ein YouTube-Link. Eigene Clips lassen sich in der App pro Übung hochladen. Im Studio ersetzt die ISO an der Leg Extension (mit Video) den Wandsitz.

| Übung | Bild | Urheber | Lizenz |
|---|---|---|---|
| SkiErg (Mitte des Zugs, Ausschnitt) | [Third Annual Guardian Arena, Day 2](https://commons.wikimedia.org/wiki/File:Third_Annual_Guardian_Arena-_Day_2_(9467328).jpg) | U.S. Space Force, Gwendolyn Kurzen | Public domain |
| SkiErg (Ende des Zugs) | [CrossFit workout on SkiErg](https://commons.wikimedia.org/wiki/File:CrossFit_workout_on_SkiErg_DSC1807.jpg) | Kiet Le | CC BY 2.0 |
| Wandsitz (Zeichnung, zugeschnitten, weisser Hintergrund) | [Airline position](https://commons.wikimedia.org/wiki/File:Airline_position.svg) | Evan Mason | CC BY-SA 4.0 |

## Geprüft

- Artifact-Anzeige in der Sitzung (Emulator), 400×650 und 1200×800: Laden, Eintragen, Speichern, Video in der Einheit, Neuladen.
- Chromium mit Geräteprofil «Pixel 7» (Touch, mobile Kennung): Bedienung per Tippen, Gewicht eintragen, alle 23 Übungen mit Video laden ihr Video, kein seitliches Scrollen.
- Installations-Knopf gegen eine nachgebildete Desktop-Schnittstelle (Zustand `available` → `installed`).
- Nicht geprüft: echtes Handy, Claude-App auf dem Handy, echte Installation in der Claude-Desktop-App, Safari.
