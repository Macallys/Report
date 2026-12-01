#!/usr/bin/env python3
from pathlib import Path

files = [
    Path("docs/00-student-outcome.md"),
    Path("docs/informe.md"),
]

for path in files:
    text = path.read_text(encoding="utf-8")
    n1 = text.count("<strong>TF:</strong>")
    text = text.replace("<strong>TF:</strong>", "<strong>TB2:</strong>")
    n2 = text.count("TF:")
    # Remaining plain TF: labels (not part of TB1/AV etc.)
    text2 = text.replace("TF:", "TB2:")
    # Don't turn TB1 into TB2B1 — TB1 doesn't contain TF:
    path.write_text(text2, encoding="utf-8")
    print(f"{path}: strong TF->{n1}, plain TF: remaining before plain replace={n2}")
