# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact normal kernels at every positive power and a polylogarithmic example."""

from pathlib import Path
import json

import sympy as s
from sympy.functions.combinatorial.numbers import stirling


def main():
    u, v = s.symbols("u v")
    b = 1-u
    letters = (b-v, 1-v, u+v)
    records = []
    for m in range(1, 9):
        actual = [
            s.expand(s.series(s.diff(s.log(letter), v), v, 0, m).removeO()).coeff(v, m-1)
            for letter in letters
        ]
        expected = [-b**(-m), -1, (-1)**(m-1)*u**(-m)]
        assert all(s.cancel(a-e) == 0 for a, e in zip(actual, expected))
        relative = s.factor(u*b*(b**(-m)+(-1)**(m-1)*u**(-m))/m)
        records.append({"power": m, "relative_to_first_jet": str(relative)})
    assert s.cancel(s.sympify(records[1]["relative_to_first_jet"]) -
                    (2*u-1)/(2*u*b)) == 0
    # Coefficient of v^m in (1-v)^(-j) is a rising factorial.
    j = s.symbols("j")
    example = []
    for m in range(1, 7):
        polynomial = s.prod(j+r for r in range(m))
        reconstructed = sum(stirling(m, r, kind=1, signed=False)*j**r
                            for r in range(1, m+1))
        assert s.expand(polynomial-reconstructed) == 0
        assert s.expand(polynomial).coeff(j, 1) == s.factorial(m-1)
        example.append({
            "power": m,
            "Li_(n-r)_coefficient": {
                r: str(stirling(m, r, kind=1, signed=False)/s.factorial(m))
                for r in range(1, m+1)
            },
        })
    data = {
        "scope": "Highest iterated length n-1 of every positive collinear power, for a pure six-letter MPL",
        "primitive_kernel": {
            "w": "-(1-u)^(-m)", "1-v": "-1",
            "1-w": "(-1)^(m-1)u^(-m)",
        },
        "formula": "m S_(n-1)F_m=-(1-u)^(-m)PhiF^w-PhiF^(1-v)+(-1)^(m-1)u^(-m)PhiF^(1-w)",
        "def_tail_formula": "m J_m=-E+((1-u)^(-m)+(-1)^(m-1)u^(-m))G",
        "antipodal_relative_factor": records,
        "exact_example": "F=Li_n(u/(1-v)); [v^m]F=sum_r unsigned_stirling1(m,r) Li_(n-r)(u)/m!",
        "example_coefficient": example,
        "qualification": "These top-power data alone do not determine the lower-length terms or the full symbol.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    print({"normal_kernel_checks": 8, "exact_rising_factorial_checks": 6})


if __name__ == "__main__":
    main()
