"""Exact denominator geometry and conic identities for the joint Mellin lift."""

from itertools import combinations
import json
from pathlib import Path

import sympy as s

u, v, w, eta, tau, y = s.symbols("u v w eta tau y")
epsilon = 1 - u - v - w
delta = epsilon**2 - 4 * u * v * w
q = s.zeros(6)
for i, j, coefficient in (
    (1, 3, 1), (3, 5, 1), (5, 1, 1),
    (1, 4, 1), (3, 6, 1), (5, 2, 1),
    (2, 4, v), (4, 6, u), (2, 6, w),
):
    q[i - 1, j - 1] = q[j - 1, i - 1] = coefficient

minor = []
for size in range(2, 7):
    for indices in combinations(range(6), size):
        determinant = s.factor(q.extract(indices, indices).det())
        minor.append({
            "indices": [index + 1 for index in indices],
            "determinant": str(determinant),
        })

assert s.expand(q.det() + delta) == 0
adjugate = q.adjugate()
assert s.cancel(adjugate[0, 0] / adjugate[4, 4]
                - u * (1 - w) / (w * (1 - u))) == 0
assert s.cancel(adjugate[2, 2] / adjugate[4, 4]
                - u * (1 - v) / (v * (1 - u))) == 0

a = w + (1 - w) * eta
b = epsilon + 2 * u * v
resultant = -a * y**2 + (eta * (u - v) - a) * y + eta * v * (u - 1)
discriminant = delta * eta**2 + 2 * w * b * eta + w**2
assert s.expand(s.discriminant(resultant, y) - discriminant) == 0
eta_of_tau = 2 * w * (b - tau) / (tau**2 - delta)
root_of_tau = w + eta_of_tau * tau
assert s.cancel(root_of_tau**2 - discriminant.subs(eta, eta_of_tau)) == 0
assert s.cancel(s.diff(eta_of_tau, tau) / root_of_tau
                + 2 / (tau**2 - delta)) == 0

record = {
    "principal_minor": minor,
    "determinant": str(s.factor(q.det())),
    "odd_diagonal_cofactor": [str(s.factor(adjugate[i, i])) for i in (0, 2, 4)],
    "resultant_y": str(resultant),
    "discriminant_eta": str(discriminant),
    "eta_of_tau": str(eta_of_tau),
    "deta_over_root": str(-2 / (tau**2 - delta)),
}
Path(__file__).with_name("purity.json").write_text(json.dumps(record, indent=2) + "\n")
print("Exact principal minors and conic identities saved; no numerical evaluation.")
