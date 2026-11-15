# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Compact coordinate and parity-divisor identity for the extracted source tail."""

from pathlib import Path
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    u,v,e,tau,t = sp.symbols("u v eps tau t")
    w = 1-u-v
    inverse = (t-u)/(1-u*t)
    forward = (tau+u)/(1+u*tau)
    assert sp.cancel(forward.subs(tau,inverse)-t) == 0
    assert sp.cancel(forward.subs(tau,1/tau)-1/forward) == 0
    jacobian = sp.diff(inverse,t)
    kernels_tau = {
        "E1":1/tau-2/(tau+u),
        "E4":-1/tau+2*u/(1+u*tau),
        "T1":-1/tau,
        "O1":1/tau,
    }
    left = 1/(t-u)
    right = -u/(1-u*t)
    target = {"E1":left+right-2/t,"E4":-left-right,
              "T1":-left+right,"O1":left-right}
    for name,value in kernels_tau.items():
        assert sp.cancel(value.subs(tau,inverse)*jacobian-target[name]) == 0
    base = [sp.Matrix([1,0,0,0]),sp.Matrix([0,1,0,0]),
            sp.Matrix([1,1,u+v,v]),
            sp.Matrix([1+e*tau,1-e+e**2,u+v+e*tau,v+e**2])]
    def z(index):
        k=(index-1)%4
        shift=(index-1)//4
        value=base[k]
        return value+sp.Matrix([0,0,shift*value[0],shift*value[1]])
    def dual(index):
        rows=sp.Matrix.vstack(z(index-1).T,z(index).T,z(index+1).T)
        return sp.Matrix([(-1)**j*rows[:,[k for k in range(4) if k!=j]].det()
                          for j in range(4)])
    primary=sp.factor(sp.Matrix.hstack(*(z(i) for i in (3,4,5,7))).det())
    parity=sp.factor(sp.Matrix.hstack(*(dual(i) for i in (3,4,5,7))).det())
    pole=e*v*tau**2+(1-u+e*(u+v-1)-e**2*(u+v))*tau-e
    assert sp.cancel(primary+e*(e*u-u+1)) == 0
    assert sp.cancel(parity-e**4*w**2*pole) == 0
    small=e/(1-u)+e**2*w/(1-u)**2
    assert sp.cancel(sp.series(pole.subs(tau,small),e,0,3).removeO()) == 0
    exact=json.loads((directory/"qbar-endpoint-exact.json").read_text())
    names={"u":u,"v":v,"eps":e,"tau":tau}
    read=lambda value:sp.sympify(value.replace("^","**"),locals=names)
    ordinary=list(map(read,exact["ordinary"]))
    boundary=list(map(read,exact["boundary"]))
    trace=read(exact["triangle_trace"][0])
    u1,u3=read(exact["u"][0]),read(exact["u"][2])
    r2_square=sp.cancel((1-u1-u3)**2-4*u1*u3)
    regulator_denominator=1-e+e**2
    assert sp.cancel(sp.discriminant(pole,tau)-regulator_denominator**2*r2_square) == 0
    field=sp.QQ.frac_field(e,u,v)
    pp=sp.Poly(pole,tau,domain=field)
    def zero_mod_pole(expression):
        numerator,denominator=sp.fraction(sp.cancel(expression))
        pn=sp.Poly(numerator,tau,domain=field)
        pd=sp.Poly(denominator,tau,domain=field)
        assert sp.gcd(pd,pp).degree() == 0
        assert pn.rem(pp).is_zero
    trace_ratio=-sp.diff(pole,tau)/regulator_denominator
    zero_mod_pole(trace/ordinary[0]-trace_ratio)
    zero_mod_pole(pole*(ordinary[0]-boundary[3]))
    zero_mod_pole(trace_ratio**2-r2_square)
    for value in ordinary[1:]+boundary[:3]+[read(exact["triangle_trace"][1])]:
        denominator=sp.denom(sp.cancel(value))
        assert sp.gcd(sp.Poly(denominator,tau,domain=field),pp).degree() == 0
    output={
        "scope":"Exact coordinate and parity-divisor algebra; all-loop source ansatz remains conditional",
        "coordinate":str(forward),"inverse":str(inverse),
        "positive_interval":["u","1/u"],"reciprocal_involution":"tau->1/tau implies t->1/t",
        "tail_coefficient":{"dlog(t-u)":"E1-E4+O1-T1",
                            "dlog(1-u*t)":"E1-E4-O1+T1","dlog(t)":"-2*E1"},
        "primary_spurious_bracket":str(primary),
        "parity_spurious_bracket":str(parity),
        "longitudinal_pole_polynomial":str(pole),
        "small_pole":str(small)+" + O(eps^3)",
        "left_coefficient_identity":"E1-E4+O1-T1 = -(bar_f4-f1+T1)",
        "spurious_root_component":{
            "discriminant":"Disc_tau(P)=(1-eps+eps^2)^2*r2^2",
            "ordinary_boundary_residue":"Res_P(ordinary1)=Res_P(boundary4); scalar O1 denotes the separate odd coefficient",
            "trace_to_ordinary_residue":str(sp.factor(trace_ratio)),
            "left_component":"P_tau=+(1-eps+eps^2)*r2: f1-bar_f4-T1",
            "other_component":"P_tau=-(1-eps+eps^2)*r2: f1-bar_f4+T1",
            "other_component_even_odd":"E1-E4+O1+T1",
            "compact_upper_coefficient":"E1-E4-O1+T1",
            "difference":"2*O1",
        },
        "right_scope":"The other spurious root does not directly give the compact upper coefficient; an extra parity/path identification is missing at nonzero O1",
    }
    (directory/"cut-tail-coordinate.json").write_text(json.dumps(output,indent=2)+"\n")
    print("Compact tail kernels, reciprocal involution, and parity-divisor identity passed.")


if __name__ == "__main__":
    main()
