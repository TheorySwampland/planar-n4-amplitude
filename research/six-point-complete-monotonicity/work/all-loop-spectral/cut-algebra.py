"""Exact formal cut recursion and the one-loop-exponent counterexample."""

from pathlib import Path
import hashlib
import json

import sympy as s


root = Path(__file__).resolve().parent
b = {n: s.Symbol(f"b{n}", real=True) for n in range(1, 5)}
d = {n: s.Symbol(f"d{n}", real=True) for n in range(1, 5)}
mean = {0: s.Integer(1)}
density = {0: s.Integer(0)}
upper = {0: s.Integer(1)}
for n in range(1, 5):
    mean[n] = s.expand(sum(
        r * (b[r] * mean[n-r] - s.pi**2 * d[r] * density[n-r])
        for r in range(1, n+1)
    ) / n)
    density[n] = s.expand(sum(
        r * (b[r] * density[n-r] + d[r] * mean[n-r])
        for r in range(1, n+1)
    ) / n)
    upper[n] = s.expand(sum(
        r * (b[r] + s.I * s.pi * d[r]) * upper[n-r]
        for r in range(1, n+1)
    ) / n)
    assert s.expand(upper[n] - mean[n] - s.I * s.pi * density[n]) == 0

x, y, t, amplitude = s.symbols("x y t amplitude", real=True)
toy_projection = s.expand((amplitude + x/2 + y/2)**4 / 24).coeff(x, 1).coeff(y, 1)
assert toy_projection == amplitude**2 / 8
upper_half = -s.pi**2/8 + s.I*s.pi*s.log(2)/2
lower_half = s.conjugate(upper_half)
toy_density_half = s.simplify((upper_half**2-lower_half**2)/(16*s.pi*s.I))
assert toy_density_half == -s.pi**2*s.log(2)/64
toy_series = s.expand((t/2 + s.Rational(3, 8)*t**2)**2 / 8)
c111 = toy_series.coeff(t, 1)
c112 = toy_series.coeff(t, 2)
assert c111 == 0 and c112 == s.Rational(1, 32)

result = {
    "scope": "Formal cut algebra and CM toy; not a physical amplitude density sign",
    "coefficient_convention": "E(-z)=sum z^L f_L; h_L=[z^L]log E(-z)",
    "cut_convention": "upper minus lower in t=1-w, hence lower minus upper in w",
    "mean_coefficients": {str(n): str(mean[n]) for n in range(1, 5)},
    "density_coefficients": {str(n): str(density[n]) for n in range(1, 5)},
    "toy_J11_loop4": str(toy_projection),
    "toy_density_r_half": str(toy_density_half),
    "toy_c111": str(c111),
    "toy_c112": str(c112),
    "toy_first_Hausdorff_difference": str(c111-c112),
    "all_assertions_passed": True,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(root / "cut-algebra.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: result[key] for key in (
    "toy_density_r_half", "toy_first_Hausdorff_difference", "all_assertions_passed"
)}))
