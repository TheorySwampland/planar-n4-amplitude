"""Exact finite coefficients for conditional four-loop simplex repair.

The remaining mixed bulk CM hypothesis is not tested or assumed proved.
"""

import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
sys.path.insert(0, str(WORK / "hpl-certificate"))
from common import interval

line_path = WORK / "four-loop-line" / "certificate.json"
boundary_path = WORK / "four-loop-line" / "hpl.json"
normal_path = WORK / "four-loop-face" / "first-normal-coefficient.json"
line = json.loads(line_path.read_text())
boundary = json.loads(boundary_path.read_text())
normal = json.loads(normal_path.read_text())
c = {int(n): sp.sympify(value) for n, value in line["exact_low_degree"].items()}
d = {record["n"]: sp.sympify(record["coefficient"]) for record in normal["result"]}
c0 = sp.sympify(boundary["boundary"])
z53 = sp.Symbol("z53")
assert sp.diff(c0, z53) == sp.Rational(3, 2)
c0_lower = c0.subs(z53, 0)
assert sp.expand(c[1] - d[0]) == 0

quantities = {f"d{n}+c{n}": sp.expand(d[n] + c[n]) for n in range(2, 9)}
quantities.update({"c1": c[1], "d1": d[1]})
lower = sp.expand(c0_lower + 2*c[1] + d[1] + sp.Rational(7, 4)*(d[2]+c[2]) + d[3]+c[3])
quantities["value_lower-6"] = lower - 6
records = {}
for label, expression in quantities.items():
    lo, hi = interval(expression)
    assert lo > 0, (label, lo, hi)
    records[label] = {
        "expression": str(expression),
        "lower": str(lo),
        "upper": str(hi),
    }

report = {
    "claim": "conditional finite polynomial repair on the positive simplex",
    "open_premise": "four-loop full-support bulk cube CM signs; mixed face theorem proved separately",
    "source_sha256": {
        str(path.relative_to(WORK)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [line_path, boundary_path, normal_path]
    },
    "boundary": str(c0),
    "mzv_lower_bound": "zeta(5,3)>0, used only with coefficient +3/2",
    "value_lower": str(lower),
    "strict_simplex_value_bound": ">6",
    "positive_scalar_certificate": records,
}
(HERE / "certificate.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({
    "certified": "seven defect allocations and conditional value bound",
    "defect_degrees": list(range(2,9)),
    "minimum_allocation_lower": min(float(interval(d[n]+c[n])[0]) for n in range(2,9)),
    "value_lower": float(interval(lower)[0]),
    "open_premise": report["open_premise"],
}, indent=2))
