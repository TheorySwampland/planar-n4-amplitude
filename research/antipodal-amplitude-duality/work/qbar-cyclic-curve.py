# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact cyclic chart and interval maps of the longitudinal conic."""

from pathlib import Path
import json
import sympy as sp


def main():
    u,v,x,t = sp.symbols("u v x t")
    w = 1-u-v
    def cycle(a,b,c,z):
        return b*(z+a)/(c-b*z)
    def tau(a,b,c,z):
        return (b*z-a*c)*(z+1)/((c-b*z)*(z+a))
    c1 = sp.cancel(cycle(u,v,w,x))
    c2 = sp.cancel(cycle(v,w,u,c1))
    c3 = sp.cancel(cycle(w,u,v,c2))
    original_tau = tau(u,v,w,x)
    checks = {
        "C2":c2-w*v*(x+1)/(u*w-v*x),
        "C3_is_deck":c3+u*w/(v*x),
        "tau_cycle":tau(v,w,u,c1)+(1+original_tau)/original_tau,
        "tau_cycle2":tau(w,u,v,c2)+1/(1+original_tau),
        "tau_cycle3":tau(u,v,w,c3)-original_tau,
        "C_at_zero":c1.subs(x,0)-u*v/w,
        "C_at_x0":c1.subs(x,u*w/v)-u/w,
        "C2_at_minus_u":c2.subs(x,-u)-v*w/u,
        "C2_at_zero":c2.subs(x,0)-v/u,
        "C_jacobian":sp.diff(c1,x)-v*(1-u)*(1-v)/(w-v*x)**2,
        "C2_jacobian":sp.diff(c2,x)-v*w*(1-u)*(1-w)/(u*w-v*x)**2,
    }
    checks = {name:sp.factor(value) for name,value in checks.items()}
    if any(value != 0 for value in checks.values()):
        raise ValueError(checks)
    result = {
        "scope":"Strict longitudinal conic; no source-function covariance assumed",
        "external_cycle":"(u,v,w)->(v,w,u)",
        "C1":str(c1),"C2":str(c2),"C3":str(c3),
        "tau_cycle":"-(1+tau)/tau","tau_cycle2":"-1/(1+tau)",
        "common_tau_interval":[["0","infinity"],["-1","0"],["-infinity","-1"]],
        "common_x_interval":[["u*w/v","w/v"],["0","u*w/v"],["-u","0"]],
        "residual":{name:str(value) for name,value in checks.items()},
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
