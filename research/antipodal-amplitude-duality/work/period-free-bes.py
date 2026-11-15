# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact certificates for the maximal-length free-resolvent scalar source."""

from math import factorial
from pathlib import Path
import json

import sympy as sp


def total_truncate(expr, variables, degree):
    poly = sp.Poly(sp.expand(expr), *variables)
    return sp.Add(*(c*sp.prod(v**p for v, p in zip(variables, powers))
                    for powers, c in poly.terms() if sum(powers) <= degree))


def ibessel(n, z, degree):
    return sp.Add(*(z**(n+2*a)/(2**(n+2*a)*sp.factorial(a)*sp.factorial(n+a))
                    for a in range((degree-n)//2+1)))


def thermal_derivative(expr, variable, n):
    for _ in range(n):
        expr = sp.expand(sp.pi*(1-variable**2)*sp.diff(expr, variable))
    return expr


def thermal_source(n, variable, g, degree):
    d = -sp.pi*variable/2
    sign = (-1)**((n-1)//2)
    return sp.Add(*(sign*g**(n+2*a)*thermal_derivative(d, variable, n+2*a-1)
                    / (sp.factorial(a)*sp.factorial(n+a))
                    for a in range((degree-n)//2+1)))


def main():
    x, y, g, r, s, X = sp.symbols("x y g r s X")
    degree = 12
    mode_sum = sp.Add(*(n*ibessel(n, x, degree)*ibessel(n, y, degree)
                        for n in range(1, degree//2+1)))
    closed_numerator = x*y*(ibessel(0, x, degree)*ibessel(1, y, degree)
                           + ibessel(1, x, degree)*ibessel(0, y, degree))
    residual = total_truncate(2*(x+y)*mode_sum-closed_numerator, (x, y), degree)
    assert residual == 0

    source = sp.Add(*(2*n*(thermal_source(n, r, g, 6)
                           - thermal_source(n, s, g, 6))**2
                      for n in range(1, 4)))
    free = {n: sp.factor(sp.expand(source).coeff(g, 2*n)) for n in range(1, 4)}
    published = {
        1: sp.pi**2*(r-s)**2/2,
        2: sp.pi**4*(r-s)**2*(15*r**2+15*s**2+18*r*s-16)/12,
        3: sp.pi**6*(r-s)**2*(
            165*r**4+165*s**4+240*r**3*s+240*r*s**3+270*r**2*s**2
            -300*r**2-300*s**2-360*r*s+136)/45,
    }
    assert sp.expand(free[1]-published[1]) == 0
    assert sp.factor(published[2]-free[2]) == -sp.pi**4*(r-s)**2/3
    for n in range(1, 4):
        difference = sp.Poly(sp.expand((published[n]-free[n])/sp.pi**(2*n)), r, s)
        assert not difference.as_expr() or difference.total_degree() <= 2*n-2

    h_r, h_s = sp.symbols("h_r h_s")
    d_r, d_s = -sp.pi*r/2, -sp.pi*s/2
    elementary_r = 2*thermal_derivative(d_r, r, 1)
    elementary_s = 2*thermal_derivative(d_s, s, 1)
    density_one = sp.expand(elementary_r+elementary_s
                            +3*d_r**2+3*d_s**2-2*d_r*d_s-(h_r+h_s)**2)
    physical_one = -(h_r+h_s)**2+sp.pi**2*(sp.Rational(7, 4)*(r*r+s*s)
                                              -r*s/2-sp.Rational(4, 3))
    assert sp.simplify(density_one-physical_one) == -2*sp.pi**2/3

    zeta_letter = (sp.sqrt(1+4*g*g*X*X)-1)/(2*g*X)
    measure_series = sp.Add(*((-1)**m*sp.binomial(2*m, m)*(g*X)**(2*m)/(2*m)
                              for m in range(1, 5)))
    assert sp.series(sp.log(1-zeta_letter**2)-measure_series, g, 0, 10).removeO().expand() == 0
    catalan_checks = []
    for n in range(1, 5):
        lhs = sp.Add(*((-sp.I)**(n+2*a)*sp.factorial(n+2*a-1)
                       *(g*X)**(n+2*a)/(2*sp.factorial(a)*sp.factorial(n+a))
                       for a in range(5)))
        rhs = sp.I**(-n)*zeta_letter**n/(2*n)
        assert sp.simplify(sp.series(lhs-rhs, g, 0, n+10).removeO()) == 0
        catalan_checks.append({"mode": n, "Taylor_terms": 5, "passed": True})

    zeta_series = sp.series(zeta_letter, g, 0, 10).removeO()
    diagonal = sp.series(
        X*(1-zeta_series**2)**2/(1+zeta_series**2), g, 0, 10).removeO()
    normal_ordered = 0
    for j in range(5):
        term = sp.series(zeta_series**j*diagonal, g, 0, 10).removeO()
        for _ in range(j):
            term = sp.expand(X*term+X*X*sp.diff(term, X))
        normal_ordered += g**j*term/sp.factorial(j)
    assert sp.series(normal_ordered-X, g, 0, 10).removeO().expand() == 0

    kernel_weight = {}
    for i in range(1, 4):
        for j in range(1, 4):
            terms = {}
            for a in range(5):
                for b in range(5):
                    w = i+j+2*a+2*b
                    if w <= 8:
                        coeff = sp.Rational(
                            2*j*(-1)**(i*j+j+a+b)*factorial(w-1),
                            factorial(a)*factorial(i+a)*factorial(b)*factorial(j+b))
                        terms[w] = terms.get(w, 0)+coeff
            kernel_weight[f"{i},{j}"] = {
                str(w): str(c) for w, c in sorted(terms.items()) if c}
            assert all(w >= 2 for w in terms)

    record = {
        "scope": "Maximal allowed iterated length of the specified first-power three-pair ansatz; no full-function or physical-completeness claim",
        "source": ["https://arxiv.org/abs/2112.10569v2",
                   "https://arxiv.org/abs/1306.2058v2",
                   "https://arxiv.org/abs/1402.3307v1"],
        "kernel_coefficient": "[g^w]K_ij = rational * zeta(w), w=i+j+2a+2b>=2",
        "kernel_examples_rational_coefficients": kernel_weight,
        "Bessel_sum": "sum_(n>=1) n I_n(x) I_n(y)=xy*(I_0(x)I_1(y)+I_1(x)I_0(y))/(2*(x+y))",
        "Bessel_identity_checked_total_degree": degree,
        "thermal_variable": "r=tanh(pi rapidity_r), s=tanh(pi rapidity_s)",
        "free_log_G": {str(n): str(free[n]) for n in free},
        "published_minus_free_log_G": {str(n): str(sp.factor(published[n]-free[n]))
                                      for n in free},
        "maximal_thermal_degree_matches_through_relative_order": 3,
        "free_minus_physical_NLO_scalar_density": "-2*pi^2/3",
        "word_zeta": "zeta(X)=(sqrt(1+4g^2 X^2)-1)/(2gX)=gX C(-g^2X^2)",
        "elementary_measure_word_operator": "log(1-zeta(X)^2)",
        "thermal_mode_word_operator": "i^(-n) left(zeta(X)^n)/(2n)",
        "thermal_mode_checks": catalan_checks,
        "normal_ordered_zero_mode": {
            "identity": "sum_j g^j M_X^j[zeta(X)^j X(1-zeta^2)^2/(1+zeta^2)]/j! = X",
            "relative_orders_checked": 4,
            "all_order_proof": "period-free-zero-mode.md: exact Lagrange-Buermann inversion",
        },
        "qualification": "The all-order conclusions follow from the filtration, telescoping Bessel identity, and Lagrange inversion in the note; finite coefficients check conventions only",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    print({"Bessel_identity": True, "NLO_density_period_difference": True,
           "CDD_maximal_degree_checks": 3, "thermal_word_mode_checks": len(catalan_checks)})


if __name__ == "__main__":
    main()
