# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact LP obstruction to identifying the logarithmic lift in the physical odd-four span."""

import json
from pathlib import Path

import sympy as sp

a, b, c = sp.symbols("a b c")
x, y, z = sp.symbols("x y z")
q2, q3, q4 = sp.symbols("zeta2 zeta3 zeta4")
zetas = {2: q2, 3: q3, 4: q4}
e = {
    n: zetas[n] / n * (
        2 * (-1) ** n * (a**n + b**n + c**n)
        + (a + b)**n + (a + c)**n + (b + c)**n
    )
    for n in range(2, 5)
}
gamma_exp = 1 + e[2] + e[3] + e[4] + e[2]**2 / 2
cot_factor = 1 / a + 1 / b - 2 * q2 * (a + b) - 2 * q4 * (a**3 + b**3)
lp = 0
for term in sp.Add.make_args(sp.expand(gamma_exp * cot_factor)):
    powers = term.as_powers_dict()
    indices = tuple(int(powers.get(v, 0)) for v in (a, b, c))
    if max(indices) > 1:
        continue
    coefficient = term / (a**indices[0] * b**indices[1] * c**indices[2])
    for logarithm, exponent in zip((x, y, z), indices):
        coefficient *= logarithm**(1 - exponent) / sp.factorial(1 - exponent)
    lp += coefficient
lp = sp.expand(lp)

phi = x*y*z + q2*(x+y+z)
f_u = q2*y*z + 2*q3*(y+z)
f_v = q2*x*z + 2*q3*(x+z)
f_w = q2*x*y + 2*q3*(x+y)
forced = sp.expand((f_u + f_v)/2 + f_w + (x+y)*phi/2)
residual = sp.expand(lp - forced)
payload = {
    "scope": "Exact leading-power residue and analytic span obstruction, not a numerical fit.",
    "logarithm_convention": "x=-log(u), y=-log(v), z=-log(w)",
    "Hlog_LP": str(lp),
    "F1_LP_constant": "An unknown common constant is omitted; it cannot affect the nonconstant obstruction.",
    "forced_coefficients": {"F1u": "1/2", "F1v": "1/2", "F1w": "1", "Phi_logu": "-1/2", "Phi_logv": "-1/2", "Phi_logw": "0"},
    "residual_with_F1_constants_omitted": str(residual),
    "nonconstant_residual": str(sp.expand(residual - residual.subs({x: 0, y: 0, z: 0}))),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(payload, indent=2)+"\n")
print(json.dumps(payload, indent=2))
