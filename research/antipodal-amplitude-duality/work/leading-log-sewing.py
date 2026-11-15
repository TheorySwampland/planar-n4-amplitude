# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact rational sewing kernel and universal top-length pinch normalization."""

from pathlib import Path
import json

import sympy as sp


def main():
    a,x,e,z,l = sp.symbols("A x epsilon z ell",positive=True)
    u,b = 1/(1+a),a/(1+a)
    p,q = x/(a+x),1/(1+a*x)
    log_derivative = lambda expression: sp.cancel(sp.diff(expression,x)/expression)
    assert sp.cancel(log_derivative((1-p)/p)+log_derivative((1-q)/q)) == 0
    d_z = sp.factor(log_derivative(p*q))
    canonical = 2*(1/x-1/(x+a)-1/(x+1/a))
    assert sp.cancel(2*d_z-canonical) == 0
    denominator = (a+x)*(1+a*x)
    scalar = -4*a*(x-x*x/2)/denominator
    fermion = 2*a*(x+1/x)/denominator
    gluon = -a*(x*x+1/x**2)/denominator
    total = sp.factor(scalar+fermion+gluon)
    remainder = sp.factor(2*u*b*total-canonical)
    assert sp.cancel(remainder-2*u*b*(1-1/x**2)) == 0

    # Universal density and energy principal parts at the three pinches.
    # The contour orientations and completeness are proved in the companion note.
    j,r = sp.symbols("j r")
    density = 8*sp.pi**2/(sp.cosh(2*sp.pi*r)+sp.cos(sp.pi*j))
    cases = []
    for spin,center,expected_density in ((1,0,4),(2,sp.I/2,-4),(2,-sp.I/2,-4)):
        location = center+e*z
        rho = sp.limit(e*e*density.subs({j:spin-2*e,r:location}),e,0)
        assert sp.simplify(rho-expected_density/(1+z*z)) == 0
        rapidities = (location+sp.I*(spin-2*e)/2,location-sp.I*(spin-2*e)/2)
        arguments = [sp.Rational(1,2)+sgn*sp.I*rapidity for rapidity in rapidities for sgn in (1,-1)]
        singular = 0
        for argument in arguments:
            pole = sp.simplify(argument.subs(e,0))
            if pole.is_integer and pole<=0:
                singular += -sp.Rational(1,2)/(argument-pole)
        energy = sp.cancel(e*singular)
        assert sp.cancel(energy+1/(1+z*z)) == 0
        cases.append({"spin":spin,"center":str(center),"epsilon2_density":str(rho),
                      "epsilon_energy":str(energy)})

    contacts = []
    for k in range(1,10):
        if k%2==0:
            contact = sp.Integer(0)
            boundary = sp.Integer(0)
        else:
            m = (k+1)//2
            # Rescale q=epsilon*z in the local Fourier integral. The finite
            # term uses the convergent beta moment z^(k+1)/(1+z²)^(k+1).
            beta_moment = sp.gamma(m+sp.Rational(1,2))*sp.gamma(m-sp.Rational(1,2))/sp.gamma(2*m)
            contact = sp.simplify((-1)**k*(2*sp.I*l)**(k+1)*beta_moment/(sp.pi*sp.factorial(k+1)))
            closed = (-1)**(m+1)*sp.Rational(2)**(2-2*m)*l**(2*m)/(sp.factorial(m)*sp.factorial(m-1)*(2*m-1))
            assert sp.simplify(contact-closed) == 0
            boundary = sum(sp.Rational(2)**(1-k)*sp.binomial(k-1,n-1)*(-l)**n*l**(k+1-n)
                           /(sp.factorial(n)*sp.factorial(k+1-n)) for n in range(1,k+1))
            boundary = sp.simplify(boundary)
            assert sp.simplify(boundary+contact) == 0
        contacts.append({"moment":k,"fermion_contact":str(contact),"boundary_finite_part":str(boundary)})
    assert sp.cancel(2*u*b*(1+(a+1/a)/2)-1) == 0
    record = {
        "scope":"Algebraic and local analytic certificates for the all-order highest-length Born/BFKL sewing; contour completeness is established separately",
        "coordinate":{"A":"exp(2sigma)=(1-u)/u","p":str(p),"q":str(q)},
        "constant_X_sum":True,
        "canonical_primitive_kernel":str(canonical),
        "scalar_kernel":str(sp.factor(scalar)),"fermion_kernel":str(sp.factor(fermion)),"gluon_kernel":str(sp.factor(gluon)),
        "full_kernel":str(total),"normalized_lower_length_remainder":str(remainder),
        "pinch_principal_part":cases,
        "fermion_contact_formula":"C_(2m-1)=(-1)^(m+1)2^(2-2m)ell^(2m)/[m!(m-1)!(2m-1)]; C_(2m)=0",
        "gluon_contact":"cosh(ell)*C_k",
        "normalization":"2u(1-u)*(1+cosh(ell))=1",
        "boundary_formula":"T_k=-C_k",
        "finite_normalization_check":contacts,
        "caution":"Finite tables check formulas and implementation; the general beta/binomial derivations and contour argument prove every fixed moment",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key not in ("finite_normalization_check","pinch_principal_part")})


if __name__ == "__main__":
    main()
