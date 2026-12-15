import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data(path=ROOT / "data/source.csv"):
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    measured = []
    for row in rows:
        if "NA" in (row["body_mass_g"], row["flipper_length_mm"]):
            continue
        measured.append({
            "species": row["species"],
            "year": int(row["year"]),
            "mass": int(row["body_mass_g"]),
            "length": int(row["flipper_length_mm"]),
        })
    return len(rows), measured
