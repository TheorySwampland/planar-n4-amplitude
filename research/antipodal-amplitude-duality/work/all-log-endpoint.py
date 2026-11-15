# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""All-log endpoint invariance under the period-free source deformation."""

from math import comb, factorial
from pathlib import Path
import json

import sympy as sp

q, z, w, r, s, ell = sp.symbols("q z w r s ell")


def endpoint(poly):
    return sp.expand(sum(
        coefficient*(-ell)**a*ell**b/(factorial(a)*factorial(b))
        for (a, b), coefficient in sp.Poly(sp.expand(poly), z, w).terms()
    ))


def shuffle_x_mixed(poly):
    return -z*z*sp.diff(poly, z)+w*w*sp.diff(poly, w)+(-z+w)*poly


def born_endpoint(k):
    if k == 0:
        return sp.Integer(0)
    return sp.expand(sum(
        sp.Rational(2, 2**k)*comb(k-1, a-1) *
        (-ell)**a*ell**(k+1-a)/(factorial(a)*factorial(k+1-a))
        for a in range(1, k+1)
    ))


def main():
    inverse_r = r/(1-q*r*r)
    inverse_s = s/(1-q*s*s)
    c = 2*inverse_r*inverse_s/(inverse_r+inverse_s)
    g = ((1-q*r*r)*(1-q*s*s)*(1-q*r*s) /
         ((1+q*r*r)*(1+q*s*s)))
    jacobian = (
        sp.diff(inverse_r, r)/inverse_r *
        sp.diff(inverse_s, s)/inverse_s)
    assert sp.factor(c*g*jacobian-2/(r+s)) == 0
    assert sp.factor(
        -ell/inverse_r+ell/inverse_s+q*ell*(s-r)+ell/r-ell/s) == 0

    # The mixed monotone quotient of shuffle multiplication is exact.
    for a in range(1, 4):
        for b in range(1, 4):
            monomial = z**a*w**b
            assert sp.expand(endpoint(shuffle_x_mixed(monomial)) -
                             2*ell*endpoint(monomial)) == 0

    # A direct third-source-order expansion checks the formal implementation.
    chi_z = z-q*z**3+2*q*q*z**5-5*q**3*z**7
    chi_w = w-q*w**3+2*q*q*w**5-5*q**3*w**7
    thermal = ((1-q*chi_z**2)*(1-q*chi_w**2)*(1-q*chi_z*chi_w) /
               ((1+q*chi_z**2)*(1+q*chi_w**2)))
    thermal = sp.expand(thermal.series(q, 0, 4).removeO())
    phase = sp.expand(sp.exp(q*ell*(chi_w-chi_z)).series(q, 0, 4).removeO())
    checks = []
    for k in (1, 3):
        series = sp.Poly(sp.expand(
            thermal*phase*((chi_z+chi_w)/2)**k), q)
        for m in range(4):
            coefficient = sp.cancel(
                2*z*w*series.coeff_monomial(q**m)/(z+w))
            observed = sp.simplify(endpoint(coefficient))
            expected = born_endpoint(k) if m == 0 else 0
            assert sp.expand(observed-expected) == 0
            checks.append({"moment": k, "source_order": m,
                           "finite_part": str(observed)})

    record = {
        "scope": "All-order maximal-length endpoint of the period-free FF source primitive; physical contour and amplitude identification remain separate",
        "coupling": "q=g^2",
        "normalization": "Moment k is partial_t^k P_FF(g,t) at t=0",
        "source_eigen_off_diagonal": "2 z w G exp(t(chi(z)+chi(w))/2)/(z+w)",
        "G": "(1-q r^2)(1-q s^2)(1-q r s)/[(1+q r^2)(1+q s^2)], r=chi(z),s=chi(w)",
        "mixed_shuffle": "M_X=-z^2 partial_z+w^2 partial_w-z+w",
        "endpoint_shuffle": "E_0 M_X=2 ell E_0",
        "normal_ordered_momentum_at_endpoint": "exp[q ell(s-r)]",
        "inverse_coordinate": "z=r/(1-q r^2), w=s/(1-q s^2)",
        "source_jacobian_identity": "c G dz/z dw/w=2 dr ds/(r+s)",
        "exponent_identity": "-ell/z+ell/w+q ell(s-r)=-ell/r+ell/s",
        "positive_moment_endpoint": "2^(1-k) Res_(r=s=0) (r+s)^(k-1) exp(-ell/r+ell/s) dr ds; independent of q",
        "zeroth_moment": "Reversal and U/B-exchange invariance imply symmetric block coefficients at odd total weight, hence zero finite part",
        "all_positive_source_order": "FP[q^m partial_t^k P_FF]=0 for every m>=1 and k>=0",
        "born_endpoint_retained": "FP[q^0 partial_t^k P_FF]=T_k(0,ell), including T_0=0",
        "exact_rational_identity": True,
        "finite_implementation_check": checks,
        "proof": "Formal residue substitution and symmetry proof in all-log-endpoint.md",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"source_jacobian_identity": True, "momentum_exponent_identity": True,
           "direct_coefficients_checked": len(checks)})


if __name__ == "__main__":
    main()
