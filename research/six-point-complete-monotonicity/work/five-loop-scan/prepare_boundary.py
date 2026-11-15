#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Insert separately evaluated genuine MZVs into the exact boundary export."""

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
mzv53 = json.loads((BASE.parent/"four-loop-scan"/"mzv53.json").read_text())
mzv73 = json.loads((BASE/"mzv73.json").read_text())
if (mzv53["definition"] != "sum_{n>m>=1} n^(-5) m^(-3)"
        or mzv73["definition"] != "sum_{n>m>=1} n^(-7) m^(-3)"):
    raise ValueError("Unexpected MZV convention")
z53, z73 = mp.mpf(mzv53["value"]), mp.mpf(mzv73["value"])
for row in data["boundary"]:
    ordinary = mathematica_real(row["numeric_without_mzv"])
    coefficient53 = mathematica_real(row["z53_coefficient_numeric"])
    parts = row["z73_coefficient"].split("/")
    coefficient73 = mp.mpf(parts[0])/(mp.mpf(parts[1]) if len(parts) == 2 else 1)
    row["numeric"] = mp.nstr(ordinary+coefficient53*z53+coefficient73*z73, 160)

# Project the highest-weight block directly to the requested amplitude before
# numerical transport. Its differential only involves lower-weight functions.
top = data["offset"][10]
amplitude = {i: Fraction(c) for i, c in data["amplitude"]["5"]}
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
data["dimension"][10] = 1
data["boundary"] = data["boundary"][:top]+[{
    "weight": 10, "index": 1, "exact": "euvw[5]/32 at (1,1,1)",
    "numeric": mp.nstr(top_value, 160)
}]
data["amplitude"]["5"] = [[top, "1"]]
data["highest_weight_projection"] = "The only weight-ten state is physical E^(5)=euvw[5]/32"
data["mzv53_source"] = "../four-loop-scan/mzv53.json"
data["mzv53_enclosure"] = mzv53["enclosure"]
data["mzv73_source"] = "mzv73.json"
data["mzv73_enclosure"] = mzv73["enclosure"]
closed_form = (mp.mpf(379957)*mp.zeta(2)**5/5775
               +mp.mpf(29)*mp.zeta(2)**2*mp.zeta(3)**2/5
               -mp.mpf(111)*mp.zeta(5)**2/8-mp.mpf(63)*mp.zeta(3)*mp.zeta(7)/2
               +12*mp.zeta(2)*mp.zeta(3)*mp.zeta(5)-mp.mpf(3)*mp.zeta(2)*z53/2-6*z73)
assert abs(top_value-closed_form) < mp.mpf("1e-150")
data["top_boundary_closed_form"] = "379957*zeta2^5/5775+29*zeta2^2*zeta3^2/5-111*zeta5^2/8-63*zeta3*zeta7/2+12*zeta2*zeta3*zeta5-3*zeta2*zeta53/2-6*zeta73"
(BASE/"system.json").write_text(json.dumps(data, indent=2)+"\n")
print("Prepared genuine MZV boundary for", sum(data["dimension"]), "states")
