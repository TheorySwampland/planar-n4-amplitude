"""Exact certificates for a bounded, period-free scalar CDD ambiguity.

Run: uv run --with sympy terminal-physical-cdd.py
The all-M argument is given in the accompanying note.
"""

from collections import Counter
from functools import cache
import json
from pathlib import Path

import sympy as s


@cache
def shuffle(first, second):
    if not first:
        return Counter({second: 1})
    if not second:
        return Counter({first: 1})
    out = Counter()
    for word, coefficient in shuffle(first[1:], second).items():
        out[(first[0],)+word] += coefficient
    for word, coefficient in shuffle(first, second[1:]).items():
        out[(second[0],)+word] += coefficient
    return out


def complete(poly):
    out = Counter()
    for word, coefficient in poly.items():
        for cut in range(len(word)+1):
            for image, multiplicity in shuffle(word[:cut], word[cut:][::-1]).items():
                out[image] += coefficient*multiplicity
    return {word: coefficient for word, coefficient in out.items() if coefficient}


def main():
    z, w = s.symbols("z w")
    tz, tw = (z-1)/(z+1), (w-1)/(w+1)
    checks = []
    for m in range(1, 5):
        delta = (tz**(2*m)-tw**(2*m))**2
        assert s.cancel(delta-delta.xreplace({z: w, w: z})) == 0
        assert s.cancel(delta-delta.subs({z: 1/z, w: 1/w}, simultaneous=True)) == 0
        assert s.cancel(delta.subs(w, z)) == 0
        for left in (0, s.oo):
            for right in (0, s.oo):
                assert s.limit(s.limit(delta, z, left), w, right) == 0
        n = 4*m
        poly = {("X",)*n+("U",): 2,
                ("U",)+("X",)*n: 2,
                ("X",)*(n//2)+("U",)+("X",)*(n//2): -4}
        out = complete(poly)
        coefficient = out[("U",)+("X",)*n]
        assert coefficient == 2**(n+2)
        checks.append({"M": m, "first_FF_loop": 2*m+1,
                       "maximal_length": n+1,
                       "coefficient_U_X_power": coefficient,
                       "completed_word_count": len(out)})
    data = {
        "status": "exact axiom and nonzero mixed-symbol checks passed",
        "family": "H_M=exp(lambda*(pi^2*g^2)^(2*M)*exp(-pi^2*g^2)*(tanh(pi*r)^(2*M)-tanh(pi*s)^(2*M))^2)",
        "all_M_mixed_coefficient": "2^(4*M+2)*lambda in 2*u*(1-u) normalization",
        "checks": checks,
        "physical_qualification": "admissible for stated axioms; extra complex-rapidity essential singularities violate a stronger minimal-analyticity postulate",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
