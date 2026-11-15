"""Exact leading-power logarithms of the physical joint Mellin branch.

Uses the eight gamma-function residue families derived in mellin-barnes.md.
It does not identify the coefficients with a pure hexagon basis.
"""

import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
s, t = sp.symbols("s t")
lu, lv, lw = sp.symbols("log_u log_v log_w")
logs = [lu, lv, lw]
delta = [s+t, -t, -s]
degree = 4
order = degree + 3
zeta = {n: sp.Symbol(f"z{n}") for n in range(2, order+1)}


def exponential_series(exponent):
    result = [sp.S.One]
    for n in range(1, order+1):
        result.append(sp.expand(sum(
            k*exponent.get(k, 0)*result[n-k] for k in range(1, n+1)
        )/n))
    return result


plus = {n: sp.expand((-1)**n*zeta[n]*sum(d**n for d in delta)/n)
        for n in range(2, order+1)}
minus = {n: sp.expand(zeta[n]*sum(d**n for d in delta)/n)
         for n in range(2, order+1)}
ratio = {n: sp.expand(plus[n]-minus[n]) for n in range(2, order+1)}
numerator = exponential_series(ratio)
for i in range(3):
    exponent = ratio.copy()
    exponent[1] = delta[i]*logs[i]
    for n in range(2, order+1):
        exponent[n] += (1+(-1)**n)*zeta[n]*delta[i]**n/n
    term = exponential_series(exponent)
    numerator = [sp.expand(a-b) for a,b in zip(numerator, term)]
for i,j in [(0,1),(0,2),(1,2)]:
    exponent = plus.copy()
    exponent[1] = delta[i]*logs[i]+delta[j]*logs[j]
    term = exponential_series(exponent)
    numerator = [sp.expand(a+b) for a,b in zip(numerator, term)]
exponent = minus.copy()
exponent[1] = sum(d*l for d,l in zip(delta, logs))
term = exponential_series(exponent)
numerator = [sp.expand(a-b) for a,b in zip(numerator, term)]
assert numerator[:3] == [0,0,0]

coefficient = {}
homogeneous = {}
for n in range(degree+1):
    expression = sp.cancel(numerator[n+3]/(s*t*(s+t)))
    assert sp.denom(expression).free_symbols.isdisjoint({s,t})
    expression = sp.expand(expression)
    homogeneous[n] = expression
    for p in range(n+1):
        q = n-p
        coefficient[f"{p},{q}"] = sp.expand(expression.coeff(s,p).coeff(t,q))

assert sp.expand(coefficient["0,0"]+lu*lv*lw+zeta[2]*(lu+lv+lw)) == 0
L = sp.Symbol("log_x")
diagonal3 = sp.factor(homogeneous[3].subs({lu:L,lv:L,lw:L}))
report = {
    "definition": "leading power of [s^p t^q] J(s,t;u,v,w) at the three-variable origin",
    "normalization": "1/(Gamma(1+s) Gamma(1+t) Gamma(1-s-t))",
    "mellin_total_degree_through": degree,
    "formula_reference": "mellin-barnes.md, exact eight-branch residue formula",
    "coefficient": {key: str(value) for key,value in coefficient.items()},
    "diagonal_degree_three": str(diagonal3),
    "diagonal_J21": str(coefficient["2,1"].subs({lu:L,lv:L,lw:L}).expand()),
    "scope": "exact origin data for the integral branch; purity and amplitude identification remain separate",
}
(HERE / "origin.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps({
    "exact_coefficients": len(coefficient),
    "total_mellin_degree_through": degree,
    "diagonal_J21": report["diagonal_J21"],
    "zero_degree_matches_scalar_hexagon": True,
}, indent=2))
