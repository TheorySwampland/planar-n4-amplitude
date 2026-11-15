# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact local tests for specializing a cut pairing before physical lifting.

These are algebraic diagnostic models, not an assertion that the physical
six-point module has the modeled normal residue or cut degeneration.
"""

from pathlib import Path
import json

import sympy as sp


def strings(matrix):
    return [[str(value) for value in row] for row in matrix.tolist()]


def main():
    directory = Path(__file__).resolve().parent
    n = sp.Matrix([[0,1],[0,0]])
    regular = n.nullspace()[0]
    regular_dual = n.T.nullspace()[0]
    assert (regular_dual.T*regular)[0] == 0
    # The correct dual is V^*/im(N^T), represented here by (1,0).
    quotient_representative = sp.Matrix([1,0])
    assert (quotient_representative.T*regular)[0] == 1
    assert (regular_dual.T*regular)[0] == 0
    s,a,b,z = sp.symbols("s a b z", nonzero=True)
    evaluations = sp.Matrix([[1,s],[1,-s]])
    jets = sp.Matrix([[sp.Rational(1,2),sp.Rational(1,2)],
                      [1/(2*s),-1/(2*s)]])
    assert jets*evaluations == sp.eye(2)
    raw_residue = sp.Matrix([(a+b*s)/(2*s),-(a-b*s)/(2*s)])
    assert sp.simplify(sum(raw_residue)-b) == 0
    assert sp.residue((a+b*z)/z**2,z,0) == b
    assert evaluations.subs(s,0).rank() == 1
    record = {
        "scope":"Exact local obstruction models; no physical normal-monodromy claim",
        "invariant_dual":{
            "normal_residue":strings(n),
            "regular_vector":strings(regular),
            "regular_dual_vector":strings(regular_dual),
            "naive_restricted_pairing":"0",
            "correct_dual":"V^*/im(N^T)",
            "quotient_representative":strings(quotient_representative),
            "quotient_pairing":"1",
        },
        "coalescing_cut":{
            "polynomial":"z^2-s^2",
            "evaluation_matrix":strings(evaluations),
            "determinant":str(evaluations.det()),
            "rank_at_s_zero":evaluations.subs(s,0).rank(),
            "jet_reconstruction":strings(jets),
            "reconstructed_pairing":strings(jets*evaluations),
            "raw_residue":strings(raw_residue),
            "sum_at_coalescence":"b = residue((a+b*z)*dz/z^2,z=0)",
        },
        "reverse_residue_order":{
            str(count):(-1)**(count*(count-1)//2) for count in range(1,9)
        },
    }
    (directory/"cut-specialization.json").write_text(json.dumps(record,indent=2)+"\n")
    print("Exact invariant/quotient, coalescing-cut, and orientation identities passed.")


if __name__ == "__main__":
    main()
