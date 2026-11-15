"""Exact noncommuting Gaussian example for the moment-route note."""

from pathlib import Path
import hashlib
import json

import sympy as s


root = Path(__file__).resolve().parent
u, v, w, a = s.symbols("u v w a", real=True)
vectors = [
    s.Matrix([1, 0]),
    s.Matrix([s.Rational(1, 2), s.sqrt(3) / 2]),
    s.Matrix([-s.Rational(1, 2), s.sqrt(3) / 2]),
]
projectors = [q * q.T for q in vectors]
matrix = s.eye(2) - sum(
    (x * p for x, p in zip((u, v, w), projectors)), s.zeros(2)
)
h = {n: s.expand(s.Rational(2 ** (n - 1), n) * s.trace(matrix ** n))
     for n in range(1, 4)}
f3 = s.expand(h[3] + h[1] * h[2] + h[1] ** 3 / 6)
determinant = s.expand((s.eye(2) + 2 * a * matrix).det())
expected = 1 + 2 * a * (2 - u - v - w) + 4 * a ** 2 * (
    1 - u - v - w + s.Rational(3, 4) * (u * v + u * w + v * w)
)
pair = [s.simplify(s.trace(projectors[i] * projectors[j]))
        for i, j in ((0, 1), (1, 2), (2, 0))]
triple = s.simplify(s.trace(projectors[0] * projectors[1] * projectors[2]))
log_signed_triple = s.simplify(-s.diff(h[3], u, v, w))
full_signed_triple = s.simplify(-s.diff(f3, u, v, w))
bound_difference = s.simplify(
    8 * s.diff(h[2], u, v) * s.diff(h[2], v, w) * s.diff(h[2], w, u)
    - s.diff(h[3], u, v, w) ** 2
)
assert s.expand(determinant - expected) == 0
assert pair == [s.Rational(1, 4)] * 3
assert triple == -s.Rational(1, 8)
assert log_signed_triple == -1
assert full_signed_triple == s.Rational(3, 2)
assert bound_difference == 0
result = {
    "scope": "Exact toy identity, not an amplitude representation",
    "matrix": str(matrix),
    "determinant": str(determinant),
    "h": {str(n): str(value) for n, value in h.items()},
    "pair_traces": [str(value) for value in pair],
    "triple_trace": str(triple),
    "signed_log_triple": str(log_signed_triple),
    "signed_full_third_coefficient_triple": str(full_signed_triple),
    "sharp_bound_difference": str(bound_difference),
    "all_assertions_passed": True,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(root / "gaussian.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in (
    "signed_log_triple", "signed_full_third_coefficient_triple",
    "sharp_bound_difference", "all_assertions_passed"
)}))
