#!/usr/bin/env python3
"""Baut die Start-Daten der App: alte Krafteinheiten (Tracker-Export) und das Tagebuch (log.json).

Aufruf: build_seed.py <tracker-bin.json> <ausgabe-ordner>
Schreibt pro Dokument eine JSON-Datei und eine batches.json mit den Schreib-Paketen.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EX = {
    "Kniebeugen": "squat", "Kreuzheben": "deadlift", "Bulgarian Split Squat (pro Bein)": "bss",
    "Latzug (neutraler Griff)": "latpull", "Lat Pulldown breiter Griff": "latpull",
    "Kabelrudern (enger Griff)": "row", "Kabelrudern enger Griff": "row", "Calf Raises stehend": "calf-raise",
}
TYPE = {"sim": "hyrox", "run": "run", "easy": "run", "gym": "kraft", "bench": "test"}
WORKOUT = {"A": "Ganzkörper A", "B": "Ganzkörper B", "HA": "Push", "HB": "Pull", "HC": "Beine"}


def slug(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return "x-" + re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main(bin_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    docs = {}
    sessions = json.load(open(bin_path, encoding="utf-8"))["record"]["sessions"]
    for key, v in sessions.items():
        rows = v.get("rows")
        if not rows or not v.get("date"):
            continue
        items = {}
        for i, r in enumerate(rows):
            sets = []
            for s in r.get("sets", []):
                e = {}
                if s.get("w"):
                    e["w"] = s["w"]
                if s.get("reps"):
                    e["r"] = s["reps"]
                if e:
                    sets.append(e)
            if sets:
                items[str(i)] = {"ex": EX.get(r["name"], slug(r["name"])), "name": r["name"], "sets": sets}
        if not items:
            continue
        wk = v.get("workout", "")
        docs[f"t-{v['date']}-{wk}"] = {
            "date": v["date"], "title": "Kraft · " + WORKOUT.get(wk, wk), "type": "kraft", "src": "tracker",
            "done": True, "items": items,
        }
    for e in json.load(open(os.path.join(HERE, "..", "log.json"), encoding="utf-8"))["entries"]:
        typ = "race" if "Mailand" in e["title"] or "Genf PRO" in e["title"] and e["type"] == "bench" else TYPE.get(e["type"], "hyrox")
        if e["title"].startswith("Bike"):
            typ = "bike"
        d = {"date": e["date"], "title": e["title"], "type": typ, "src": "journal", "done": True, "body": e.get("body", "")}
        if e.get("metrics"):
            d["metrics"] = e["metrics"]
        if e.get("rpe") is not None:
            d["rpe"] = e["rpe"]
        docs["j-" + re.sub(r"[^A-Za-z0-9_.-]+", "-", e["id"])] = d
    docs.setdefault("j-2026-10-09-genf", {
        "date": "2026-10-09", "title": "★ HYROX Genf · PRO · 1:22:25", "type": "race", "src": "journal", "done": True,
        "body": "Offiziell 1:22:25. Running ca. 36:15, Stationen 40:29, Roxzone ca. 5:41. Ski 4:27 · Push 5:23 · Pull 4:51 · "
                "BBJ 5:34 · Row 4:42 · Farmers 1:34 · Lunges 5:40 · Wall Balls 8:18. Kardial kontrolliert, der Limiter war "
                "lokale muskuläre Ermüdung. Der Wettkampf-Sled war deutlich schwerer als im Training.",
        "metrics": {"simtotal": "82:25", "wb100": "8:18"},
    })
    ids = sorted(docs)
    for i in ids:
        json.dump(docs[i], open(os.path.join(out_dir, i + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(docs, open(os.path.join(out_dir, "_all.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(len(ids), "Dokumente,", sum(1 for i in ids if i.startswith("t-")), "Kraft,", sum(1 for i in ids if i.startswith("j-")), "Tagebuch")
    print("grösstes:", max(os.path.getsize(os.path.join(out_dir, i + ".json")) for i in ids), "Bytes")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
