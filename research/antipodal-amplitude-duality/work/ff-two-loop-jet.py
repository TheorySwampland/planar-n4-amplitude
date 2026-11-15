# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Leading collinear jet of the independently integrated BTY remainder."""

from pathlib import Path
import json

import sympy as sp
import mpmath as mp


def main():
    u = sp.symbols("u", positive=True)
    b = 1-u
    a,beta,ell,h,zeta2,zeta3,liu,lib = sp.symbols("A B ell H Z2 Z3 L3u L3b")
    l1,l2,l3 = ell+a-beta,ell+beta-a,ell-a-beta
    polynomial = lambda value: 1-value+value**2/2-value**3/6
    # J4(z)+J4(1/z)=-7*zeta4/4 makes all three J4 arguments small.
    j_coefficient = (l1**3-l2**3-l3**3)/(6*b)
    j_coefficient += 2*u/b*polynomial(l1)+2*b/u*polynomial(l2)-2/(u*b)*polynomial(l3)
    d0 = -(ell**2+(beta-a)**2)/2-2*zeta2
    d1 = 1-ell+beta/(u*b)
    coefficient = j_coefficient-8+sp.Rational(4,3)*ell**3+8*zeta2*ell
    coefficient += -8*h/(u*b)+4*beta**3/(3*b)-4*d0*d1
    coefficient += -2*beta*(a*a+ell*ell+beta*beta)/b+(a+beta+ell)**3/(6*b)
    coefficient = sp.Poly(sp.expand(coefficient),ell)
    assert coefficient.degree() == 1
    c1 = 4*(beta+u)*(a+b)/(u*b)
    assert sp.cancel(coefficient.nth(1)-c1) == 0
    # The trilogarithm Landen identity is checked through its derivative,
    # using the two elementary dilogarithm identities in the note.
    li2u = sp.symbols("L2u")
    derivative_h = (-li2u-beta**2/2)/(u*b)
    derivative_rhs = -li2u/u+(-li2u-beta**2/2)/b-beta**2/(2*u)
    assert sp.cancel(derivative_h-derivative_rhs) == 0
    landen_h = -liu-lib+zeta3+zeta2*beta-a*beta**2/2+beta**3/6
    c0 = -c1-8+8*zeta2+8*(liu+lib-zeta3)/(u*b)
    assert sp.cancel(coefficient.nth(0).subs(h,landen_h)-c0) == 0
    # Both coefficients are symmetric in the limiting nonzero invariants.
    reflect = {u:1-u,a:beta,beta:a,liu:lib,lib:liu}
    assert sp.cancel(c1.subs(reflect,simultaneous=True)-c1) == 0
    assert sp.cancel(c0.subs(reflect,simultaneous=True)-c0) == 0

    mp.mp.dps = 70
    def j4(value):
        logarithm = mp.log(-value)
        return sum((-logarithm)**k/mp.factorial(k)*mp.polylog(4-k,value)
                   for k in range(4))-logarithm**4/48
    def remainder(first,second):
        third = 1-first-second
        values = (first,second,third)
        result = -2*sum(j4(-values[i]*values[(i+1)%3]/values[(i+2)%3]) for i in range(3))
        result -= 8*sum(mp.polylog(4,1-1/value)+mp.log(value)**4/24 for value in values)
        result -= 2*sum(mp.polylog(2,1-1/value) for value in values)**2
        result += sum(mp.log(value)**2 for value in values)**2/2
        result -= mp.log(first*second*third)**4/24+mp.mpf(23)*mp.zeta(4)/2
        return result
    first = mp.mpf(2)/5
    second_limit = 1-first
    aa,bb = mp.log(first),mp.log(second_limit)
    first_coefficient = 4*(bb+first)*(aa+second_limit)/(first*second_limit)
    constant_coefficient = -first_coefficient-8+8*mp.zeta(2)
    constant_coefficient += 8*(mp.polylog(3,first)+mp.polylog(3,second_limit)-mp.zeta(3))/(first*second_limit)
    checks = []
    for power in (4,6):
        second = mp.mpf(10)**(-power)
        actual = remainder(first,second)
        leading = second*(first_coefficient*mp.log(second)+constant_coefficient)
        error = actual-leading
        assert abs(error) < 10*second**2*(1+abs(mp.log(second)))**3
        checks.append({"u":"2/5","v":f"1e-{power}","actual":mp.nstr(actual,30),
                       "leading_jet":mp.nstr(leading,30),
                       "error_over_v2_log_v":mp.nstr(error/(second**2*mp.log(second)),25)})

    result = {
        "source":"arXiv:1201.4170v2, equations (4.32)-(4.33), full function-level remainder",
        "scope":"New leading collinear asymptotic of an independent physical formula; no antipodal identity used",
        "variable":"v->0 at fixed u in (0,1), w=1-u-v",
        "definition":{"b":"1-u","A":"log(u)","B":"log(1-u)"},
        "jet":"R3^(2)=v*(C1*log(v)+C0)+O(v^2*log(v)^3)",
        "C1":"4*(log(1-u)+u)*(log(u)+1-u)/(u*(1-u))",
        "C0":"-C1-8+8*zeta(2)+8*(Li3(u)+Li3(1-u)-zeta(3))/(u*(1-u))",
        "higher_log_coefficients_zero":[2,3],
        "landen_identity":"Li3(-u/(1-u))=-Li3(u)-Li3(1-u)+zeta(3)+zeta(2)*log(1-u)-log(u)*log(1-u)^2/2+log(1-u)^3/6",
        "landen_derivative_check":True,"reflection_check":True,
        "ope_jet":"T^2*(-2*C1(u0)*tau+C0(u0)), u0=1/(1+S^2), T=exp(-tau)",
        "length_three_jet":"[8*Li3(u)+8*Li3(1-u)+4*log(u)*log(1-u)*log(v)]/[u*(1-u)], modulo constants and shorter iterated length",
        "numerical_branch_check":checks,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
