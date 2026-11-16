"""Reproduce the finite small-w residue projection used in the threshold proof."""
from collections import defaultdict
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "four-loop-scan/system-exact.json"
data = json.loads(SOURCE.read_text())
edges = defaultdict(lambda: defaultdict(Q))
for name, sign in [("w", 1), ("yw", -1)]:
    for target, parent, value in data["matrix"][name]:
        edges[target][parent] += sign * Q(value)
row = {target: Q(value) for target, value in data["amplitude"]["4"]}
records = []
for power in range(1, 9):
    next_row = defaultdict(Q)
    for target, coefficient in row.items():
        for parent, value in edges[target].items():
            next_row[parent] += coefficient * value
    row = {index: value for index, value in next_row.items() if value}
    if power >= 5:
        weight = 8 - power
        records.append({
            "power": power,
            "weight": weight,
            "terms": [
                {"G": [weight, index - data["offset"][weight] + 1],
                 "coefficient": str(value / math.factorial(power))}
                for index, value in sorted(row.items())
            ],
        })
report = {
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "normalization": "Physical amplitude[4], already euvw[4]/16",
    "residue": "M_w - M_yw, on the u+v>1 small-w branch",
    "scope": "Finite residue projections; regular parts and density signs are proved in density-threshold.md",
    "projection": records,
}
(HERE / "density-threshold.json").write_text(json.dumps(report, indent=2) + "\n")
print("Recorded four exact residue projections; no amplitude scan.")
