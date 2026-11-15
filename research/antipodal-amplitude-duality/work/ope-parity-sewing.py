# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact finite-mode parity sewing and the first incorrect naive-BES term."""

import json
from pathlib import Path

import sympy as sp


def main():
    a,b,c = sp.symbols("a b c")
    parity = sp.diag(-1,1)
    kernel = sp.Matrix([[a,b],[-b,c]])
    octagon = kernel+parity*kernel*parity
    assert octagon == sp.diag(2*a,2*c)
    rb = (sp.eye(2)+kernel).inv()
    ro = (sp.eye(2)+octagon).inv()
    sewn = (rb.inv()+parity*rb.inv()*parity-sp.eye(2)).inv()
    assert all(sp.cancel(value)==0 for value in sewn-ro)

    # In the D-weighted basis a phase on the even sector makes the BES
    # quadratic form complex symmetric; parity reverses its imaginary part.
    phase = sp.diag(1,sp.I)
    symmetric = phase.inv()*kernel*phase
    assert symmetric == symmetric.T
    assert symmetric+parity*symmetric*parity == octagon

    r,s,g = sp.symbols("r s g")
    # Here r=tanh(pi*u), s=tanh(pi*v). Differences remove the rapidity-
    # independent term in the even source component kappa_2.
    odd_difference = -sp.pi*g*(r-s)/2+sp.pi**3*g**3*((r-r**3)-(s-s**3))/2
    even_difference = sp.pi**2*g**2*(r*r-s*s)/4
    full = sp.series(2*odd_difference**2*(1-4*sp.zeta(2)*g*g)+4*even_difference**2,g,0,6).removeO().expand()
    expected = sp.pi**2*g*g*(r-s)**2/2+sp.pi**4*g**4*(r-s)**2*(15*r*r+15*s*s+18*r*s-16)/12
    assert sp.simplify(full-expected)==0
    naive = sp.series(2*odd_difference**2*(1-2*sp.zeta(2)*g*g)+4*even_difference**2,g,0,6).removeO().expand()
    mismatch = sp.factor(full-naive)
    assert sp.simplify(mismatch+sp.pi**4*g**4*(r-s)**2/6)==0
    boundary = sp.expand(expected.subs({r:1,s:-1}))
    closed_boundary = sp.series(sp.log(sp.cosh(2*sp.pi*g)),g,0,6).removeO()
    assert sp.simplify(boundary-closed_boundary)==0

    result = {
        "scope":"Algebraic consequences of the published octagon-kernel CDD ansatz, not a physical amplitude/form-factor identity",
        "kernel_identity":"K_oct=K_BES+Pi*K_BES*Pi",
        "resolvent_identity":"R_oct=(R_BES^(-1)+Pi*R_BES^(-1)*Pi-I)^(-1)",
        "two_mode_identity_verified":True,
        "gaussian_phase_symmetrization_verified":True,
        "rapidity_coordinate":{"r":"tanh(pi*u)","s":"tanh(pi*v)"},
        "log_G_through_g4":str(sp.factor(expected)),
        "octagon_minus_naive_BES_through_g4":str(mismatch),
        "published_g4_coefficient_match":True,
        "opposite_rapidity_log_G":"2*pi^2*g^2*(R_oct)[1,1]=(pi^2/2)*Gamma_oct",
        "opposite_rapidity_G_using_octagon_resolvent":"cosh(2*pi*g)",
        "rapidity_limit_scope":"Coefficientwise in weak coupling; a fixed-coupling infinite-mode limit needs extra convergence",
        "opposite_rapidity_g4_check":True,
    }
    directory = Path(__file__).resolve().parent
    (directory/"ope-parity-sewing.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
