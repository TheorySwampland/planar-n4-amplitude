# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Rational-coordinate and alphabet closure certificates for Born OPE moments."""

from itertools import combinations
from pathlib import Path
import json

import sympy as sp


def main():
    u,v,x,y,a,z = sp.symbols("u v x y A z")
    b = 1-u
    plus_inverse = b*x/(u*(1-x))
    minus_inverse = u*(1-x)/(b*x)
    plus_jacobian = sp.cancel(sp.diff(plus_inverse,x)/(1-plus_inverse)/(b+u*plus_inverse))
    minus_jacobian = sp.cancel(-sp.diff(minus_inverse,x)/(1-minus_inverse)/(u+b*minus_inverse))
    assert sp.cancel(plus_jacobian-1/(u-x)) == 0
    assert sp.cancel(minus_jacobian-1/(x-u)) == 0
    plus_virtual = sp.cancel(sp.diff(plus_inverse,x)/(1-plus_inverse))
    minus_virtual = sp.cancel(-sp.diff(minus_inverse,x)/(1-minus_inverse))
    assert sp.cancel(plus_virtual-(1/(u-x)-1/(1-x))) == 0
    assert sp.cancel(minus_virtual-(1/(x-u)-1/x)) == 0
    # The two regular virtual integrals contribute log(1-u)/2+log(u)/2.
    def monic_factors(expression,variables):
        numerator,denominator = sp.fraction(sp.cancel(expression))
        factors = set()
        for part in (numerator,denominator):
            for factor,_ in sp.factor_list(part,*variables)[1]:
                factors.add(sp.Poly(factor,*variables).monic().as_expr())
        return factors
    allowed = {sp.Poly(p,u,v).monic().as_expr() for p in (u,v,1-u,1-v,1-u-v)}
    scalar_checks = {}
    # Integrate each Born-seed summand on its own; polynomial numerator
    # y-y²/2 introduces no additional poles.
    seeds = ((1-u+u*y,v+(1-v)*y),(u+(1-u)*y,1-v+v*y))
    for number,polynomials in enumerate(seeds):
        expressions = [sp.resultant(*polynomials,y)]
        for polynomial in polynomials:
            expressions.extend([sp.Poly(polynomial,y).LC(),polynomial.subs(y,0),polynomial.subs(y,1)])
        factors = set().union(*(monic_factors(value,(u,v)) for value in expressions if value!=0))
        assert factors <= allowed
        scalar_checks[f"seed_{number}"] = sorted(map(str,factors))
    punctures = (sp.Integer(0),sp.Integer(1),1-v,u)
    factors = set().union(*(monic_factors(p-q,(u,v)) for p,q in combinations(punctures,2)))
    assert factors <= allowed
    scalar_checks["one_coordinate_pushforward"] = sorted(map(str,factors))

    allowed_pair = {a,a-1,a+1}
    pair_checks = {}
    # Linearity permits the A*z and A/z shifts to be integrated separately.
    # Their moving pole sets must not be mixed into a fictitious common family.
    for name,punctures in (("A_times_z",(0,1,-1,1/a,-1/a)),
                           ("A_over_z",(0,1,-1,a,-a))):
        factors = set().union(*(monic_factors(p-q,(a,)) for p,q in combinations(punctures,2) if p!=q))
        assert factors <= allowed_pair
        pair_checks[name] = sorted(map(str,factors))
    result = {
        "scope":"Exact rational-coordinate identities and endpoint/resultant alphabet closure; physical Born formulas supplied separately",
        "scalar_coordinate":"u=1/(1+exp(2sigma)); gauge=sech(sigma)",
        "plus_y_inverse":str(plus_inverse),"minus_y_inverse":str(minus_inverse),
        "plus_jacobian":str(plus_jacobian),"minus_jacobian":str(minus_jacobian),
        "scalar_operator":"(log(u(1-u))*h(u)+integral_0^u (h(u)-h(x))/(u-x) dx+integral_u^1 (h(u)-h(x))/(x-u) dx)/2",
        "scalar_seed_integrand":"-(y-y²/2)/2 * [1/((1-u+u*y)*(v+(1-v)*y))+1/((u+(1-u)*y)*(1-v+v*y))]",
        "scalar_alphabet":["u","v","1-u","1-v","1-u-v"],
        "scalar_factor_certificate":scalar_checks,
        "pair_coordinate":"A=exp(2sigma)",
        "pair_alphabet":["A","1-A","1+A"],
        "pair_factor_certificate":pair_checks,
        "mixed_shift_warning":"Crossing an A-dependent pole from one summand with an inverse-A pole from the other is unnecessary; integrate the linear summands separately",
        "all_checks_passed":True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
