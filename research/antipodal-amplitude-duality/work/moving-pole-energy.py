# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Exact local moving-pole algebra for the Born scalar leading-log integral."""

from pathlib import Path
import json

import mpmath as mp
import sympy as sp


def main():
    q,epsilon = sp.symbols("q epsilon",nonzero=True,real=True)
    d=sp.symbols("d")
    polynomial=(d*d+1)*(d*d+4)
    # Trigonometric part of the weighted integration-by-parts identity.
    x,y=sp.symbols("x y",nonzero=True)
    # x=exp(X), y=exp(Y), so this is an exact rational identity.
    trigonometric=(x*x*y*y+1)/(x*x*y*y-1)+(y*y+1)/(y*y-1)-2*(x*y*y-1/(x*y*y))/(x*y*y+1/(x*y*y)-x-1/x)
    assert sp.cancel(trigonometric)==0

    # The pole coefficient extraction is independent of special functions.
    a,h0,h1,h2,rminus,r0,r1,r2=sp.symbols("a h0 h1 h2 rminus r0 r1 r2")
    analytic_density=rminus+r0*epsilon+r1*epsilon**2+r2*epsilon**3
    analytic_energy=h0+h1*epsilon+h2*epsilon**2
    residue=[]
    for power in range(4):
        expression=sp.expand(analytic_density*(a+epsilon*analytic_energy)**power).coeff(epsilon,power)
        residue.append(str(expression.subs(a,4*sp.I)))
    assert sp.expand(sp.sympify(residue[2])- (rminus*(h0*h0+8*sp.I*h1)+8*sp.I*r0*h0-16*r1))==0

    # Independent high-precision checks of the digamma recurrence form at
    # generic nonsingular real q; no inference of an all-loop identity uses
    # these finite samples.
    mp.mp.dps=70
    samples=[]
    for index in (0,1,2,4):
        value=mp.mpf(7)/19
        hk=mp.fsum(1/mp.mpf(j) for j in range(1,index+1))
        direct=2*(mp.digamma(-index+2j*value)+mp.digamma(index+1-2j*value)+2*mp.digamma(index+1)-4*mp.digamma(1))
        n=2*index
        energy=mp.digamma(1+n/2+2j*value)+mp.digamma(1+n/2-2j*value)-2*mp.digamma(1)
        if n:
            energy-=n/(2*((2*value)**2+n*n/4))
        shifted=2*energy+4*hk-2*mp.fsum(1/(j+2j*value) for j in range(-index,index+1))
        if index:
            shifted+=2*index/(4*value*value+index*index)
        error=abs(direct-shifted)
        assert error<mp.mpf('1e-60')
        samples.append({"k":index,"q":"7/19","recurrence_absolute_error":str(error)})
    result={
        "scope":"Local pole and integration-by-parts identities; no physical BFKL intertwiner is asserted",
        "pole":"d0=2*q+i*(2*k+1), k>=0",
        "energy_principal_part":"4*i/epsilon",
        "energy_regular_part":"2*(psi(-k+2*i*q)+psi(k+1-2*i*q)+2*psi(k+1)-4*psi(1))",
        "BFKL_rewrite":"2*E_BFKL(2*k,2*q)+4*H_k+2*k/(4*q^2+k^2)-2*sum_{j=-k}^k 1/(j+2*i*q)",
        "zero_spin_convention":"the term 2*k/(4*q^2+k^2) is zero at k=0",
        "density_residue":"24*pi/(((d0)^2+1)*((d0)^2+4)*sinh(2*pi*q))",
        "weighted_identity":"Res(rho*H*f)=Res(rho*(V*f+4*i*df/depsilon))",
        "V":"4*(psi(k+1-2*i*q-i*epsilon/2)+psi(k+1-i*epsilon/2)-2*psi(1)-i*P'(d0+epsilon)/P(d0+epsilon))",
        "residue_power_0_through_3":residue,
        "trigonometric_identity_exact":True,
        "recurrence_sample":samples,
    }
    path=Path(__file__).resolve().parent/"moving-pole-energy.json"
    path.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
