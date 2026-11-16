"""Finite exact checks for the forward-cut obstruction."""

from pathlib import Path
import hashlib
import json

import sympy as s


def matchings(items):
    if not items:
        yield []
        return
    first = items[0]
    for index in range(1, len(items)):
        second = items[index]
        rest = items[1:index] + items[index + 1:]
        for tail in matchings(rest):
            yield [(first, second), *tail]


all_pairings = list(matchings(list(range(1, 7))))
generic_pairings = [
    pairs for pairs in all_pairings
    if all(min(abs(i - j), 6 - abs(i - j)) == 3 for i, j in pairs)
]
assert len(all_pairings) == 15
assert generic_pairings == [[(1, 4), (2, 5), (3, 6)]]

A, B, C, w = s.symbols("A B C w")
T = A + B + C
den = T * (2 * A - T) * (2 * B - T)
num = s.expand(den - A ** 2 * (2 * B - T)
               - B ** 2 * (2 * A - T) - C ** 2 * T)
assert s.expand(num - 2 * A * B * C) == 0
delta_num = s.expand(num ** 2 - 4 * A ** 2 * B ** 2 * C ** 2)
assert delta_num == 0
cut_delta = s.expand((1 - 1 - 1 - w) ** 2 - 4 * w)
assert s.expand(cut_delta - (1 - w) ** 2) == 0

theta, a, c = s.symbols("theta a c", real=True)
P = s.Matrix([[s.Rational(1, 2), -s.Rational(1, 2)],
              [-s.Rational(1, 2), s.Rational(1, 2)]])
S = s.eye(2) + (s.cos(theta) - 1 + s.I * s.sin(theta)) * P
unitarity = (S.H * S - s.eye(2)).applyfunc(s.simplify)
assert unitarity == s.zeros(2)
transition = (S - s.eye(2)) / s.I
Q = (transition.H * transition).applyfunc(s.simplify)
assert (Q - 2 * (1 - s.cos(theta)) * P).applyfunc(s.simplify) == s.zeros(2)
assert (transition - transition.H - s.I * Q).applyfunc(s.simplify) == s.zeros(2)
forward_series = s.series(1 - s.cos(a + c * a ** 2), a, 0, 5).removeO()

root = Path(__file__).resolve().parent
result = {
    "scope": "Exact kinematic and unitary-matrix identities; not an amplitude sign calculation",
    "matching_count": len(all_pairings),
    "nondegenerate_forward_pairing": generic_pairings[0],
    "forward_cross_ratios": {
        "u": "A^2/(T*(2*A-T))",
        "v": "B^2/(T*(2*B-T))",
        "w": "C^2/((2*A-T)*(2*B-T))",
        "T": "A+B+C",
    },
    "one_minus_cross_ratio_sum_numerator": str(num),
    "forward_delta_numerator": str(delta_num),
    "cut_delta_at_u_v_one": str(s.factor(cut_delta)),
    "unitary_example_Q": str(Q),
    "forward_Q11_series_theta_a_plus_c_a_squared": str(forward_series),
    "all_assertions_passed": True,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(root / "forward-gram.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in (
    "matching_count", "forward_delta_numerator", "cut_delta_at_u_v_one",
    "all_assertions_passed"
)}))
