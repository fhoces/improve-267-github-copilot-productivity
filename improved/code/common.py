"""Paths, the posted file and the numbers printed in the paper (arXiv 2302.06590v1)."""
import csv
import hashlib
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "inputs" / "authors" / "Copilot_data_complete.csv"
OUT = ROOT / "out"
URL = ("https://www.sidapeng.com/s/"
       "Copilot-Productivity-Study_Raw-Data-Copilot_data_complete.csv")
SHA256 = "0db61155f660a1db701fe988307756812c7a0f223584b4f8ad44caa0994451e8"

# Posted column names (stripped) -> names used here
NAMES = {
    "Time to finish": "minutes",
    "Complete": "complete",
    "Treat": "treat",
    "Age": "age",
    "Years of professional programming experience": "experience",
    "Daily Programming Hours": "hours",
    "favorite programming language": "language",
    "How many programming languages used": "n_languages",
}

# Printed in the paper, with the PDF page
PRINTED = {
    "assigned_treated": 45, "assigned_control": 50,      # p. 5
    "completed_each": 35,                                # p. 5
    "mean_treated": 71.17, "mean_control": 160.89,       # p. 5
    "reduction_pct": 55.8,                               # p. 1 and 5
    "p_value": 0.0017, "ci_low": 21, "ci_high": 89,      # p. 5
    "above_300": 4,                                      # p. 5
    "success_gap": 7, "success_low": -0.11, "success_high": 0.25,  # p. 5 and 6
    "experience": 6, "hours": 9,                         # p. 5
}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load():
    if not DATA.exists():
        sys.exit("Data file missing: run code/00_fetch.py first.")
    if sha256(DATA) != SHA256:
        sys.exit("The data file is not the one this code was checked on (sha256 differs).")
    d = pd.read_csv(DATA)
    d.columns = [c.strip() for c in d.columns]
    d = d[list(NAMES)].rename(columns=NAMES)   # ID, Date, second language: never used
    assert d["treat"].isin([0, 1]).all() and (d["complete"] == 1).all()
    assert d["minutes"].notna().all() and (d["minutes"] > 0).all()
    return d


def write(name, rows, header):
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
