# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Kinematic projection of scalar final-entry tails onto the two qbar components."""

from pathlib import Path
import json
import sympy as sp


def main():
    u,v,w=sp.symbols("u v w")
    primitives=[u,v,w,1-u,1-v,1-w]
    abc=[u/(v*w),v/(w*u),w/(u*v),(1-u)/u,(1-v)/v,(1-w)/w]
    def derivative(letter,variable):
        restricted=letter.subs(w,1-u-v)
        return sp.factor(sp.diff(restricted,variable)/restricted)
    primitive_du=sp.Matrix([[1/u,0,-1/w,-1/(1-u),0,1/(1-w)]])
    primitive_dv=sp.Matrix([[0,1/v,-1/w,0,-1/(1-v),1/(1-w)]])
    abc_du=sp.Matrix([[1/u+1/w,-1/u+1/w,-1/u-1/w,-1/(u*(1-u)),0,1/(w*(1-w))]])
    abc_dv=sp.Matrix([[-1/v+1/w,1/v+1/w,-1/v-1/w,0,-1/(v*(1-v)),1/(w*(1-w))]])
    for letters,du,dv in ((primitives,primitive_du,primitive_dv),(abc,abc_du,abc_dv)):
        for index,letter in enumerate(letters):
            for variable,matrix in ((u,du),(v,dv)):
                residual=sp.factor(matrix[index].subs(w,1-u-v)-derivative(letter,variable))
                if residual!=0:
                    raise ValueError("A final-entry projection disagrees with the chain rule")

    z2=sp.Matrix([[0,1,0,0]])
    z3=sp.Matrix([[1,1,u+v,v]])
    pz1=sp.Matrix([[1,0,1,0]])
    triple=sp.Matrix.vstack(z2,z3,pz1)
    covector=sp.Matrix([(-1)**index*triple[:,[j for j in range(4) if j!=index]].det()
                       for index in range(4)])
    if [sp.factor(covector[2]),sp.factor(covector[3])] != [v,1-u-v]:
        raise ValueError("Unexpected dotted measure convention")

    cyclic_dotted=sp.Matrix([[v,-(u+w),v],[w,w,-(u+v)]])
    cyclic_differential=sp.Matrix([[v,-(u+w),v],[v+w,-u,-u]])
    gauge=sp.Matrix([1/(v*w),1/(w*u),1/(u*v)])
    if any(sp.factor(value)!=0 for value in cyclic_dotted*gauge):
        raise ValueError("Cyclic gauge vector is not null")
    if (cyclic_differential[1,:]-cyclic_differential[0,:]) != cyclic_dotted[1,:]:
        raise ValueError("Dotted and ordinary differential maps differ")

    def strings(matrix):
        return [[str(sp.factor(value)) for value in row] for row in matrix.tolist()]
    result={
        "scope":"Purely kinematic projection; no duality or qbar equation validity assumed",
        "constraint":"u+v+w=1",
        "twistor_chart":"mu3=(u+v,v); lambda,q fixed; chi1=chi2=0",
        "dotted_derivative":["partial_u","partial_v-partial_u"],
        "edge3_dotted_vector":["v","w"],
        "primitive_alphabet":["u","v","w","1-u","1-v","1-w"],
        "primitive_qbar_matrix":strings(sp.Matrix.vstack(primitive_du,primitive_dv-primitive_du)),
        "abc_alphabet":["a","b","c","d","e","f"],
        "abc_qbar_matrix":strings(sp.Matrix.vstack(abc_du,abc_dv-abc_du)),
        "def_alphabet":["d","e","f"],
        "def_qbar_matrix":strings(sp.Matrix.vstack(abc_du,abc_dv-abc_du)[:,3:]),
        "cyclic_kernel_order":["K(u,v,w)","K(v,w,u)","K(w,u,v)"],
        "cyclic_qbar_matrix":strings(cyclic_dotted),
        "cyclic_differential_matrix":strings(cyclic_differential),
        "cyclic_null_vector":[str(value) for value in gauge],
        "single_edge_one_form":"v*w*K(u,v,w)*dlog(v/w)",
        "canonical_zero_sum_K":"[u*(w-v)*partial_u f+v*(u+2*w)*partial_v f]/(3*v*w)",
        "checks":{"chain_rule":True,"dotted_measure":True,"cyclic_null_vector":True},
    }
    path=Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
