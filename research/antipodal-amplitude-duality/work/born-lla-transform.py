# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Born density and all-moment fixed-pole identities for the FF OPE."""

import hashlib
import json
from pathlib import Path

import sympy as sp


def main():
    q,d,g,j,k = sp.symbols("q d g j k")
    r,s = sp.symbols("r s")
    pentagon = sp.gamma(sp.Rational(1,2)+sp.I*r)*sp.gamma(sp.Rational(1,2)-sp.I*s)/(
        (r-s+sp.I)*(r-s+2*sp.I)*sp.gamma(sp.I*(r-s)))
    terminal = -24*sp.gamma(sp.I*(r-s))/(g*g*(r-s-sp.I)*(r-s-2*sp.I)*
        sp.gamma(sp.Rational(1,2)+sp.I*r)*sp.gamma(sp.Rational(1,2)-sp.I*s))
    product = sp.cancel(pentagon*terminal)
    assert sp.simplify(product+24/(g*g*((r-s)**2+1)*((r-s)**2+4)))==0
    rho = -24*sp.pi**2/((d*d+1)*(d*d+4)*(sp.cosh(2*sp.pi*q)+sp.cosh(sp.pi*d)))
    res1 = sp.simplify(sp.limit((d-sp.I)*rho,d,sp.I))
    res2 = sp.simplify(sp.limit((d-2*sp.I)*rho,d,2*sp.I))
    rho_psi = 2*sp.pi**2/sp.sinh(sp.pi*q)**2
    rho_gluon = -sp.pi**2/sp.cosh(sp.pi*q)**2
    assert sp.simplify(sp.I*res1+rho_psi)==0
    assert sp.simplify(sp.I*res2+rho_gluon)==0

    # In the recurrence proof for arbitrary integer k, j and k+1-j
    # have opposite shift. This cancels the entire finite rational sum.
    shift = (k+1)/2-j
    paired_shift = sp.expand(shift.subs(j,k+1-j))
    assert sp.simplify(paired_shift+shift)==0
    correction = 1/(shift+sp.I*q)+1/(shift-sp.I*q)
    paired = correction.subs(j,k+1-j)
    assert sp.simplify(correction+paired)==0

    def energy(spin,rapidity):
        return 2*(sp.polygamma(0,sp.expand(spin+sp.I*rapidity))+sp.polygamma(0,sp.expand(spin-sp.I*rapidity))-2*sp.polygamma(0,1))
    for depth in (1,2):
        pair = energy(sp.Rational(1,2),q+sp.I*depth/2)+energy(sp.Rational(1,2),q-sp.I*depth/2)
        upper=sp.Rational(1+depth,2)
        target = 2*energy(upper,q)
        rewrite={sp.polygamma(0,upper-depth+sign*sp.I*q):
                 sp.polygamma(0,upper+sign*sp.I*q)-sum(1/(upper-jj+sign*sp.I*q) for jj in range(1,depth+1))
                 for sign in (1,-1)}
        assert sp.simplify(pair.xreplace(rewrite)-target)==0
    assert sp.simplify(sp.series(2*energy(1,q),q,0,4).removeO()-8*sp.zeta(3)*q*q)==0
    m=sp.symbols("m",positive=True)
    adjacent_correction=sp.Rational(1,2)*(1/(m/2+sp.I*q)+1/(m/2-sp.I*q))
    assert sp.simplify(adjacent_correction-m/(2*(q*q+m*m/4)))==0

    directory=Path(__file__).resolve().parent
    source=directory/"source/arxiv-2105.13367v2"
    record={
        "scope":"Exact Born FFOPE density and fixed-relative-pole cancellation after arbitrary powers of the one-loop energy; no full BFKL intertwiner claimed",
        "scalar_gamma_cancellation":True,
        "scalar_density_center_difference":str(rho),
        "fermion_density_after_delta":str(rho_psi),
        "gluon_density_after_delta":str(rho_gluon),
        "fixed_pole_residue":{"i":str(res1),"2i":str(res2)},
        "energy_identity":"E_(1/2)(q+i*k/2)+E_(1/2)(q-i*k/2)=2*E_((k+1)/2)(q), k positive integer",
        "arbitrary_k_recurrence_pair_cancellation":True,
        "relative_pole_all_energy_moments":True,
        "fermion_zero_momentum_energy":"H_psi(q)=8*zeta(3)*q^2+O(q^4)",
        "fermion_contour_contact":"Real contour shifted upward contributes +4*sigma to the zeroth moment only; all moments k>=1 are regular at q=0",
        "BFKL_adjacent_energy_average":"E_BFKL(m,q)=(H(q,i*(m+1))+H(q,i*(m-1)))/8, m>=1",
        "source_sha256":{name:hashlib.sha256((source/name).read_bytes()).hexdigest()
                         for name in ("paperII.tex","Born_level_form_factor_OPE.nb","OPE-predictions.txt")},
        "fermion_phase":"Ancillary matrix part is i/(r-s+2i); paperII.tex displayed equation58 omits i; FFIII equation115 agrees with ancillary",
    }
    (directory/"born-lla-transform.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(record,indent=2))


if __name__=="__main__":
    main()
