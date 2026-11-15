"""Certify one obstruction to monotone-index induction for the exact series."""

from fractions import Fraction as Q
import json
from pathlib import Path

from effective_series import add, coefficient, scale


def atan_bounds(x, terms=6):
    partial = sum(((-1) ** n * x ** (2 * n + 1) / (2 * n + 1)
                   for n in range(terms)), Q(0))
    other = partial + (-1) ** terms * x ** (2 * terms + 1) / (2 * terms + 1)
    return min(partial, other), max(partial, other)


a_lo, a_hi = atan_bounds(Q(1, 5))
b_lo, b_hi = atan_bounds(Q(1, 239))
pi_lo, pi_hi = 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo
coarse_lo, coarse_hi = Q(314159, 100000), Q(3927, 1250)
assert pi_lo > coarse_lo and pi_hi < coarse_hi

delta = add(coefficient(1, 4, 4), scale(-1, coefficient(0, 4, 4)))
assert delta == (Q(175, 4), -Q(9229, 576), -Q(4365977, 207360))
upper = delta[0] * coarse_hi**4 / 90 + delta[1] * coarse_lo**2 / 6 + delta[2]
assert upper < -Q(59, 1000)

record = {
    "quantity": "e[1,4,4]-e[0,4,4]",
    "basis": ["zeta(4)", "zeta(2)", "1"],
    "exact_coefficients": list(map(str, delta)),
    "certified_upper_bound": str(upper),
    "pi_bound_method": "Machin identity and six alternating arctan terms",
    "scope": "Excludes coordinatewise nondecreasing coefficient induction; not positivity of e itself.",
}
Path(__file__).with_suffix('.json').write_text(json.dumps(record, indent=2) + '\n')
print(record)
