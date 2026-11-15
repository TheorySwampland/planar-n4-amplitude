#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Extract the CM Taylor jet of F=∂u∂v∂w E3 from saved signed E3 jets."""

import json
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
mp.dps = 70
inputs = [WORK/"three-loop-scan"/"kernel-diagnostic.json",
          WORK/"three-loop-scan"/"mixed-near-boundary.json",
          BASE/"asymmetric-e3-order7.json"]
output = []
for path in inputs:
    source = json.loads(path.read_text())
    point = [mp.mpf(x) for x in source["point"]]
    coefficient = {tuple(row["degree"]): mp.mpf(row["minus_E3"])
                   for row in source["coefficient"]}
    rows = []
    for total in range(5):
        for i in range(total+1):
            for j in range(total-i+1):
                k = total-i-j
                # For the stored signed jet b_beta=[s^beta](-E3),
                # [s^alpha]F = prod(alpha_i+1)/(u0*v0*w0)*b_(alpha+111).
                value = (i+1)*(j+1)*(k+1)/mp.fprod(point)*coefficient[i+1, j+1, k+1]
                rows.append({"degree": [i, j, k], "F": mp.nstr(value, 40)})
    output.append({
        "point": source["point"], "source_jet": str(path),
        "additional_total_order": 4, "coefficient_count": len(rows),
        "negative": [row for row in rows if mp.mpf(row["F"]) < 0],
        "coefficient": rows
    })
(BASE/"full-derivative.json").write_text(json.dumps(output, indent=2)+"\n")
for row in output:
    print(json.dumps({"point": row["point"], "F_value": row["coefficient"][0]["F"],
                      "count": row["coefficient_count"], "negative_count": len(row["negative"])}))
