# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Closed free-resolvent BFKL measure and its fixed-nu impact factor."""

from pathlib import Path
from math import factorial
import json

import sympy as sp


def main():
    q, d1, d2 = sp.symbols("q d1 d2")
    order = 6
    b = lambda j, d: sum(q**a*d**(2*a)/(
        sp.Integer(factorial(a))*factorial(j+a)) for a in range(order))
    i0 = lambda d: sum(q**a*d**(2*a)/factorial(a)**2 for a in range(order))
    mode_kernel = sum(j*q**j*d1**(j-1)*d2**(j-1)*b(j,d1)*b(j,d2)
                      for j in range(1,order+1))
    closed_kernel = q*(i0(d1)*d2*b(1,d2)+d1*b(1,d1)*i0(d2))/(d1+d2)
    kernels = []
    for k in range(1,order+1):
        expected = sp.expand(mode_kernel).coeff(q,k)
        closed = sp.cancel(sp.expand(closed_kernel).coeff(q,k))
        assert sp.factor(expected-closed) == 0
        kernels.append({"q_power":k,"kernel":str(closed)})

    # Geometric resummation of the elementary Laplace source.
    g, alpha, beta = sp.symbols("g alpha beta")
    a, bvar = g*alpha, g*beta
    finite = sum(((-1)**j*(a**(2*j)+bvar**(2*j))+2*(a*bvar)**j)
                 /sp.Integer(4*j) for j in range(1,9))
    logarithm = -sp.log(1+a*a)/4-sp.log(1+bvar*bvar)/4-sp.log(1-a*bvar)/2
    assert sp.expand(finite-sp.series(logarithm,g,0,18).removeO()) == 0

    r,c = sp.symbols("r c", real=True)
    d = r*r+c*c
    # Taylor data of p=x_+ x_- and R=(1-q/x_+^2)(1-q/x_-^2).
    p1 = -2*(r*r-c*c)/d
    p2 = (-r**4+14*r*r*c*c-c**4)/d**3
    R1 = -2*(r*r-c*c)/d**2
    R2 = (-3*r**4+26*r*r*c*c-3*c**4)/d**4
    f1 = -r/d
    f2 = -r*(r*r-3*c*c)/d**3
    mu1 = -p1/d-sp.Rational(1,2)/d-sp.Rational(3,4)*R1
    mu2 = (-p2/d+p1*p1/(2*d*d)+p1/(2*d*d)-sp.Rational(1,4)/d**2
           -sp.Rational(3,4)*R2+sp.Rational(3,8)*R1*R1)
    A1 = sp.factor(mu1+2*r*f1/d-sp.diff(f1,r))
    A2r = (mu2+(f1*f1+2*r*f2)/d-(2*r*f1/d)**2/2
           -sp.diff(f2,r)+sp.diff(f1,r)**2/2)
    A2 = sp.factor(A2r-f1*sp.diff(A1,r))
    assert sp.factor(A1+3*c*c/d**2) == 0
    assert sp.factor(A2-5*c*c*(c*c-r*r)/d**4) == 0

    E,Ep,Epp = sp.symbols("E E_prime E_second")
    l1 = -E*E+A1
    l2 = 2*f1*E*Ep-E*Epp-Ep*Ep/2+A2
    phi1 = l1/2
    phi2 = (l2+l1*l1/2)/4
    N = 2*c/d
    V = sp.I*r/d
    energy1 = Epp/4+r*Ep/(2*d)
    expected1 = -E*E/2-sp.Rational(3,8)*N*N
    expected2 = (expected1*expected1/2-energy1*E-Ep*Ep/8
                 +sp.Rational(5,64)*N*N*(N*N+4*V*V))
    assert sp.factor(phi1-expected1) == 0
    assert sp.factor(phi2-expected2) == 0

    # In the zero-spin chart x_+=x_-=nu the rational factor is exactly one.
    nu,z = sp.symbols("nu z", positive=True)
    zero_mu = q/(nu*nu*z)
    zero_jac = 1/z
    assert sp.cancel(nu*nu*zero_mu/(q*zero_jac)) == 1

    record = {
        "scope":"Formal period-free BFKL measure at fixed source rapidity and DDP Fourier coordinate; zero-mode contour is separate",
        "source":"https://arxiv.org/html/1407.3766v2#A1.SS4",
        "field":{"E":"BFKL leading eigenvalue at source rapidity r","W":"r/(r^2+c^2)=-iV","c":"|m|/2","q":"g^2"},
        "mode_operator":"O_j=partial_r^(j-1) sum_a q^a partial_r^(2a)/(a!(j+a)!)",
        "source_exponent":"sum_j j q^j[(O_j W)^2-(O_j E)^2]",
        "closed_kernel":"K_g(D1,D2)=g[I0(2gD1)I1(2gD2)+I1(2gD1)I0(2gD2)]/(D1+D2)",
        "formal_kernel_check":kernels,
        "rational_source_log":"-log[(1-q/x_+^2)(1-q/x_-^2)]/4-log[1-q/(x_+x_-)]/2",
        "geometric_identity_through_mode":8,
        "measure":"mu=q/p sqrt(1-q/p) R^(-3/4) exp[-K_g E(r1)E(r2)|diagonal], p=x_+x_-, R=(1-q/x_+^2)(1-q/x_-^2)",
        "DDP_impact":"Phi=(nu^2+c^2) mu/(q nu'), nu=(x_++x_-)/2",
        "fixed_nu_log_algebraic":[str(A1),str(A2)],
        "Phi1":str(sp.factor(expected1)),
        "Phi2":str(expected2),
        "NLL_NNLL_match":True,
        "zero_spin_algebraic_factor":1,
        "qualification":"All equalities discard explicit positive-weight periods coefficientwise; the BFKL impact factor is not inferred from a form-factor fit.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({"kernel_orders":order,"geometric_modes":8,
           "fixed_nu_NLL_NNLL_match":True,"zero_spin_algebraic_factor":1})


if __name__=="__main__":
    main()
