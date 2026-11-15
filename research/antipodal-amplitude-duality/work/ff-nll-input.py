"""Exact algebra for the first-power FF NLL source insertion.

Run with ``uv run --with sympy ff-nll-input.py``.  This checks the algebra
connecting primary-source measure/pentagon/terminal expansions; it does not
test the terminal bootstrap ansatz against independent form-factor data.
"""

import json
from pathlib import Path

import sympy as s


def main():
    ar, aq, tr, tq, pi = s.symbols("A_r A_q t_r t_q pi")
    mr = -2*pi**2/3 + 3*pi**2*tr**2/2 - ar**2/2
    mq = mr.xreplace({ar: aq, tr: tq})
    alpha_sym = (2*pi**2/3 - pi**2*(tr**2+tq**2+tr*tq)/2
                 + ar*aq/2)
    g1 = pi**2*(tr-tq)**2/2
    scalar = (mr+mq)/2 - alpha_sym + g1
    scalar_expected = (-(ar+aq)**2/4
                       + pi**2*(s.Rational(7, 4)*(tr**2+tq**2)
                                - tr*tq/2 - s.Rational(4, 3)))
    assert s.expand(scalar-scalar_expected) == 0

    a, c, r, d, q2, trigamma = s.symbols("A c r d Q2 T")
    mu_fermion = 5/(2*r**2) + pi**2/3 - trigamma - a**2/2 + pi**2*c**2/2
    p_fermion = 1/(2*r**2) + trigamma - pi**2/3 + a**2/2 - pi**2*c**2/2
    fermion = (mu_fermion-p_fermion).subs(trigamma, 1/r**2-pi**2*(c**2-1))
    fermion_expected = -a**2 + 3*pi**2*c**2 - 4*pi**2/3
    assert s.simplify(fermion-fermion_expected) == 0

    mu_gluon = s.Rational(5, 2)*q2+1/d + pi**2/3-trigamma-a**2/2+pi**2*c**2/2
    p_gluon = q2/2+1/d+trigamma-pi**2/3+a**2/2-pi**2*c**2/2
    gluon = (mu_gluon-p_gluon).subs(trigamma, pi**2*(1-c**2)+q2)
    gluon_expected = -a**2+3*pi**2*c**2-4*pi**2/3
    assert s.simplify(gluon-gluon_expected) == 0
    rational_shift = (1/(s.Rational(1, 2)+s.I*r)**2
                      +1/(s.Rational(1, 2)-s.I*r)**2
                      +1/(r+s.I/2)**2+1/(r-s.I/2)**2)
    assert s.simplify(rational_shift) == 0

    r_symbol = s.symbols("r", real=True)
    for hyperbolic in (s.sinh, s.cosh):
        rho = 1/hyperbolic(pi*r_symbol)**2
        thermal = (s.coth(pi*r_symbol) if hyperbolic == s.sinh
                   else s.tanh(pi*r_symbol))
        residue = s.diff(rho, r_symbol, 2)/(2*rho) - pi**2/3
        assert s.simplify(residue-(3*pi**2*thermal**2-4*pi**2/3)) == 0

    result = {
        "status": "exact algebra passed",
        "scalar_density_ratio": str(scalar_expected),
        "fermion_density_ratio": str(fermion_expected),
        "gluon_density_ratio": str(gluon_expected),
        "physical_scope": "conditional on delta terminals and NLO scalar G1",
        "normalization": "coefficient v*g^(2*k+4)*log(v)^k = 2^k/k!*(C_k+k*D_(k-1))",
        "new_physical_validation": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
