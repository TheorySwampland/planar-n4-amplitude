"""Certify the finite polynomial in the conditional simplex value bound.

The analytic CM hypotheses remain open. This checks only the exact boundary
coefficients and rational scalar inequalities used by the conditional theorem.
"""

from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hpl-certificate"))
from common import interval

q, s = sp.symbols("z2 z3")
line_path = HERE.parent / "three-loop-line" / "hpl.json"
strip_path = HERE.parent / "three-loop-face" / "strip.json"
line = json.loads(line_path.read_text())["function"]["minus_E3"]
strip = json.loads(strip_path.read_text())


@lru_cache(None)
def hpl_coefficient(word, degree):
    if not word:
        return sp.Integer(degree == 0)
    if degree == 0:
        return sp.S.Zero
    if word[0] == "0":
        return hpl_coefficient(word[1:], degree) / degree
    return sum(hpl_coefficient(word[1:], k) for k in range(degree)) / degree


def coefficient(terms, degree):
    return sp.expand(sum(
        sp.sympify(value) * hpl_coefficient(word, degree)
        for word, value in terms.items()
    ))


c0, c1, c2, c3 = [coefficient(line, degree) for degree in range(4)]
c11 = coefficient(strip["constant"], 2) + coefficient(strip["linear"], 1)
assert sp.expand(c11 - 21 * q**2 / 10) == 0
D = sp.expand(c2 - c11 / 2 + 2 * c3)
K = sp.expand(c0 + 2 * c1 + c2 + 3 * c11 / 2)
bound = sp.expand(K + D)

positive = {
    "c1": c1,
    "c2": c2,
    "c3": c3,
    "c11": c11,
    "D": D,
    "c3/3-D": sp.expand(c3 / 3 - D),
    "value_bound": bound,
    "value_bound-779/1000": bound - sp.Rational(779, 1000),
}
record = {}
for label, expression in positive.items():
    lo, hi = interval(expression)
    assert lo > 0, (label, lo, hi)
    record[label] = {
        "expression": str(expression),
        "lower_bound": str(lo),
        "upper_bound": str(hi),
    }

report = {
    "claim": "conditional cubic Taylor lower bound on the simplex",
    "open_hypothesis": "all nonzero derivative CM signs of -E3 on the unit cube",
    "source_sha256": {
        str(path.relative_to(HERE.parent)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [line_path, strip_path]
    },
    "c0": str(c0),
    "K": str(K),
    "positive_scalar_certificate": record,
    "polynomial_minimum": "K+D, attained at permutations of (z1,z2,z3)=(1,1,0)",
}
(HERE / "certificate.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({
    "certified": "conditional finite polynomial only",
    "strict_simplex_lower_bound": "> 779/1000",
    "bound_decimal": float(bound.subs({q: sp.zeta(2), s: sp.zeta(3)})),
}, indent=2))
