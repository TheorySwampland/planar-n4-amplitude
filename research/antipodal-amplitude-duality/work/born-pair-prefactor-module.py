# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact finite highest-length prefactor modules for the localized Born pairs."""

from pathlib import Path
import json

import sympy as sp


def main():
    a,x = sp.symbols("A x")
    poles = {"0":sp.Integer(0),"+1":sp.Integer(1),"-1":sp.Integer(-1),"+A":a,"-A":-a}
    cases = {
        "fermion":{"spin":sp.Integer(1),"basis":[sp.Integer(1),1/(a*a-1)],
                   "seed":[-2,-4],"physical_contact":[2,0]},
        "gluon":{"spin":sp.Rational(3,2),"basis":[a,1/a,a/(a*a-1)],
                 "seed":[0,0,-2],"physical_contact":[0,0,0]},
    }
    output = {
        "scope":"Exact all-weight highest-iterated-length prefactor closure, not a finite-loop fit",
        "variable":"A=exp(2 sigma)",
        "cutoff":"lower endpoint A(1-delta), upper start A/(1-delta), inherited from z<1-delta",
        "virtual_top_term":"-2 R_i(A) F_i(A) log(delta); independent log(2) does not enter length n+1",
        "matrix_convention":"row=output rational prefactor, column=input rational prefactor",
        "pole_order":[*poles],"case":{},
    }
    for name,case in cases.items():
        spin,basis = case["spin"],case["basis"]
        n = len(basis)
        matrices = {side:{label:sp.zeros(n) for label in poles} for side in ("lower","upper")}
        remainders = {side:[] for side in ("lower","upper")}
        for column,rational in enumerate(basis):
            rx = rational.subs(a,x)
            kernels = {
                "lower":sp.cancel(2*a**(2-2*spin)*x**(2*spin-1)*rx/(x*x-a*a)),
                "upper":sp.cancel(-2*a**(2*spin)*rx/(x**(2*spin-1)*(x*x-a*a))),
            }
            for side,kernel in kernels.items():
                logarithmic = 0
                for label,pole in poles.items():
                    # A finite Taylor coefficient gives the residue even when
                    # x=0 has a higher-order rational pole.
                    residue = sp.factor(sp.residue(kernel,x,pole))
                    if not residue:
                        continue
                    coefficients = sp.symbols(f"c0:{n}")
                    polynomial = sp.Poly(sp.together(residue-sum(c*r for c,r in zip(coefficients,basis))).as_numer_denom()[0],a)
                    solutions = sp.solve(polynomial.all_coeffs(),coefficients,dict=True)
                    assert len(solutions)==1 and set(solutions[0])==set(coefficients)
                    for row,c in enumerate(coefficients):
                        value = solutions[0][c]
                        assert value.is_Rational
                        matrices[side][label][row,column] = value
                    assert sp.cancel(residue-sum(matrices[side][label][row,column]*basis[row] for row in range(n)))==0
                    logarithmic += residue/(x-pole)
                remainder = sp.factor(kernel-logarithmic)
                # These are the only nonlogarithmic kernel pieces; their
                # rational primitives prove the loss of one iterated length.
                primitive = sp.Integer(0)
                if remainder:
                    if name=="gluon" and side=="lower" and column==0:
                        primitive = x*x/a
                    elif name=="gluon" and side=="upper" and column==1:
                        primitive = -a/(x*x)
                    else:
                        raise AssertionError((name,side,column,remainder))
                assert sp.cancel(sp.diff(primitive,x)-remainder)==0
                remainders[side].append({"input":column,"kernel_remainder":str(remainder),"rational_primitive":str(primitive)})
        def array(matrix):
            return [[str(value) for value in row] for row in matrix.tolist()]
        # The lower and upper endpoint residues cancel the virtual log(delta).
        assert matrices["lower"]["+A"]==sp.eye(n)
        assert matrices["upper"]["+A"]==-sp.eye(n)
        record = {
            "spin":str(spin),"dimension":n,"basis":[str(r) for r in basis],
            "seed_coefficient_of_logA":case["seed"],
            "physical_contact_coefficient_of_logA":case["physical_contact"],
            "residue_matrix":{side:{label:array(matrix) for label,matrix in values.items()} for side,values in matrices.items()},
            "nonlogarithmic_remainder":remainders,
            "exact_kernel_decomposition":True,
            "endpoint_residue_check":True,
        }
        output["case"][name] = record
    # The fermion contact is annihilated by the original kernel before any
    # approximation: log(A/z)+log(Az)=2log(A).
    output["fermion_contact_annihilated"] = True
    Path(__file__).with_suffix(".json").write_text(json.dumps(output,indent=2)+"\n")
    print({name:{"dimension":r["dimension"],"basis":r["basis"]} for name,r in output["case"].items()})


if __name__=="__main__":
    main()
