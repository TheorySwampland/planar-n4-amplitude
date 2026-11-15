# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""All-moment highest-length contact from analytically continued pair sewing."""

from math import comb, factorial, prod
from pathlib import Path
import json

import sympy as sp


def main():
    epsilon,ell,q,x,z,j = sp.symbols("epsilon ell q x z j", real=True)
    a = sp.symbols("a", real=True, nonzero=True)
    records = {}
    for k in range(1,13):
        coefficient = sp.Rational((-1)**(k+1)*2**(k+1)*prod(k-2*r for r in range(k)),
                                  factorial(k)*factorial(k+1)*2**k)
        if k%2 == 0:
            expected = sp.Integer(0)
        else:
            m = (k-1)//2
            expected = sp.Rational((-1)**m,4**m*factorial(m)**2*(m+1)*(2*m+1))
        assert coefficient == expected
        boundary = sp.Rational(2,2**k*factorial(k))*sum(
            sp.Rational((-1)**(k+1-r)*comb(k-1,r-1),
                        factorial(r)*factorial(k+1-r)) for r in range(1,k+1))
        assert boundary == -expected/factorial(k)
        # Direct Fourier expression from repeated derivatives of exp(-2 eps ell)/eps.
        polynomial = sum(sp.Rational(factorial(2*k-r),factorial(r)*factorial(k-r))
                         *(4*epsilon*ell)**r for r in range(k+1))
        fourier = (-1)**k*sp.exp(-2*epsilon*ell)*polynomial/(factorial(k)*2**(2*k)*epsilon**(k+1))
        finite = sp.expand(sp.series(fourier,epsilon,0,1).removeO()).coeff(epsilon,0)
        assert sp.simplify(finite-expected*ell**(k+1)) == 0
        if k<=4:
            regular = sp.exp(2*sp.I*ell*q)/(q+sp.I*epsilon)**(k+1)
            upper_residue = sp.diff(regular,q,k).subs(q,sp.I*epsilon)/factorial(k)
            assert sp.simplify(2*sp.I*(-epsilon)**k*upper_residue-fourier) == 0
        # The lower residue's finite part is minus the upper one with ell reversed.
        assert sp.expand(expected*(-ell)**(k+1)-expected*ell**(k+1)) == 0
        records[k] = {"coefficient":str(expected),"contact":str(expected*ell**(k+1)),
                      "BFKL_bilocal_boundary_t_coefficient":str(boundary*ell**(k+1))}

    def measure(qvalue,jvalue):
        return 4*sp.pi**2/(sp.cosh(sp.pi*(qvalue+sp.I*jvalue/2))
                          *sp.cosh(sp.pi*(qvalue-sp.I*jvalue/2)))
    fermion = sp.limit(epsilon**2*measure(epsilon*z,1-2*epsilon),epsilon,0)
    upper_gluon = sp.limit(epsilon**2*measure(sp.I/2+epsilon*z,2-2*epsilon),epsilon,0)
    lower_gluon = sp.limit(epsilon**2*measure(-sp.I/2+epsilon*z,2-2*epsilon),epsilon,0)
    assert sp.simplify(fermion-4/(1+z*z)) == 0
    assert sp.simplify(upper_gluon+4/(1+z*z)) == 0
    assert sp.simplify(lower_gluon+4/(1+z*z)) == 0
    pole_energy = -sp.Rational(1,2)/(epsilon+sp.I*x)-sp.Rational(1,2)/(epsilon-sp.I*x)
    assert sp.cancel(pole_energy+epsilon/(x*x+epsilon*epsilon)) == 0

    # Calibrate the cycle orientation by continuation of a positive mass a
    # through zero. For a<0 the straight-real contour and transported contour differ.
    plus = sp.exp(-2*a*ell)/(2*sp.I*a)
    minus = -sp.exp(2*a*ell)/(2*sp.I*a)
    transported = sp.pi/a*sp.exp(-2*a*ell)
    straight_negative = -sp.pi/a*sp.exp(2*a*ell)
    assert sp.simplify(transported-straight_negative-2*sp.pi*sp.I*(plus-minus)) == 0
    A = sp.symbols("A", positive=True)
    ub = A/(1+A)**2
    assert sp.factor(2*ub*(1+(A+1/A)/2)-1) == 0
    record = {
        "scope":"All-k highest-iterated-length pair-sewing contact; fixed-k meromorphic continuation in j, not an unbounded time-sum interchange",
        "variable":"ell=log(A)=2sigma; u=1/(1+A)",
        "fermion_pinch_measure":"4/(q²+epsilon²)",
        "gluon_pinch_measure":"-4/(x²+epsilon²) at q=+i/2+x and q=-i/2+x",
        "singular_pair_energy":"-epsilon/(x²+epsilon²)",
        "fermion_contact":"C_k=FP_epsilon [(-epsilon)^k/pi integral_R exp(2i ell q)/(q²+epsilon²)^(k+1) dq]",
        "closed_form":"C_(2m)=0(m>=1); C_(2m+1)=(-1)^m ell^(2m+2)/[4^m(m!)²(m+1)(2m+1)]",
        "transported_contour_minus_real":"+circle at q=i(1-j)/2 minus circle at q=-i(1-j)/2, for 1<j<2",
        "fermion_coordinate_FP_minus_physical":"C_k",
        "gluon_coordinate_FP_minus_physical":"cosh(ell)*C_k",
        "complete_normalized_coordinate_FP_minus_physical":"2u(1-u)(1+cosh(ell))*C_k=C_k",
        "BFKL_boundary_identity":"FP_boundary Q_k=-C_k/k! for every k>=1",
        "regular_term_scope":"Regular energy insertions or positive-degree analytic density corrections have Fourier log degree <=k and do not change the length-(k+1) contact",
        "benchmark":records,
        "all_checks_passed":True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key!="benchmark"})


if __name__ == "__main__":
    main()
