# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact leading-power Mellin residues for the weighted zero and aligned first moment.

This is a local residue calculation, not a kinematic or derivative sign scan.
"""

import json
from pathlib import Path

import sympy as sp


a, b, c = sp.symbols("a b c")
tu, tv, tw = sp.symbols("tu tv tw")
zeta = {n: sp.Symbol(f"zeta{n}") for n in range(2, 7)}


def psi_without_euler(x):
    return -1 / x + sum(
        (-1) ** (n + 1) * zeta[n + 1] * x**n for n in range(1, 6)
    )


pa, pb = psi_without_euler(a), psi_without_euler(b)
d = pa - pb
rung = sp.expand((sp.diff(pa, a) + sp.diff(pb, b) - d**2) / 2 - 3 * zeta[2])
aligned = sp.expand(
    (sp.diff(pa, a, 2) - sp.diff(pb, b, 2)) / 2
    - d * (sp.diff(pa, a) + sp.diff(pb, b) + d**2) / 2
    - 3 * zeta[2] * d
)


def laurent_terms(expression):
    terms = {}
    for term in sp.Add.make_args(sp.expand(expression)):
        powers = term.as_powers_dict()
        exponent = tuple(int(powers.get(x, 0)) for x in (a, b, c))
        coefficient = term / (a**exponent[0] * b**exponent[1] * c**exponent[2])
        terms[exponent] = terms.get(exponent, 0) + coefficient
    return {power: sp.expand(value) for power, value in terms.items() if value != 0}


log_gamma = {
    n: zeta[n] / n * (
        2 * (-1) ** n * (a**n + b**n + c**n)
        + (a + b)**n + (a + c)**n + (b + c)**n
    )
    for n in range(2, 7)
}
exponential = (
    1 + log_gamma[2] + log_gamma[3] + log_gamma[4] + log_gamma[2]**2 / 2
    + log_gamma[5] + log_gamma[2] * log_gamma[3]
    + log_gamma[6] + log_gamma[2] * log_gamma[4]
    + log_gamma[3]**2 / 2 + log_gamma[2]**3 / 6
)
gamma_terms = laurent_terms(exponential)


def leading_power(multiplier):
    result = 0
    for power, coefficient in laurent_terms(multiplier).items():
        for gamma_power, gamma_coefficient in gamma_terms.items():
            total = tuple(x + y for x, y in zip(power, gamma_power))
            if max(total) > 1:
                continue
            term = coefficient * gamma_coefficient
            for logarithm, exponent in zip((tu, tv, tw), total):
                degree = 1 - exponent
                term *= logarithm**degree / sp.factorial(degree)
            result += term
    # Exact even-zeta relations, keeping the odd constants symbolic.
    result = sp.expand(result).subs(zeta[4], sp.Rational(2, 5) * zeta[2]**2)
    result = sp.expand(result).subs(zeta[6], sp.Rational(8, 35) * zeta[2]**3)
    return sp.factor(sp.expand(result))


results = {"h00": leading_power(rung), "h01": leading_power(aligned)}
payload = {
    "scope": "Exact origin leading-power residue only; no sign scan or full-function fit.",
    "convention": "h_pq=[s^p t^q] J_W; tu=-log(u), tv=-log(v), tw=-log(w)",
    "input": "Exact gamma Mellin transform times the closed total-T=1 Dirichlet rung factor.",
    "gamma_log_degree": 6,
    "polynomial": {name: sp.sstr(expression) for name, expression in results.items()},
    "latex": {name: sp.latex(expression) for name, expression in results.items()},
}
destination = Path(__file__).with_name("branch-origin.json")
destination.write_text(json.dumps(payload, indent=2) + "\n")
for name, expression in results.items():
    print(name, "=", expression)
