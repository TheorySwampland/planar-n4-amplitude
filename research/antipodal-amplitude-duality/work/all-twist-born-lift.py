# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact checks for the all-twist Born lift and its projection obstruction."""

from pathlib import Path
import json

import sympy as sp


def main():
    a = sp.symbols("a", positive=True)
    r, s, t = sp.symbols("r s t", real=True)
    I = sp.I
    kernel = -2*t*t/((r-t)**2+a*a/4)
    pole = r-I*a/2
    residue = I*sp.cancel((t-pole)*kernel).subs(t, pole)
    one_pair = -(a+2*I*r)**2/(2*a)
    assert sp.simplify(residue-one_pair) == 0

    m, d = sp.symbols("m d", real=True)
    block_first = -(1+I*m)**2/2
    scalar_first = -sp.Rational(1, 2)-I*m+5*m*m/(2*(d*d+9))
    fermion_first = -sp.Rational(1, 2)-2*I*r+5*r*r/4
    scalar_defect = sp.factor(scalar_first-block_first)
    fermion_defect = sp.factor(fermion_first-block_first.subs(m, 2*r))
    assert sp.cancel(scalar_defect+m*m*(d*d+4)/(2*(d*d+9))) == 0
    assert sp.cancel(fermion_defect+3*r*r/4) == 0

    # A nonzero lift in the kernel of diagonal evaluation is not invariant.
    h1 = 2*(sp.digamma(sp.Rational(3, 2))-sp.digamma(1))
    h2 = 2*(sp.digamma(2)-sp.digamma(1))
    diagonal_defect = sp.expand_log(sp.simplify(h2-h1), force=True)
    assert sp.simplify(diagonal_defect-(4*sp.log(2)-2)) == 0

    Q, Z, z, A = sp.symbols("Q Z z A", positive=True)
    X, Y = Q*A, Q/A
    assert sp.simplify((X.subs({Q:Q*z,A:A*z}, simultaneous=True))-X*z*z) == 0
    assert sp.simplify((Y.subs({Q:Q*z,A:A*z}, simultaneous=True))-Y) == 0
    assert sp.simplify((X.subs({Q:Q*z,A:A/z}, simultaneous=True))-X) == 0
    assert sp.simplify((Y.subs({Q:Q*z,A:A/z}, simultaneous=True))-Y*z*z) == 0

    M2 = (4*d*d+22)/((d*d+1)*(d*d+4))
    interaction = 4-6/(d*d+1)+8/(d*d+4)
    assert sp.cancel(d*d*M2-interaction) == 0
    out = {
        "scope": "Uniform Born lift, independent charge/attachment variables, no global MPL theorem",
        "general_charge_one_attachment": str(one_pair),
        "naive_total_block_scalar_defect": str(scalar_defect),
        "naive_total_block_fermion_defect": str(fermion_defect),
        "diagonal_kernel_example": "(Q-Z)*Q^a*A^(2 i r)",
        "evolved_physical_diagonal": "Q^(a+1)*A^(2 i r)*(h_(a+1)(r)-h_a(r))",
        "diagonal_defect_at_a1_r0": str(diagonal_defect),
        "bound_lift": {"X": str(X), "Y": str(Y)},
        "two_small_pair_interaction": str(interaction),
        "exact_assertion_count": 9,
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"certificate": str(target), "checks": "passed",
                      "projection_defect": str(diagonal_defect)}))


if __name__ == "__main__":
    main()
