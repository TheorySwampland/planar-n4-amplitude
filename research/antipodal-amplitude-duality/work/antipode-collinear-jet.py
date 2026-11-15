# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact six-letter example: symbol reversal does not preserve collinear order."""

from collections import defaultdict
from pathlib import Path
import json

import sympy as sp


def main():
    u,v = sp.symbols("u v", positive=True)
    w = 1-u-v
    letters = (u,v,w,1-u,1-v,1-w)
    basis = [sp.Poly(letter,u,v).monic().as_expr() for letter in letters]
    index = {letter:i for i,letter in enumerate(basis)}
    def logarithm(expression):
        result = defaultdict(int)
        numerator,denominator = sp.fraction(sp.cancel(expression))
        for sign,part in ((1,numerator),(-1,denominator)):
            for factor,exponent in sp.factor_list(part,u,v)[1]:
                monic = sp.Poly(factor,u,v).monic().as_expr()
                result[index[monic]] += sign*exponent
        return {i:value for i,value in result.items() if value}
    def dilog_symbol(argument):
        return {(i,j):-a*b for i,a in logarithm(1-argument).items()
                for j,b in logarithm(argument).items()}
    def combine(*terms):
        result = defaultdict(int)
        for scale,tensor in terms:
            for word,value in tensor.items():
                result[word] += scale*value
        return {word:value for word,value in result.items() if value}

    z = (v/(1-u),v/(u+v),v/((1-u)*(u+v)))
    sign = (1,1,-1)
    f = combine(*[(c,dilog_symbol(a)) for c,a in zip(sign,z)])
    reversed_f = {word[::-1]:value for word,value in f.items()}
    g = combine(*[(c,dilog_symbol(1-a)) for c,a in zip(sign,z)])
    assert reversed_f == g
    # Li2(z)=z+z²/4+O(v³) suffices to determine the first two jets.
    f_series = sp.series(sum(c*(a+a*a/4) for c,a in zip(sign,z)),v,0,3).removeO().expand()
    f_first = sp.cancel(f_series.coeff(v,1))
    f_second = sp.factor(f_series.coeff(v,2))
    assert f_first == 0
    assert sp.cancel(f_second-1/(2*u*(1-u))) == 0
    leading = [sp.cancel(sp.limit(a/v,v,0)) for a in z]
    assert sp.cancel(sum(c*a for c,a in zip(sign,leading))) == 0
    # Euler's identity for Li2(1-z) fixes the subleading jet. On 0<u<1
    # the only logarithms are log(u), log(1-u), and log(v).
    log_leading = (-sp.log(1-u),-sp.log(u),-sp.log(u)-sp.log(1-u))
    g_first = sp.factor(sum(c*a*b for c,a,b in zip(sign,leading,log_leading)))
    expected = sp.log(u)/(1-u)+sp.log(1-u)/u
    assert sp.cancel(g_first-expected) == 0
    assert sp.simplify(g_first.subs(u,sp.Rational(1,2))+4*sp.log(2)) == 0

    # Exact finite graded Frobenius algebra. It checks the recurrence and the
    # order-v inverse with noncommuting matrices, not physical module data.
    r0 = sp.Matrix([[0,0,0,0],[1,0,0,0],[0,2,0,0],[0,0,3,0]])
    r1 = sp.Matrix([[0,0,0,0],[2,0,0,0],[1,-1,0,0],[0,4,5,0]])
    term,h1 = r1,r1.copy()
    for _ in range(1,8):
        term = r0*term-term*r0
        h1 += term
    assert term == sp.zeros(4)
    assert h1-(r0*h1-h1*r0) == r1
    t = sp.symbols("ell")
    power = sp.eye(4)+t*r0+t*t*r0**2/2+t**3*r0**3/6
    inverse_power = sp.eye(4)-t*r0+t*t*r0**2/2-t**3*r0**3/6
    assert power*inverse_power == sp.eye(4)
    boundary = sp.Matrix([[1,0,0,0],[0,1,0,0],[1,3,1,0],[2,0,4,1]])
    forward0,forward1 = power*boundary,h1*power*boundary
    inverse0,inverse1 = boundary.inv()*inverse_power,-boundary.inv()*inverse_power*h1
    assert (forward0*inverse0-sp.eye(4)).applyfunc(sp.expand) == sp.zeros(4)
    assert (forward1*inverse0+forward0*inverse1).applyfunc(sp.expand) == sp.zeros(4)
    assert (inverse1*forward0+inverse0*forward1).applyfunc(sp.expand) == sp.zeros(4)

    record = {
        "scope":"Pure weight-two MPL counterexample to preservation of collinear power order by word reversal; not a physical amplitude counterexample",
        "alphabet":[str(letter) for letter in letters],
        "arguments":[str(argument) for argument in z],
        "coefficient":list(sign),
        "f":"sum_i coefficient_i Li2(argument_i)",
        "g":"sum_i coefficient_i Li2(1-argument_i)-zeta(2)",
        "reversed_symbol_exact":True,
        "f_v_coefficient":str(f_first),
        "f_v2_coefficient":str(f_second),
        "g_v_coefficient":str(expected),
        "g_v_at_half":"-4*log(2)",
        "f_symbol":[[list(word),value] for word,value in sorted(f.items())],
        "g_symbol":[[list(word),value] for word,value in sorted(g.items())],
        "frobenius_first_jet":"H1=(1-ad_R0)^(-1)R1",
        "forward":"U=(1+v H1+O(v²)) v^R0 B(u)",
        "inverse":"U^-1=B(u)^-1 v^-R0 (1-v H1+O(v²))",
        "finite_noncommuting_recurrence_check":True,
        "inverse_jet_check":True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key not in ("f_symbol","g_symbol")})


if __name__ == "__main__":
    main()
