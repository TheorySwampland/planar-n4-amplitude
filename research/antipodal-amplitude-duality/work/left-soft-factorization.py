# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact OPE coordinates of the two left regulated regions."""

from pathlib import Path
import json
import sympy as sp


def main():
    e,u,v,tau,T = sp.symbols("e u v tau T")
    w=1-u-v
    den=1-e+e**2
    edge=1-e+tau
    uu=[(u-e*(u+v))/den,(tau*v-e*(u+v))/edge,e**2*w/den,w/edge]
    vv=[0,(v+e**2)/den,w,(1+tau*u)/edge]
    vv[0]=1+uu[0]-uu[2]-vv[3]
    aa=(v+e**2)/(1-e-v)              # T_ope^2
    bb=e**2/v                       # T_2^2
    cc=(u-e*(u+v))*(v+e**2)/(v*w*(1-e-v))   # S_ope^2
    dd=(u-e*(u+v))*(v+e**2)**2/(v*(1-e-v)**2*(tau*v-e*(u+v)))
    hh=sp.factor(sp.cancel(dd/cc*(1/uu[3]-1-aa)-(1+dd+aa+bb)))
    fsquare=sp.factor(sp.cancel(hh**2/(dd*bb)))
    reconstructed=[
        aa*bb/((aa+1)*(cc+aa+bb+1)),
        1/(1+aa+cc/dd*(hh+1+dd+aa+bb)),
        cc/((aa+1)*(cc+aa+bb+1)),
        cc*aa/dd/(1+aa+cc/dd*(hh+1+dd+aa+bb)),
        (bb+1)/(cc+aa+bb+1),aa/(aa+1),
    ]
    target=[uu[2],uu[3],uu[0],uu[1],vv[2],vv[1]]
    residual=[sp.factor(sp.cancel(a-b)) for a,b in zip(reconstructed,target)]
    if any(x != 0 for x in residual):
        raise ValueError(residual)
    def leading(expression,path):
        expression=sp.cancel(expression.subs(tau,path))
        numerator,denominator=sp.fraction(expression)
        pn,pd=sp.Poly(numerator,e),sp.Poly(denominator,e)
        an=min(m[0] for m,c in pn.terms())
        ad=min(m[0] for m,c in pd.terms())
        coefficient=sp.factor(pn.coeff_monomial(e**an)/pd.coeff_monomial(e**ad))
        return {"epsilon_power":an-ad,"coefficient":str(coefficient)}
    result={
        "coordinate_convention":"Dixon-Xin OPE variables after cycling labels by two",
        "invariant_reconstruction_residual":[str(x) for x in residual],
        "T_ope_squared":str(aa),"S_ope_squared":str(cc),
        "T2_squared":str(bb),"S2_squared":str(dd),
        "F2_plus_inverse_squared":str(fsquare),"region":{},
        "spinor_determinant_soft_vs_hard4":str(-w),
        "spinor_determinant_soft_vs_hard2":str(u+v-v*T),
    }
    for name,path in (("left",e*T),("nested",e*(u+v)/v+e**2*T)):
        result["region"][name]={
            "path":str(path),
            "T2_squared":leading(bb,path),"S2_squared":leading(dd,path),
            "F2_plus_inverse_squared":leading(fsquare,path),
            "chiral_expansion_parameter_squared":leading(bb*fsquare,path),
        }
    destination=Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
