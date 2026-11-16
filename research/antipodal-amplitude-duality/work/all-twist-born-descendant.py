# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Finite certificates for the uniform small-pair residue functional.

No unverified multi-contour T^6 coefficient is evaluated or used here.
"""

from pathlib import Path
import json

import sympy as s


def main():
    a=s.symbols("a",positive=True)
    r,t,d,m=s.symbols("r t d m",real=True)
    n=s.symbols("n",integer=True,nonnegative=True)
    I=s.I
    pole=r-I*a/2
    single=-2*I*(pole**2/(-I*a))
    expected=-(a+2*I*r)**2/(2*a)
    assert s.expand(single-expected)==0
    M2=(4*d*d+22)/((d*d+1)*(d*d+4))
    interaction=4-6/(d*d+1)+8/(d*d+4)
    assert s.cancel(d*d*M2-interaction)==0
    block=-s.Rational(1,2)-I*m+m*m/2
    fermion=-s.Rational(1,2)-I*m+s.Rational(5,16)*m*m
    scalar=-s.Rational(1,2)-I*m+s.Rational(5,2)*m*m/(d*d+9)
    assert s.expand(fermion-block+s.Rational(3,16)*m*m)==0
    assert s.cancel(scalar-block+m*m*(d*d+4)/(2*(d*d+9)))==0
    assert s.simplify(s.factorial(n)/s.factorial(n)**2-1/s.factorial(n))==0
    assert s.simplify(s.factorial(n+1)*(n+1)/s.factorial(n+1)**2-1/s.factorial(n))==0
    data={
        "scope":"Uniform normalized residue functional and block obstruction; matrix resummation and multi-contour evaluation remain open",
        "general_charge_one_small_pair":str(s.factor(expected)),
        "M1":2,"M2":str(M2),"two_pair_interaction":str(interaction),
        "conditional_fermion_excess":str(s.factor(fermion-block)),
        "conditional_scalar_excess":str(s.factor(scalar-block)),
        "small_pair_factorial":"1/n!",
        "fermion_large_pair_prefactor":"rho_psi/2",
        "activities":{"Q":"bound-pair charge a, or 1 for scalar/fermion parent", "Z":"number n of small conjugate pairs", "physical_specialization":"Q = Z = T^2"},
        "exact_assertion_count":6,
        "no_T6_prediction":True,
    }
    path=Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({"certificate":str(path),"assertions":"passed","scope":data["scope"]}))


if __name__=="__main__":
    main()
