# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact obstruction to a direct auxiliary-leg gluing of the collinear source."""

from pathlib import Path
import json

import sympy as sp


def main():
    u, v, z, q2 = sp.symbols("u v z q2")
    w = 1-u-v
    s = 1-u
    # P1,P2,P are null and sum to q. A+B=-q. In hexagon order
    # (P1,P2,z*P,A,B,(1-z)*P), these four invariants do not depend
    # on the individual auxiliary null momenta A and B.
    s12 = u*q2
    s45 = q2
    s123 = q2*(u+z*s)
    s345 = q2*(1-z*s)
    unfolded = sp.factor(s12*s45/(s123*s345))
    expected = u/(u+s**2*z*(1-z))
    assert sp.cancel(unfolded-expected) == 0
    minimum = 4*u/(1+u)**2
    # The denominator is maximal at z=1/2 for real 0<z<1.
    assert sp.cancel(expected.subs(z, sp.Rational(1,2))-minimum) == 0
    target = v*w/((1-v)*(1-w))
    symmetric = {u:sp.Rational(1,3),v:sp.Rational(1,3)}
    symmetric_target = target.subs(symmetric)
    symmetric_minimum = minimum.subs(symmetric)
    roots = sp.solve(sp.together((unfolded-target).subs(symmetric)), z)
    assert symmetric_target == sp.Rational(1,4)
    assert symmetric_minimum == sp.Rational(3,4)
    assert set(roots) == {sp.Rational(1,2)-sp.sqrt(2)*sp.I,
                         sp.Rational(1,2)+sp.sqrt(2)*sp.I}
    Y = sp.symbols("Y")
    regulator = Y/(1-Y)
    assert sp.cancel(regulator+regulator.subs(Y,1/Y)+1) == 0
    result = {
        "scope":"Rejects finite generic auxiliary-leg unfolding with real positive source fraction; not the antipodal duality",
        "hexagon_order":["P1","P2","z*P","A","B","(1-z)*P"],
        "constraint":"P1+P2+P=q, A+B=-q, all six hexagon edges null",
        "source_fraction":"z=tau/(1+tau), 0<z<1",
        "unfolded_cross_ratio":str(unfolded),
        "denominator_identity":str(u+s**2*z*(1-z)),
        "lower_bound":str(minimum),
        "target_cross_ratio":str(target),
        "symmetric_target":str(symmetric_target),
        "symmetric_lower_bound":str(symmetric_minimum),
        "symmetric_complex_fraction":list(map(str,roots)),
        "outside_split_pair":"s34=0 gives an ordinary hexagon collinear divisor when auxiliary invariants remain generic",
        "cut_count":{
            "Grassmann_degree":"k_left+k_right=r-2 for an MHV r-particle cut",
            "loop_count":"L_left+L_right=L-r+1",
            "two_particle":"MHV factors, total L-1 loops",
            "three_particle":"One NMHV and one MHV factor, total L-2 loops",
        },
        "gluing_regulator":"Y/(1-Y)",
        "regulator_identity":"R(Y)+R(1/Y)=-1",
        "caution":"The regulator identity alone does not transform the full Grassmannian measure or implement a symbol antipode",
    }
    directory = Path(__file__).resolve().parent
    (directory/"source-cut-gluing.json").write_text(json.dumps(result,indent=2)+"\n")
    print("Unfolded U:",unfolded)
    print("Symmetric positive-contour lower bound:",symmetric_minimum)
    print("Symmetric antipodal target:",symmetric_target)
    print("Required symmetric z:",roots)


if __name__ == "__main__":
    main()
