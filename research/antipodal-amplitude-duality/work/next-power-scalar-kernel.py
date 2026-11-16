# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact four-channel twist-four maximal-length sewing-kernel reduction."""

from pathlib import Path
import json

import sympy as s


def main():
    A, x, u = s.symbols("A x u", nonzero=True)
    D = lambda f: A*s.diff(f,A)
    den = (x+A)*(x+1/A)
    base = {
        "scalar": (-4*x+2*x*x)/den,
        "scalar_rate9": (-x/s.Integer(2)+s.Rational(2,5)*x*x-x**3/s.Integer(10))/den,
        "fermion": 2*(x+1/x)/den,
        "gluon": -(x*x+x**-2)/den,
        "rate3": 4*(x**3+x**-3)/den,
    }
    op_phi0 = lambda f: -f/2-D(f)
    op_phi9 = lambda f: -s.Rational(5,2)*D(D(f))
    op_psi = lambda f: -s.Rational(5,16)*D(D(f))-D(f)-f/2
    op_F = lambda f: -(D(D(f))+2*D(f)+f)/2
    op_2 = lambda f: -D(D(f))/32
    channel = {
        "scalar": op_phi0(base["scalar"])+op_phi9(base["scalar_rate9"]),
        "fermion": op_psi(base["fermion"]),
        "gluon": op_F(base["gluon"]),
        "bound_pair": op_2(base["rate3"]),
    }
    total=s.cancel(sum(channel.values()))
    M=(A*A+A**-2+4*A+2)/4
    standard=1/x-1/(x+A)-1/(x+1/A)
    c=(A*A+4*A+1)/(8*A)
    primitive=-(A+1)**4/(8*(A+x)**2) \
        -(A+1)**4/(8*A*A*(A*x+1)**2) \
        -(A+1)**2*(3*A*A+6*A-5)/(8*A*A*(A*x+1)) \
        +(A+1)**2*(5*A*A+10*A-3)/(8*A*(A+x)) \
        -c*(x+1/x)
    assert s.cancel(total+2*M*standard-s.diff(primitive,x))==0

    residue=lambda R,p:s.factor(s.cancel((x-p)*R).subs(x,p))
    c0p,c0m=[residue(base["scalar"],p) for p in (-A,-1/A)]
    c9p,c9m=[residue(base["scalar_rate9"],p) for p in (-A,-1/A)]
    cp=s.factor(op_phi0(c0p)+op_phi9(c9p))
    cm=s.factor(op_phi0(c0m)+op_phi9(c9m))
    J=s.factor((cp-cm)/2)
    localized_moving=s.factor(op_psi(2*(A*A+1)/(A*A-1))
        +op_F((A**4+1)/(A*(A*A-1)))
        +op_2(4*(A**6+1)/(A*A*(A*A-1))))
    assert s.cancel(cp+cm-4*M)==0
    assert s.cancel(J+localized_moving)==0
    assert s.cancel(op_psi(2)+op_F(A+1/A)+op_2(4*(A*A+1+A**-2))+2*M)==0

    old_prefactor=(1+A)**2/(2*A)
    fixed_u_prefactor=s.factor(-M+old_prefactor-s.diff(old_prefactor,A))
    assert s.cancel(fixed_u_prefactor-(1-A)*(1+A)**3/(4*A*A))==0
    assert s.cancel(fixed_u_prefactor.subs(A,(1-u)/u)-(2*u-1)/(4*u*u*(1-u)**2))==0

    result={
        "scope":"Four-channel bulk coordinate kernel, scalar sign calibrated as in next-twist-normalization; pinch contacts are separate",
        "base_kernel":{name:str(f) for name,f in base.items()},
        "M":str(M),"standard_sewing_kernel":str(standard),
        "scalar_moving_residue_plus":str(cp),"scalar_moving_residue_minus":str(cm),
        "scalar_asymmetric_residue_J":str(J),
        "localized_moving_residue_plus":str(localized_moving),
        "full_simple_residue":{"zero":str(-2*M),"minus_A":str(2*M),"minus_inverse_A":str(2*M)},
        "rational_remainder_primitive":str(primitive),
        "fixed_u_prefactor_if_contacts_cancel":str(fixed_u_prefactor),
        "exact_assertion_count":6,
    }
    path=Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"certificate":str(path),"checks":"passed","simple_kernel":"-2 M(A) times standard sewing kernel"}))


if __name__=="__main__":
    main()
