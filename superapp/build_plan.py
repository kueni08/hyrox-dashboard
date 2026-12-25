#!/usr/bin/env python3
"""Erzeugt superapp/plan.json: strukturierter Trainingsplan 13.12.2026 bis HYROX Basel und CRUX Winter Ultra (27.02.2027)."""
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WD = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def it(ex, sets=1, target="", fields=(), rest=0, load="", note="", metric=None, label=None):
    d = {"ex": ex, "sets": sets, "target": target, "fields": list(fields)}
    if rest:
        d["rest"] = rest
    if load:
        d["load"] = load
    if note:
        d["note"] = note
    if metric:
        d["metric"] = metric
    if label:
        d["label"] = label
    return d


def block(title, items, note="", rounds=0, rest=0):
    b = {"title": title, "items": items}
    if note:
        b["note"] = note
    if rounds:
        b["rounds"] = rounds
        for i in items:
            i["sets"] = rounds
    if rest:
        b["rest"] = rest
    return b


KNIE = "Knie: Schmerz höchstens 3/10 und am Morgen danach nicht schlechter. Sonst nächstes Mal 10 % weniger Last."
WBR = "Volle Hocktiefe, Satzplan halten, Pausen etwa 3 Atemzüge."


def iso(sets=3, note="Bist du im Studio: stattdessen die Leg Extension halten, ein Bein, 45 s, Beine im Wechsel."):
    return block("Sehne vorbereiten", [it("spanish-squat", sets, "45 s halten", rest=60, note=note)])


# Übungen, die ein Studio voraussetzen: an diesen Tagen ISO an der Leg Extension statt Wandsitz.
STUDIO = {"squat", "leg-press", "rdl", "deadlift", "step-up", "bss", "hip-thrust", "latpull", "row", "calf-raise",
          "wallball", "sled-push", "sled-pull", "sandbag-lunge", "farmers", "skierg", "rowerg", "bbj"}
LEGEXT_NOTE = ("Streng ein Bein, Knie etwa 60° gebeugt, Gewicht ruhig halten. Rechts zuerst, dann links: das andere Bein ist die Pause. "
               "Eingetragen wird das Gewicht des rechten Beins. Start etwa 25–30 kg, dann steigern. "
               "Gewicht so, dass die letzten 10 s deutlich anstrengend sind, Schmerz höchstens 3/10. "
               "Gerät besetzt: Spanish Squat oder Wandsitz, 45 s.")


def studio_iso(d):
    """Ersetzt im Block «Sehne vorbereiten» den Wandsitz durch die Leg Extension, wenn der Tag im Studio stattfindet."""
    if not {i["ex"] for b in d["blocks"] for i in b["items"]} & STUDIO:
        return
    for b in d["blocks"]:
        if b["title"] != "Sehne vorbereiten":
            continue
        for n, i in enumerate(b["items"]):
            if i["ex"] == "spanish-squat":
                b["items"][n] = it("iso-legext", 4 if i["sets"] >= 3 else i["sets"], "45 s halten pro Bein", ["w"], 30,
                                   note=LEGEXT_NOTE)


def warm(txt="10 min locker"):
    return block("Warm-up", [it("warmup", 1, txt)])


SINGLE = {
    "step": ("step-up", "8 pro Bein", ["w", "r"], 90, ""),
    "bss": ("bss", "8 pro Bein", ["w", "r"], 90, ""),
    "lunge": ("sandbag-lunge", "20 m", ["w"], 120, "30 kg, langsam und kontrolliert"),
    "calf": ("calf-raise", "12 Wdh", ["w", "r"], 60, "mit Gewicht, 3 s absenken, oben kurz halten"),
}


def single(kind):
    ex, target, fields, rest, load = SINGLE[kind]
    return it(ex, 3, target, fields, rest, load)


HEAVY_LEG = {"squat", "leg-press", "deadlift", "rdl", "step-up", "bss"}
ACCESSORY = {"latpull", "row", "calf-raise", "hip-thrust"}
LEAN_FROM = "2026-12-21"
def lean_sets(d):
    """Zeiteffizienz ab LEAN_FROM: Hilfsübungen in Kraftblöcken 2 Sätze; ISO 2 × 45 s an Tagen mit schwerer Beinarbeit.
    Hauptübungen (Kniebeuge, Beinpresse, Kreuzheben, RDL, Step-up, BSS) bleiben bei 3–4 Sätzen (HSR, Kongsgaard 2009)."""
    if d["date"] < LEAN_FROM:
        return
    exs = {i["ex"] for b in d["blocks"] for i in b["items"]}
    for b in d["blocks"]:
        for i in b["items"]:
            if b["title"].startswith("Kraft") and i["ex"] in ACCESSORY and i["sets"] > 2:
                i["sets"] = 2
            if b["title"] == "Sehne vorbereiten" and exs & HEAVY_LEG and i["sets"] > 2:
                i["sets"] = 2
                i["note"] = (i.get("note", "") + " 2 Sätze reichen heute: die schwere Beinarbeit danach belastet die Sehne ohnehin.").strip()


def kraft_a(sets, reps, kind, extra=""):
    hint = f"{reps}RM-Bereich: 1–2 Wiederholungen Reserve" + (". " + extra if extra else "")
    return block("Kraft A · schwer und langsam", [
        it("squat", sets, f"{reps} Wdh", ["w", "r"], 150, hint, "Tempo 3 s runter, 3 s hoch"),
        it("rdl", 3, f"{max(reps - 2, 5)} Wdh", ["w", "r"], 120),
        single(kind),
        it("hip-thrust", 3, "10 Wdh", ["w", "r"], 90),
    ], KNIE)


def kraft_b(sets, reps, kind, extra=""):
    hint = f"{reps}RM-Bereich: 1–2 Wiederholungen Reserve" + (". " + extra if extra else "")
    return block("Kraft B · schwer und langsam", [
        it("leg-press", sets, f"{reps} Wdh", ["w", "r"], 150, hint, "Tempo 3 s runter, 3 s hoch"),
        it("deadlift", 3, "5 Wdh", ["w", "r"], 150, "RPE 7, saubere Technik"),
        single(kind),
        it("latpull", 3, "8 Wdh", ["w", "r"], 90),
        it("row", 3, "8 Wdh", ["w", "r"], 90),
        it("calf-raise", 3, "12 Wdh", ["w", "r"], 60),
    ], KNIE)


def run_i(n, dist, pace, rest, restlabel="Trab"):
    return block("Lauf", [
        it("warmup", 1, "15 min einlaufen + 4 Steigerungsläufe"),
        it("run-interval", n, f"{dist} @ {pace}/km", ["t", "hf"], rest, note=f"Pause {rest} s {restlabel}"),
    ])


def longrun(mins, note=""):
    return block("Longrun", [it("run-easy", 1, f"{mins} min · HF ≤145", ["d", "min", "hf"],
                                note=note or "Ab 60 min ein Gel. Kein Endspurt.")])


def bike(mins, hf="115–135", watt="130–150 W"):
    return block("Bike", [it("bike-z2", 1, f"{mins} min · HF {hf} · {watt}", ["min", "p", "hf"],
                             note="Trittfrequenz 85–100. Keine Intervalle.")])


def wb_emom(minutes):
    return block("Wall Balls · EMOM", [it("wallball", 1, f"{minutes} min: jede Minute 10 Wdh @ 9 kg", ["r"],
                                          note="Gesamtzahl eintragen. " + WBR)])


def wb_sets(n, reps, rest, title="Wall Balls unter Vorermüdung"):
    return block(title, [it("wallball", n, f"{reps} Wdh @ 9 kg", ["t"], rest, note=WBR)])


def day(date, typ, title, dur, why, blocks, tag=None):
    d = dt.date.fromisoformat(date)
    return {"id": date, "date": date, "tag": tag or WD[d.weekday()], "type": typ, "title": title,
            "dur": dur, "why": why, "blocks": blocks}


def bike_day(date, mins, why="Lockeres Zusatzvolumen. Zählt nicht als harter Tag."):
    return day(date, "bike", f"Bike Z2 · {mins} min", f"{mins} min", why, [bike(mins), iso(3)])


def long_day(date, mins, title="Longrun Z2", why="Aerobe Basis. Liegt 48 h nach Montag und 48 h vor Freitag."):
    return day(date, "run", f"{title} · {mins} min", f"{mins} min", why, [iso(3), longrun(mins)])


def hill_day(date, dur, hm, title, why, note=""):
    return day(date, "run", title, dur, why, [iso(3), block("Hügel-Longrun", [
        it("run-easy", 1, f"{dur} · etwa {hm} Hm · HF ≤145", ["d", "min", "hf"], label="Hügel-Longrun",
           note=note or HILL_NOTE)])])


HILL_NOTE = ("Bergauf gehen, sobald es steil wird. Bergab kurze Schritte, kontrolliert, nicht laufen lassen. "
             "Höhenmeter und Knie in der Notiz eintragen. Ab 60 min alle 20–30 min essen, etwa 60 g Kohlenhydrate pro Stunde. "
             "Knie über 3/10 oder am Morgen danach schlechter: nächstes Mal kürzer und weniger Abstieg.")

weeks = []

# ---------- W9 (Rest) ----------
weeks.append({"id": "w9", "n": 9, "title": "Mailand verdauen · Kraft-Einstieg", "start": "2026-12-07", "days": [
    day("2026-12-13", "kraft", "Kraft A · Einstieg", "45 min",
        "Erste Krafteinheit seit Mai. Bewusst leicht: Gewichte finden, Tempo und Technik sitzen lassen. RPE höchstens 6.",
        [warm("8 min Bike locker"), iso(3), kraft_a(3, 15, "calf", "Heute nur Gewichte finden, RPE 6"),
         block("Wall Balls · kurze Pausen", [it("wallball", 5, "15 Wdh @ 9 kg", ["t"], 45, note="75 Wdh mit nur 45 s Pause, jeder Satz am Stück. Option: Satz 1 mit 25 testen. Geht er am Stück und sauber, dann 4 × 25 mit 60 s Pause. Bricht ein Satz, zurück auf 15er.")])]),
]})

# ---------- W10 ----------
weeks.append({"id": "w10", "n": 10, "title": "Wall Balls aufbauen", "start": "2026-12-14", "days": [
    day("2026-12-15", "hyrox", "PureGym: Erg + Wall Balls + Sled Pull", "90 min",
        "Ersetzt den ausgefallenen Montag. Die drei Baustellen aus Mailand: Wall Balls (9:12), Sled Pull (5:34), RowErg (5:11). "
        "Erg statt Laufen, damit die Kniekapazität in die Wall Balls geht. Keine schwere Kniebeuge heute, Kraft B kommt später in der Woche. "
        "Fieber, Halsweh oder Gliederschmerzen: heute nur 40 min Bike locker.",
        [warm("10 min RowErg locker, dann 2 × 5 Wall Balls leicht"),
         block("Sehne vorbereiten", [it("iso-legext", 4, "45 s halten pro Bein", ["w"], 30,
                                        note="Ein Bein, Start mit etwa 20 kg. Die letzten 10 s sollen deutlich anstrengend sein.")]),
         block("Erg + Wall Balls · 4 Runden", [
             it("rowerg", 1, "1000 m · 2:10–2:15/500 m", ["t"], label="Erg 1000 m",
                note="Runde 1 und 3 RowErg, Runde 2 und 4 SkiErg (Damper 2). Gleichmässig, nicht anfangs überziehen."),
             it("wallball", 1, "25 Wdh @ 9 kg", ["t"],
                note="Am Stück, wie im Rennen direkt nach dem Erg. Bricht ein Satz: Rest in 10er-Blöcken mit 3 Atemzügen Pause. Knie über 3/10: auf 15 kürzen."),
         ], "Der Reihe nach, danach 2:00 Pause. 100 Wall Balls insgesamt.", rounds=4, rest=120),
         block("Sled Pull · Technik", [it("sled-pull", 5, "12–15 m Hand über Hand", ["w", "t"], 90,
                                         note="Rennen: 50 m mit 153 kg inkl. Schlitten. Erst mit etwa 100 kg die Technik festigen: tief sitzen, lange Züge, Seil hinter dir ablegen. "
                                              "Ohne Schlitten: Rudern am Kabel 4 × 10 schwer.")]),
         block("Ausfahren", [it("bike-z2", 1, "10 min locker", ["min"], note="Lockerer Tritt, keine Intervalle.")])]),
    # Abgleich mit Strava am 20.12.: 16., 18. und 19.12. ohne Aktivität, 17.12. nur Velo locker.
    bike_day("2026-12-17", "57", "Laut Strava: Abendradfahrt 57 min locker statt Longrun. "
             "Der 16., 18. und 19.12. waren ohne Training, die Schwelle vom Freitag fällt ersatzlos weg."),
    day("2026-12-20", "kraft", "PureGym: Kraft B + Wall-Ball-Abschluss", "80 min",
        "Ersetzt den ausgefallenen Freitag. Die letzte schwere Kniebelastung war am Dienstag, die Sehne ist ausgeruht. "
        "Kraft zuerst, Wall Balls zum Schluss mit müden Beinen. Kein Lauf: die Kniekapazität geht in Kraft und Wall Balls. "
        "Der nächste schwere Tag ist erst Dienstag, damit wieder 48 h dazwischen liegen.",
        [warm("10 min RowErg oder Bike locker, dann 2 × 5 Wall Balls leicht"), iso(4), kraft_b(3, 12, "step"),
         block("Wall-Ball-Abschluss", [it("wallball", 4, "25 Wdh @ 9 kg", ["t"], 45,
               note="Wie Dienstag, aber Pause 45 s statt 60 s. Zeit pro Satz eintragen. " + WBR)]),
         block("Ausfahren", [it("bike-z2", 1, "10 min locker", ["min"], note="Lockerer Tritt, keine Intervalle.")])]),
]})

# ---------- W11 Ferien ----------
weeks.append({"id": "w11", "n": 11, "title": "Ferien · Volumenwoche", "start": "2026-12-21", "days": [
    day("2026-12-21", "run", "Run + Wall Balls · 3 Runden", "75 min",
        "Am 21.12. auf deinen Wunsch umgestellt: Lauf mit Wall Balls statt SkiErg und Oberkörper, damit sich nichts mit Sonntag überschneidet. "
        "Wie im Rennen: Wall Balls direkt nach dem Laufen. Weil Sonntag schon 100 Wall Balls waren, heute 75. "
        "Knie heute Morgen schlechter als 2/10: nur 60 min Bike locker.",
        [iso(3), block("Einlaufen", [it("warmup", 1, "15 min einlaufen + 4 Steigerungsläufe")]),
         block("Run + Wall Balls · 3 Runden", [
             it("run-interval", 1, "2000 m @ 4:10–4:15/km", ["t", "hf"], label="Run 2000 m"),
             it("wallball", 1, "25 Wdh @ 9 kg", ["t"], note="Direkt nach dem Lauf, ohne Pause. " + WBR),
         ], "Der Reihe nach, danach 2:30 Pause im Gehen.", rounds=3, rest=150),
         block("Auslaufen", [it("run-easy", 1, "10 min locker", ["min"])])]),
    day("2026-12-22", "bike", "Erg Z2 + Farmers", "50–60 min",
        "Am 21.12. auf locker umgestellt: Der HFV-Status (Garmin) ist seit über einer Woche «niedrig», 7-Tage-Schnitt 48 ms unter deinem Normalbereich, und der Montag war RPE 9. Bei tiefer HFV lockeres Training statt intensiv (HFV-gesteuertes Training, Kiviniemi 2007, Javaloyes 2019). "
        "Ist das Studio zu: 60 min Bike locker.",
        [block("Erg locker", [it("erg-z2", 3, "12 min · HF 130–145", ["hf"], 120, note="Im Wechsel Ski, Row, Bike.")]),
         iso(3),
         block("Ergänzung", [it("farmers", 4, "50 m", ["t"], 60, load="2 × 32 kg")])]),
    day("2026-12-23", "kraft", "Kraft A + HYROX-Qualität", "90 min",
        "Kraft zuerst, solange die Sehne frisch ist, danach HYROX mit Sled Push und Wall Balls. 48 h nach dem Lauf am Montag. "
        "HFV-Status am Morgen noch «niedrig»: nur Kraft A, den HYROX-Teil weglassen. "
        "Sled Pull fehlt heute, weil er am Dienstag dran war.",
        [warm(), iso(3), kraft_a(4, 10, "bss"),
         block("HYROX-Teil · 3 Runden", [
             it("run-interval", 1, "1000 m @ 4:25/km", ["t"], label="Run 1000 m"),
             it("sled-push", 1, "12,5 m", ["t"], load="202 kg gesamt"),
             it("wallball", 1, "25 Wdh @ 9 kg", ["t"]),
         ], "Der Reihe nach, danach 2:00 Pause.", rounds=3, rest=120),
         block("Lunges", [it("sandbag-lunge", 1, "50 m @ 30 kg", ["t"], note="Nur bei Knie höchstens 2/10.")])]),
    # 24.12.: ausgefallen (Heiligabend). Am 24.12. umgestellt: Kraft + HYROX am 25. und 27., Longrun am 26.
    day("2026-12-25", "kraft", "PureGym: Kraft B + Sled Pull + SkiErg + WB", "100 min",
        "Am 24.12. umgestellt: Heiligabend ausgefallen, dafür heute Kraft und HYROX. 48 h nach Kraft A vom Mittwoch. "
        "Heute die Zugstationen (Sled Pull 5:34 in Mailand, Ziel 4:30; SkiErg 4:33, Ziel 4:15), am Sonntag die Druckstationen. "
        "So liegen Sled Push, Kniebeuge und Lunges nicht an zwei Tagen hintereinander. "
        "HFV-Status am Morgen noch «niedrig»: Kraft B und Sled Pull machen, SkiErg nur locker 10 min.",
        [warm("10 min RowErg oder Bike locker"), iso(3), kraft_b(3, 10, "step"),
         block("Sled Pull · Renngewicht", [it("sled-pull", 6, "12,5 m Hand über Hand", ["w", "t"], 90, load="153 kg gesamt",
               note="Füsse fest, Oberkörper leicht zurück, kurze schnelle Züge. Zeit pro Bahn eintragen.")]),
         block("SkiErg · 1000 m", [it("skierg", 3, "1000 m · 2:03–2:06/500 m", ["t"], 150,
               note="Schneller als das Basel-Ziel von 4:15. Zug aus der Hüfte. Zeit pro Intervall eintragen.")]),
         block("Wall Balls · Abschluss", [it("wallball", 2, "25 Wdh @ 9 kg", ["t"], 60,
               note="Mit müden Armen und Beinen, wie am Rennende. Zeit ab dem ersten Wurf. Knie über 2/10: weglassen, am Sonntag kommen wieder 75. " + WBR)])]),
    long_day("2026-12-26", "90–100", "Longrun Z2 · lang",
             why="Am 24.12. vom Freitag hierher verschoben. Der Tag nach Kraft B ist für einen lockeren Lauf in Ordnung, die Hauptlast lag gestern auf Hüfte und Rücken. "
                 "Wirklich locker, HF höchstens 145: morgen kommt der nächste harte Tag."),
    day("2026-12-27", "kraft", "Kraft A + HYROX Push", "85 min",
        "Am 24.12. umgestellt: letzter harter Tag vor der Woche mit den Kindern. Ersetzt 6×1000 + Kraft B: Longrun und Intervalle an zwei Tagen hintereinander wären zu viel für die Patellasehne. "
        "Kraft A ohne BSS, einen Tag nach dem Longrun reicht die beidbeinige Kniebeuge. "
        "Knie heute Morgen schlechter als 2/10: nur Kraft A, Sled Push weglassen, Wall Balls 3 × 15.",
        [warm(), iso(3), kraft_a(3, 10, "calf"),
         block("HYROX-Teil · 3 Runden", [
             it("run-interval", 1, "1000 m @ 4:20/km", ["t"], label="Run 1000 m"),
             it("sled-push", 1, "12,5 m", ["t"], load="202 kg gesamt"),
             it("wallball", 1, "25 Wdh @ 9 kg", ["t"], note="Zeit ab dem ersten Wurf, ohne Wechsel. " + WBR),
         ], "Der Reihe nach, danach 2:00 Pause.", rounds=3, rest=120)]),
]})
# ---------- W12 Silvester ----------
weeks.append({"id": "w12", "n": 12, "title": "Silvester · Entlastung", "start": "2026-12-28", "days": [
    bike_day("2026-12-28", "30–40", "Optional. Woche mit den Kindern: Entlastung nach drei harten Tagen (25. bis 27.)."),
    day("2026-12-29", "kraft", "Kraft A + HYROX kompakt", "65 min", "Entlastungswoche nach der grossen Ferienwoche: weniger Umfang, gleiche Intensität. Kraft mit 3 Sätzen.",
        [warm("8 min locker"), iso(3), kraft_a(3, 10, "bss"),
         block("HYROX-Teil · 2 Runden", [
             it("run-interval", 1, "600 m @ 4:25/km", ["t"], label="Run 600 m"),
             it("sled-push", 1, "12,5 m", ["t"], load="202 kg gesamt"),
             it("wallball", 1, "20 Wdh @ 9 kg", ["t"]),
         ], "Der Reihe nach, danach 1:30 Pause.", rounds=2, rest=90),
         wb_emom(8)]),
    long_day("2026-12-31", "60–70", "Longrun Z2 · kurz", why="Liegt 48 h nach Dienstag und 48 h vor Samstag."),
    day("2027-01-02", "run", "6×600 m + Wall-Ball-Test 50 + Kraft B", "70 min",
        "Kurze Einheit. Der 50er-Test zeigt, ob der Satzplan trägt.",
        [iso(3), run_i(6, "600 m", "3:55–4:00", 75),
         block("Wall-Ball-Test · 50 auf Zeit", [it("wallball", 1, "50 Wdh @ 9 kg · Satzplan 20-15-15", ["t"],
                                                  note=WBR, metric="wb50")]),
         kraft_b(3, 10, "bss")]),
]})

# ---------- W13 ----------
weeks.append({"id": "w13", "n": 13, "title": "Basel-Spezifik · Wall Balls", "start": "2027-01-04", "days": [
    day("2027-01-04", "kraft", "Kraft A + Station A: Wall Balls", "90 min",
        "Station A ist nach Mailand klar: Wall Balls (9:12 statt 7:10). Kraft zuerst, dann Wall Balls nach Lauf und Lunges.",
        [warm(), iso(3), kraft_a(4, 8, "bss"),
         block("Station A · 3 Runden", [
             it("run-interval", 1, "1000 m @ 4:20–4:25/km", ["t"], label="Run 1000 m"),
             it("sandbag-lunge", 1, "25 m @ 30 kg", ["t"]),
             it("wallball", 1, "30 Wdh @ 9 kg", ["t"], note="Ziel am Stück, sonst 15-15."),
         ], "Der Reihe nach, danach 2:00 Pause. " + WBR, rounds=3, rest=120)]),
    bike_day("2027-01-05", "45–60", "Tag nach Kraft A + Station: lockere Durchblutung."),
    hill_day("2027-01-06", "2 h", "500", "Hügel-Longrun · 2 h",
             "CRUX-Aufbau 1/3: Der Longrun wird hügelig. Gleiche Dauer wie bisher, neu mit Abstieg, damit sich die Patellasehne an das Bremsen bergab gewöhnt."),
    bike_day("2027-01-07", "45–60"),
    day("2027-01-08", "run", "6×1000 + Wall Balls + Kraft B", "90 min",
        "Laufgeschwindigkeit halten. Sandbag-Lunges kommen als Einbein-Übung zurück.",
        [iso(3), run_i(6, "1000 m", "4:00–4:05", 90), wb_sets(4, 25, 45), kraft_b(4, 8, "lunge")]),
]})

# ---------- W14 ----------
weeks.append({"id": "w14", "n": 14, "title": "Basel-Spezifik · Sled Pull", "start": "2027-01-11", "days": [
    day("2027-01-11", "kraft", "Kraft A + Station B: Sled Pull", "90 min",
        "Schwerste Kraftwoche (4×6). Station B ist der Sled Pull: in Mailand 5:34 statt 4:20.",
        [warm(), iso(3), kraft_a(4, 6, "bss"),
         block("Station B · 3 Runden", [
             it("run-interval", 1, "600 m @ 4:25/km", ["t"], label="Run 600 m"),
             it("sled-pull", 1, "25 m", ["t"], load="153 kg gesamt", note="Hand über Hand, Seil ablegen."),
             it("run-interval", 1, "600 m @ 4:25/km", ["t"], label="Run 600 m (nach Pull)"),
             it("farmers", 1, "50 m", ["t"], load="2 × 32 kg"),
         ], "Der Reihe nach, danach 2:00 Pause.", rounds=3, rest=120),
         wb_sets(3, 20, 30, "Wall Balls")]),
    bike_day("2027-01-12", "45–60", "Tag nach Kraft A + Station B."),
    hill_day("2027-01-13", "2:30–3 h", "800", "Hügel-Longrun · 2:30–3 h",
             "CRUX-Aufbau 2/3: länger und mehr Abstieg. 48 h vor dem Wall-Ball-100-Test am Freitag: nur Z2, kein Gas."),
    bike_day("2027-01-14", "45–60"),
    day("2027-01-15", "test", "Schwelle 2×3 km + ★ Wall-Ball-100-Test + Kraft B", "95 min",
        "Der wichtigste Zwischenstand vor Basel: 100 Wall Balls unter Laufermüdung. Mailand: 9:12, Ziel 6:30.",
        [iso(3), run_i(2, "3000 m", "4:10–4:15", 150),
         block("★ Wall-Ball-100-Test", [it("wallball", 1, "100 Wdh @ 9 kg · Satzplan 20-20-20-20-20", ["t"],
                                          note="Bei Bedarf 20-20-20-15-15-10. " + WBR, metric="wb100")]),
         kraft_b(4, 6, "lunge")]),
]})


# ---------- W15 Benchmark ----------
def race_blocks():
    st = [("skierg", "SkiErg 1000 m", "Damper 2"), ("sled-push", "Sled Push 50 m", "202 kg"),
          ("sled-pull", "Sled Pull 50 m", "153 kg"), ("bbj", "Burpee Broad Jumps 80 m", ""),
          ("rowerg", "RowErg 1000 m", "Damper 3"), ("farmers", "Farmers Carry 200 m", "2 × 32 kg"),
          ("sandbag-lunge", "Sandbag Lunges 100 m", "30 kg"), ("wallball", "Wall Balls 100", "9 kg, fester Satzplan")]
    items = []
    for i, (ex, label, load) in enumerate(st, 1):
        items.append(it("run-interval", 1, "1 km", ["t"], label=f"Run {i}"))
        items.append(it(ex, 1, label, ["t"], load=load, label=label,
                        metric="wb100" if ex == "wallball" else None))
    items.append(it("race-note", 1, "Gesamtzeit", ["t"], label="Gesamtzeit", metric="simtotal"))
    return items


weeks.append({"id": "w15", "n": 15, "title": "Benchmark 4 · Vollsimulation", "start": "2027-01-18", "days": [
    day("2027-01-18", "test", "★ Benchmark 4 · PRO-Vollsimulation", "90 min",
        "Letzte Vollsimulation vor Basel mit vollem Verpflegungsplan. Wall Balls nach dem Satzplan aus dem Test vom 15.01.",
        [warm("12 min + jede Station kurz anfahren"), iso(2),
         block("Vollsimulation", race_blocks(),
               "Frühstück mit mindestens 100 g Kohlenhydraten 3 h vorher, 30–40 g während. Erste zwei Läufe ruhig.")]),
    bike_day("2027-01-19", "30–40", "Tag nach der Vollsimulation: nur Erholung."),
    long_day("2027-01-20", "60–70", "Longrun Z2 · kurz", "Nach der Vollsimulation bewusst kürzer."),
    bike_day("2027-01-21", "45"),
    day("2027-01-22", "run", "Race Pace 5×1 km + Wall Balls + Kraft B", "80 min",
        "Benchmark-Woche: nur eine Krafteinheit, schwer aber kurz.",
        [iso(3), run_i(5, "1000 m", "4:10–4:15", 90), wb_sets(2, 30, 60), kraft_b(3, 6, "bss")]),
]})

# ---------- W16 Peak ----------
weeks.append({"id": "w16", "n": 16, "title": "Peak · CRUX-Test", "start": "2027-01-25", "days": [
    day("2027-01-25", "kraft", "Kraft A + Peak Compromised", "90 min",
        "Letzter grosser HYROX-Reiz. Kraft nur noch auf Erhalt (3×6).",
        [warm(), iso(3), kraft_a(3, 6, "step", "Erhalt: Gewicht halten, nicht steigern"),
         block("Peak · 3 Runden", [
             it("run-interval", 1, "1000 m @ 4:20/km", ["t"], label="Run 1000 m"),
             it("sled-push", 1, "12,5 m", ["t"], load="202 kg gesamt"),
             it("sled-pull", 1, "12,5 m", ["t"], load="153 kg gesamt"),
             it("sandbag-lunge", 1, "50 m @ 30 kg", ["t"]),
             it("wallball", 1, "30 Wdh @ 9 kg", ["t"], note="15-15 oder am Stück."),
         ], "Der Reihe nach, danach 2:00 Pause. Ziel: Run 3 höchstens 10 s/km langsamer als Run 1.", rounds=3, rest=120)]),
    bike_day("2027-01-26", "40–50", "Peak-Woche: Tag nach Kraft A + Compromised, nur locker."),
    day("2027-01-27", "test", "★ CRUX-Test · 4–5 h Hügel", "4–5 h",
        "Entscheidet über die Anmeldung für den CRUX Count (56 km, 2'300 Hm). Zum Beispiel Hörnli–Schnebelhorn: etwa 1000 Hm Abstieg, laufen und gehen gemischt, kein Zeitziel. "
        "Bestanden: Knie unterwegs höchstens 3/10, am Morgen danach und nach 48 h (Freitag) nicht schlechter. Dann anmelden. "
        "Nicht bestanden: Contessa (28 km) oder verzichten, Basel hat Vorrang. Material testen: Schuhe, Grödel, Stöcke falls erlaubt, Verpflegung.",
        [iso(3), block("CRUX-Test", [
            it("run-easy", 1, "4–5 h · etwa 1000 Hm · HF ≤145", ["d", "min", "hf"], label="Hügel-Longrun",
               note=HILL_NOTE),
            it("race-note", 1, "Knie unterwegs / am Morgen danach / nach 48 h", ["t"], label="Knie-Protokoll",
               note="Zum Beispiel «2/1/1» eintragen."),
        ])]),
    bike_day("2027-01-28", "45–60", "Letzte Volumen-Einheit vor dem Taper."),
    day("2027-01-29", "run", "6×800 m + Wall Balls + Kraft B", "80 min",
        "Kurzer, scharfer Reiz vor dem Taper und die letzte schwere Krafteinheit. 48 h nach dem CRUX-Test: Knie heute schlechter als 2/10, dann nur Kraft B ohne Step-up und 2 × 20 Wall Balls.",
        [iso(3), run_i(6, "800 m", "3:45–3:50", 90), wb_sets(3, 30, 45), kraft_b(3, 6, "step", "Erhalt")]),
]})

# ---------- W17 Taper ----------
weeks.append({"id": "w17", "n": 17, "title": "Taper Basel · Woche 1", "start": "2027-02-01", "days": [
    day("2027-02-01", "kraft", "Kraft kurz + Taper-Stationen", "55 min",
        "Nichts mehr verbessern wollen. Umfang runter, Schärfe bleibt.",
        [warm(), iso(3),
         block("Kraft · Erhalt", [
             it("squat", 2, "6 Wdh", ["w", "r"], 150, "Gewicht der Vorwoche, 2 Wdh Reserve", "Tempo 3 s runter, 3 s hoch"),
             it("rdl", 2, "6 Wdh", ["w", "r"], 120),
         ], KNIE),
         block("Stationen", [
             it("sled-push", 3, "12,5 m", ["t"], 150, "195 kg gesamt"),
             it("sandbag-lunge", 2, "40 m @ 30 kg", ["t"], 120),
             it("wallball", 3, "20 Wdh @ 9 kg", ["t"], 75),
         ], "Kein Finisher.")]),
    bike_day("2027-02-02", "30–40", "Taper: kürzer."),
    long_day("2027-02-03", "50–60", "Longrun Z2 · Taper", "Deutlich kürzer als in den Vorwochen."),
    bike_day("2027-02-04", "30", "Taper: kurz und locker."),
    day("2027-02-05", "run", "Tempo 4×1 km + Wall Balls kurz", "50 min", "Kurz und knackig. RPE höchstens 7.",
        [iso(3), run_i(4, "1000 m", "4:05–4:10", 120, "locker"),
         block("Wall Balls · Rhythmus", [it("wallball", 2, "15 Wdh @ 9 kg", ["t"], 60, note="Locker, nur Rhythmus.")])]),
]})

# ---------- W18 Race Week ----------
weeks.append({"id": "w18", "n": 18, "title": "Basel · Rennwoche", "start": "2027-02-08", "days": [
    day("2027-02-08", "hyrox", "Primer · kurz", "35–40 min", "Nur Systeme wecken. Deutlich mit Reserve aufhören.",
        [warm(), iso(3),
         block("Primer", [
             it("wallball", 2, "15 Wdh @ 9 kg", ["t"], 90),
             it("sandbag-lunge", 2, "20 m @ 30 kg", ["t"], 120),
             it("sled-push", 2, "12,5 m", ["t"], 150, "RPE 6–7"),
             it("strides", 4, "20 s locker"),
         ])]),
    bike_day("2027-02-09", "20–30", "Rennwoche: nur Beine lockern.", ),
    day("2027-02-10", "run", "Aktivierung", "30 min", "Kurz und locker, ein paar Schritte im Renntempo. Kein Volumen, kein Test.",
        [iso(3), block("Lauf", [it("run-easy", 1, "20 min locker", ["min", "hf"]),
                               it("strides", 6, "30 s @ Renntempo", note="Je 90 s sehr locker dazwischen.")])]),
    day("2027-02-12", "race", "★ HYROX Basel · PRO · AG 40–44", "Rennen",
        "A-Rennen. Starttag (12.–14.02.) eintragen, sobald die Startzeit kommt. Erste zwei Läufe ruhig, Wall Balls nach Satzplan.",
        [block("Vor dem Start", [it("warmup", 1, "15–20 min locker + Mobilität"),
                                 it("spanish-squat", 2, "45 s halten, 30–45 min vor dem Start")]),
         block("Rennen", race_blocks(), "Frühstück mit mindestens 100 g Kohlenhydraten 3 h vorher. Verpflegung wie geübt.")],
        tag="Fr–So"),
]})

# ---------- W19 nach Basel ----------
weeks.append({"id": "w19", "n": 19, "title": "Erholung nach Basel · CRUX-Aufbau", "start": "2027-02-15", "days": [
    bike_day("2027-02-15", "30", "Tag nach Basel (je nach Starttag): nur lockern, oder ganz frei."),
    bike_day("2027-02-16", "45", "Erholung. Knie und Beine abfragen."),
    day("2027-02-17", "kraft", "Kraft kurz · Erhalt", "40 min", "Kraft erhalten, nichts aufbauen. Gut für die Sehne vor dem Abstieg am CRUX.",
        [warm(), iso(3), block("Kraft · Erhalt", [
            it("squat", 2, "8 Wdh", ["w", "r"], 150, "2 Wdh Reserve", "Tempo 3 s runter, 3 s hoch"),
            it("rdl", 2, "8 Wdh", ["w", "r"], 120),
            it("calf-raise", 2, "12 Wdh", ["w", "r"], 60),
        ], KNIE)]),
    long_day("2027-02-18", "45–60", "Lauf locker", why="Erster Lauf nach Basel. Flach, locker."),
    hill_day("2027-02-20", "3 h", "800", "Hügel-Longrun · 3 h · letzte lange Einheit",
             "Letzte lange Einheit vor dem CRUX, eine Woche vorher. Komplettes Material und Verpflegung wie am Renntag."),
]})

# ---------- W20 CRUX ----------
weeks.append({"id": "w20", "n": 20, "title": "CRUX · Rennwoche", "start": "2027-02-22", "days": [
    day("2027-02-22", "kraft", "Kraft kurz + ISO", "30 min", "Letzte Kraft vor dem CRUX: kurz, mit viel Reserve.",
        [iso(3), block("Kraft · Erhalt", [it("squat", 2, "6 Wdh", ["w", "r"], 150, "Gewicht der Vorwoche, 3 Wdh Reserve")], KNIE)]),
    long_day("2027-02-24", "40–50", "Lauf locker", why="Mit ein paar kurzen Abstiegen, locker."),
    bike_day("2027-02-25", "20–30", "Nur Beine lockern."),
    day("2027-02-27", "race", "★ CRUX Winter Ultra · Count 56 km", "8–10 h",
        "56 km, 2'300 Hm, von Kollbrunn nach Eschenbach SG. Kein Zeitziel: ankommen, ohne dass das Knie leidet. "
        "Die letzten etwa 20 km gehen von 1'300 m auf 500 m hinunter: dort kontrolliert und langsam, bei Bedarf gehen.",
        [block("Vor dem Start", [it("spanish-squat", 2, "45 s halten", note="Am Morgen, wie gewohnt.")]),
         block("Rennen", [
             it("run-easy", 1, "56 km · 2'300 Hm", ["d", "min", "hf"], label="CRUX Count",
                note="Bergauf alles gehen. Bergab kurze Schritte. 60–90 g Kohlenhydrate pro Stunde, alle 20–30 min essen. Grödel fürs Eis. "
                     "Knie über 4/10: an der nächsten Verpflegung aussteigen, falls das Reglement das zulässt."),
         ])]),
]})

for w in weeks:
    for d in w["days"]:
        studio_iso(d)
        lean_sets(d)
    s = dt.date.fromisoformat(w["start"])
    e = s + dt.timedelta(days=6)
    w["range"] = f"{s.day}.{s.month}.–{e.day}.{e.month}."

plan = {
    "meta": {
        "updated": "2026-12-25",
        "race": {"name": "HYROX Basel", "date": "2027-02-12", "note": "12.–14.02.2027 · PRO · AG 40–44"},
        "goal": "Ziel Basel: 76–79 min. Mailand war 1:23:08.",
        "rhythm": [
            {"d": "Mo", "t": "Kraft A + HYROX", "type": "kraft"},
            {"d": "Di", "t": "Bike Z2", "type": "bike"},
            {"d": "Mi", "t": "Longrun", "type": "run"},
            {"d": "Do", "t": "Bike Z2", "type": "bike"},
            {"d": "Fr", "t": "Lauf + Wall Balls + Kraft B", "type": "run"},
        ],
        "principles": [
            "Zwei harte Tage pro Woche: Montag und Freitag. Alles andere bleibt locker.",
            "Wall Balls zweimal pro Woche, immer mit müden Beinen.",
            "Kraft schwer und langsam (3 s runter, 3 s hoch), 48 h Abstand zwischen zwei Krafteinheiten.",
            "ISO für die Patellasehne täglich, auch ohne Schmerz: im Studio an der Leg Extension, sonst Spanish Squat oder Wandsitz. An Tagen mit schwerer Beinarbeit 2 Sätze, sonst 3–4.",
            "HFV-Status (Garmin) als Ampel: «niedrig» heisst lockeres Training oder Kraft ohne Intervalle. Harte Intervalle nur bei «ausgeglichen».",
            "CRUX Winter Ultra (27.02., Count 56 km, ohne Zeitziel): Longruns im Januar hügelig, der Test am 27.01. entscheidet über die Anmeldung. Basel hat Vorrang.",
        ],
    },
    "types": {
        "kraft": "Kraft", "hyrox": "HYROX", "run": "Laufen", "bike": "Bike / Erg", "test": "Test", "race": "Rennen",
        "rest": "Ruhetag",
    },
    "fields": {
        "w": {"n": "kg", "mode": "decimal"}, "r": {"n": "Wdh", "mode": "numeric"}, "t": {"n": "mm:ss", "mode": "text"},
        "d": {"n": "km", "mode": "decimal"}, "min": {"n": "min", "mode": "numeric"}, "p": {"n": "Watt", "mode": "numeric"},
        "hf": {"n": "HF", "mode": "numeric"},
    },
    "metrics": [
        {"k": "simtotal", "n": "Rennen / Simulation gesamt", "goal": "78:00", "u": "time"},
        {"k": "wb100", "n": "Wall Balls 100 (vorermüdet)", "goal": "6:30", "u": "time"},
        {"k": "wb50", "n": "Wall Balls 50", "goal": "3:00", "u": "time"},
        {"k": "comprun", "n": "Lauf nach Station (Ø /km)", "goal": "4:30", "u": "time"},
        {"k": "int1k", "n": "1000-m-Intervalle (Ø /km)", "goal": "3:55", "u": "time"},
        {"k": "lunge30", "n": "Lunges 50 m @ 30 kg", "goal": "2:10", "u": "time"},
    ],
    "stations": [
        {"n": "Laufen Ø /km", "genf": "4:31", "mailand": "4:30", "ziel": "4:25"},
        {"n": "SkiErg", "genf": "4:27", "mailand": "4:33", "ziel": "4:15"},
        {"n": "Sled Push", "genf": "5:24", "mailand": "4:32", "ziel": "4:15"},
        {"n": "Sled Pull", "genf": "4:51", "mailand": "5:34", "ziel": "4:30"},
        {"n": "Burpee Broad Jumps", "genf": "5:35", "mailand": "4:48", "ziel": "4:40"},
        {"n": "RowErg", "genf": "4:43", "mailand": "5:11", "ziel": "4:35"},
        {"n": "Farmers Carry", "genf": "1:34", "mailand": "1:32", "ziel": "1:30"},
        {"n": "Sandbag Lunges", "genf": "5:40", "mailand": "5:04", "ziel": "4:50"},
        {"n": "Wall Balls", "genf": "8:18", "mailand": "9:12", "ziel": "6:45"},
        {"n": "Roxzone", "genf": "5:51", "mailand": "5:41", "ziel": "5:00"},
        {"n": "Gesamt", "genf": "1:22:25", "mailand": "1:23:08", "ziel": "≈ 1:16"},
    ],
    "weeks": weeks,
}

# Konsistenzprüfung
ex_ids = {e["id"] for e in json.load(open(os.path.join(HERE, "exercises.json"), encoding="utf-8"))["list"]}
seen = set()
for w in weeks:
    for d in w["days"]:
        assert d["id"] not in seen, d["id"]
        seen.add(d["id"])
        assert d["type"] in plan["types"], d["type"]
        for b in d["blocks"]:
            for i in b["items"]:
                assert i["ex"] in ex_ids, i["ex"]
                for f in i["fields"]:
                    assert f in plan["fields"], f

out = os.path.join(HERE, "plan.json")
json.dump(plan, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok", len(seen), "Tage,", os.path.getsize(out), "Bytes")
