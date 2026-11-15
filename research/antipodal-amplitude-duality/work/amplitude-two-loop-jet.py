# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Full first collinear jet of the GSVV remainder on the antipodal surface."""

from pathlib import Path
import json
import math

import mpmath as mp
import sympy as sp


def main():
    u,t,L = sp.symbols("u t L")
    b = 1-u
    p = sp.pi
    p4 = lambda z: -z**4/24-p*p*z*z/12-7*p**4/360
    p2 = lambda z: -z*z/2-p*p/6
    # t=log((1-u)/u), L=log(v). Each pair gives coefficients v^0,v^1.
    sum_li2 = (sp.expand(p2(-t-L)+p2(t-L)),
               sp.expand((-(-t-L)+(t-L))/b+b/u+u/b-1/(u*b)))
    sum_li4 = (sp.expand(p4(-t-L)+p4(t-L)),
               sp.expand((sp.diff(p4(t),t).subs(t,-t-L)-sp.diff(p4(t),t).subs(t,t-L))/b
                         +b/u+u/b-1/(u*b)))
    sum_j = ((t**4+L**4)/24-7*p**4/180,
             1-L+L*L/2-t**3/(6*b))
    constant = sp.expand(8*sum_j[0]-2*sum_li4[0]-sum_li2[0]**2/2+13*p**4/45)
    first = sp.factor(8*sum_j[1]-2*sum_li4[1]-sum_li2[0]*sum_li2[1])
    expected = 2*L*L-8*L+12-2*t*t-2*p*p/3
    assert constant == 0
    assert sp.cancel(first-expected) == 0
    tau,sigma = sp.symbols("tau sigma")
    ope = sp.expand(first.subs({L:-2*tau,t:2*sigma}))
    assert ope == 8*(tau*tau-sigma*sigma)+16*tau+12-2*p*p/3

    mp.mp.dps = 90
    def l4(d):
        z = -d
        log_product = 2*mp.log(d)
        value = log_product**4/384
        for m in range(4):
            n = 4-m
            twice_ell = mp.polylog(n,z)-(-1)**n*mp.polylog(n,1/z)
            value += (-1)**m*log_product**m*twice_ell/(2**m*math.factorial(m))
        return value
    def full_gsvv(a,beta):
        gamma = 1-a-beta
        ratios = (a,beta,gamma)
        aa = [ratios[i]/(ratios[(i+1)%3]*ratios[(i+2)%3]) for i in range(3)]
        dd = [(1-z)/z for z in ratios]
        q = sum(mp.polylog(2,-z) for z in aa)
        return 4*(sum(l4(z) for z in dd)-sum(mp.polylog(4,-z) for z in aa)/2-q*q/8+mp.pi**4/72)
    numerical = []
    fixed_u = mp.mpf(2)/5
    for power in (6,7):
        v = mp.mpf(10)**(-power)
        logv,logratio = mp.log(v),mp.log((1-fixed_u)/fixed_u)
        predicted = v*(2*logv**2-8*logv+12-2*logratio**2-2*mp.pi**2/3)
        actual = full_gsvv(fixed_u,v)
        error = actual-predicted
        numerical.append({"u":"2/5","v":f"1e-{power}",
                          "actual":mp.nstr(actual,35),"first_jet":mp.nstr(predicted,35),
                          "error":mp.nstr(error,20),
                          "error_over_v2_logv2":mp.nstr(error/(v*v*logv*logv),20)})
    assert abs(mp.mpf(numerical[1]["error"])/mp.mpf(numerical[0]["error"])) < mp.mpf("0.02")
    result = {
        "scope":"Complete two-loop six-point remainder restricted before expansion; not a truncated OPE sector",
        "source":"Goncharov-Spradlin-Vergu-Volovich arXiv:1006.5703v2 equations (2)-(6)",
        "source_url":"https://arxiv.org/html/1006.5703v2#S2",
        "normalization":"4 times the historical GSVV two-loop remainder, in g²=lambda/(4*pi)²",
        "domain":"0<u<1, 0<v<1-u; w=1-u-v; limit v->0 at fixed u",
        "notation":{"t":"log((1-u)/u)","L":"log(v)"},
        "restriction":"x_i^+=x_i^-=-d_i; J=0; 1-1/hat_u_i=-a_i",
        "restricted_formula":"8 sum_i Jhat4(d_i)-2 sum_i Li4(-a_i)-(sum_i Li2(-a_i))²/2+13*pi^4/45",
        "Jhat4":"Li4(-d)-t Li3(-d)+t² Li2(-d)/2-t³ Li1(-d)/6, t=log(d)",
        "sum_Li2_coefficients":[str(sp.factor(value)) for value in sum_li2],
        "sum_Li4_coefficients":[str(sp.factor(value)) for value in sum_li4],
        "sum_Jhat4_coefficients":[str(sp.factor(value)) for value in sum_j],
        "constant_jet":str(constant),"first_v_coefficient":str(expected),
        "first_T2_coefficient":str(ope),
        "one_gluon_coefficient_match":True,
        "higher_twist_scope":"The summed additional sectors have no net T² contribution at two loops; no individual-sector or all-loop exclusion follows",
        "numerical_sanity":numerical,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key not in ("numerical_sanity",)})


if __name__ == "__main__":
    main()
