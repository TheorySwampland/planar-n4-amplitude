# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Normalize the BFKL Fourier–Mellin kernel on the antipodal boundary line."""

from pathlib import Path
import json
import sympy as sp


def main():
    u,v = sp.symbols("u v")
    b = 1-u
    w = b-v
    hu = v*w/((1-v)*(1-w))
    hv = u*w/((1-u)*(1-w))
    hw = u*v/((1-u)*(1-v))
    lam = sp.factor(1-hv)
    x = sp.factor(hw/lam)
    y = sp.factor(hu/lam)
    assert sp.cancel(lam-v/(b*(u+v)))==0
    assert sp.cancel(x-u*(u+v)/(1-v))==0
    assert sp.cancel(y-b*(b-v)/(1-v))==0
    assert sp.cancel(sp.limit(x,v,0)-u*u)==0
    assert sp.cancel(sp.limit(y,v,0)-b*b)==0
    assert sp.factor(sp.limit(hw*hu/(v*v),v,0))==1

    A,B,Y,Z2,Z3 = sp.symbols("A B Y zeta2 zeta3")
    Du,Db,Tu,Tb = sp.symbols("Li2u Li2b Li3u Li3b")
    l,h = B-A,-A
    ratio_li2 = -Db-A*A/2
    ratio_li3 = Z3+Z2*A-B*A*A/2+A**3/6-Tu-Tb
    L1,L0 = l-2*h,2*l
    L3 = 2*ratio_li3-2*l*ratio_li2-2*l*l*h+sp.Rational(2,3)*l**3
    IE = sp.expand(L1*L1-L0*L0/4)
    assert sp.expand(IE-4*A*B)==0
    g0 = sp.expand(-L3+L1**3/6+L0*L0*L1/8)
    canonical = 2*(Tu+Tb-A*Du-B*Db-Z3)
    assert sp.expand((g0-canonical).subs(Db,Z2-A*B-Du))==0
    IE2 = sp.expand(-L3+sp.Rational(2,3)*L1**3)
    assert sp.expand((IE2-canonical-2*A*B*(A+B)).subs(Db,Z2-A*B-Du))==0
    root_tail = 8*(-Tu-Tb+A*Du+B*Db)-4*A*B*Y
    clockwise_tail = -4*(Y*A*B+canonical)
    assert sp.expand(clockwise_tail-root_tail-8*Z3)==0

    nu = sp.symbols("nu")
    e0 = sp.polygamma(0,1+sp.I*nu)+sp.polygamma(0,1-sp.I*nu)-2*sp.polygamma(0,1)
    e0series = sp.series(e0,nu,0,5).removeO().expand()
    assert sp.simplify(e0series-(2*sp.zeta(3)*nu**2-2*sp.zeta(5)*nu**4))==0

    record = {
        "scope":"Regge kernel and boundary normalization; no proof of cut/restriction interchange",
        "source":["https://arxiv.org/html/1207.0186v2, equations (2.4), (2.6)–(2.18), (4.4), (4.10), (4.17)–(4.18), (A.4)",
                  "https://arxiv.org/html/1407.3766v2, footnote 7, equations (27), (60), (73), and appendix A.4 contour convention"],
        "standard_cross_ratio_order":["hat_v","hat_w","hat_u"],
        "physical_regge_coordinate":"z=b/u>0; z is DDP w, while its SVHPL argument is -z",
        "lambda_exact":str(lam),"x_exact":str(x),"y_exact":str(y),
        "energy_scale":"Y+log(u*b)=log(v)+O(v), Y=log(1-hat_v)",
        "coupling":"a=2*g^2; gamma_K(a)=2*Gamma_cusp(g)",
        "rapidity":"nu_BCHS=2*nu_DDP",
        "signature":"(-1)^n survives on the positive real Regge line",
        "transform":"I[f]=(1/pi)*sum_n(-1)^n*integral_R dnu z^(2*i*nu)*f(nu,n)/(nu^2+n^2/4)",
        "LLA_coefficient_a":"g_(L-1)^(L)=I[E^(L-1)]/[4*(L-1)!]",
        "LLA_clockwise_tail_g":"-2^(L-2)*Y^(L-1)*I[E^(L-1)]/(L-1)!",
        "I1":"2*log(u*b)","IE":str(IE),"IE2":str(canonical+2*A*B*(A+B)),
        "g0_two_loop":str(canonical),
        "clockwise_tail_g4_minus_root_representative":str(sp.expand(clockwise_tail-root_tail)),
        "zero_mode_E_series":str(e0series),
        "exact_checks":True,
    }
    directory = Path(__file__).resolve().parent
    (directory/"bfkl-real-line-kernel.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(record,indent=2))


if __name__=="__main__":
    main()
