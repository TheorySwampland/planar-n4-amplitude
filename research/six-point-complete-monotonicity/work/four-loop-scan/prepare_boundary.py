#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Insert a separately evaluated genuine MZV into the exact boundary export."""

import json
import sys
from fractions import Fraction
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from mathematica_number import mathematica_real

mp.dps = 160
data = json.loads((BASE/"system-exact.json").read_text())
mzv = json.loads((BASE/"mzv53.json").read_text())
if mzv["definition"] != "sum_{n>m>=1} n^(-5) m^(-3)":
    raise ValueError("Unexpected MZV convention")
z53 = mp.mpf(mzv["value"])
for row in data["boundary"]:
    ordinary = mathematica_real(row["numeric_without_z53"])
    parts = row["z53_coefficient"].split("/")
    coefficient = mp.mpf(parts[0])/(mp.mpf(parts[1]) if len(parts) == 2 else 1)
    row["numeric"] = mp.nstr(ordinary+coefficient*z53, 160)

# Project the highest-weight block directly to the requested amplitude before
# numerical transport. Its differential only involves lower-weight functions.
top = data["offset"][8]
amplitude = {i: Fraction(c) for i, c in data["amplitude"]["4"]}
top_value = mp.fsum(mp.mpf(c.numerator)/c.denominator*mp.mpf(data["boundary"][i]["numeric"])
                   for i, c in amplitude.items())
for letter, entries in data["matrix"].items():
    projected = {}
    lower = []
    for i, j, c in entries:
        if i < top:
            lower.append([i, j, c])
        elif i in amplitude:
            projected[j] = projected.get(j, Fraction(0))+amplitude[i]*Fraction(c)
    data["matrix"][letter] = lower+[[top, j, str(c)] for j, c in projected.items() if c]
data["dimension"][8] = 1
data["boundary"] = data["boundary"][:top]+[{
    "weight": 8, "index": 1, "exact": "euvw[4]/16 at (1,1,1)",
    "numeric": mp.nstr(top_value, 160)
}]
data["amplitude"]["4"] = [[top, "1"]]
data["highest_weight_projection"] = "The only weight-eight state is physical E^(4)=euvw[4]/16"
data["mzv53_source"] = "mzv53.json"
data["mzv53_enclosure"] = mzv["enclosure"]
(BASE/"system.json").write_text(json.dumps(data, indent=2)+"\n")
print("Prepared genuine MZV boundary for", sum(data["dimension"]), "states")
