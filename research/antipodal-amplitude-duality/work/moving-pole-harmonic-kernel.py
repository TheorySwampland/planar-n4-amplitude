# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Harmonic local generators and exceptional-band residue chambers.

This certifies new local contour algebra, not the global Born/BFKL intertwiner.
"""

from pathlib import Path
import json

import sympy as sp


def main():
    a,c,x,t,s,X = sp.symbols("a c x t s X")
    order = 4
    harmonic = sp.symbols("H1:6")
    z2,z3,z4,z5 = sp.symbols("zeta2 zeta3 zeta4 zeta5")
    rational_energy = -1/(2*a)+sum(harmonic[j]*a**j for j in range(order+1))
    exact_energy = rational_energy-z3*a*a-z5*a**4
    thermal = 1+z2*a*a+sp.Rational(7,4)*z4*a**4

    def generator(energy,density):
        result = 0
        for k in range(order+1):
            polynomial = sp.expand(density*energy**k)
            residue = sum(polynomial.coeff(a,-j)*s**j/sp.factorial(j) for j in range(k+1))
            result += t**k*residue/sp.factorial(k)
        return sp.expand(result)

    rational = generator(rational_energy,1)
    full = generator(exact_energy,thermal)
    analytic_exponent = s*a+t*sum(harmonic[j]*a**j for j in range(1,order+1))
    analytic_exp = sp.expand(sum(analytic_exponent**j/sp.factorial(j) for j in range(order+1)))
    bell_form = sum((-t/2)**j*analytic_exp.coeff(a,j)/sp.factorial(j) for j in range(order+1))
    bell_form *= sum((t*harmonic[0])**j/sp.factorial(j) for j in range(order+1))
    bell_form = sp.series(bell_form,t,0,order+1).removeO().expand()
    assert sp.expand(rational-bell_form) == 0

    derivative = sp.symbols("D")
    dressing_exponent = -t*(z3*derivative**2+z5*derivative**4)
    dressing = (1+z2*derivative**2+sp.Rational(7,4)*z4*derivative**4)
    dressing *= sum(dressing_exponent**j/sp.factorial(j) for j in range(order+1))
    dressing = sp.expand(dressing)
    dressed = sum(dressing.coeff(derivative,j)*sp.diff(rational,s,j) for j in range(order+1))
    dressed = sp.series(dressed,t,0,order+1).removeO().expand()
    assert sp.expand(full-dressed) == 0
    bessel = sum((-t*s/2)**j/sp.factorial(j)**2 for j in range(order+1))
    assert sp.expand(rational.subs({h:0 for h in harmonic})-bessel) == 0

    # The exact local digamma expansion contains only odd zetas beyond the
    # finite harmonic resolvent. These checks exercise the derived formula.
    for n in range(4):
        literal = sp.digamma(n+1-a)-sp.digamma(1)-sp.pi*sp.cot(sp.pi*a)/2
        expected = -1/(2*a)+sum(1/(j-a) for j in range(1,n+1))-sp.zeta(3)*a*a-sp.zeta(5)*a**4
        residual = sp.series(literal-expected,a,0,5).removeO().expand()
        assert sp.simplify(residual) == 0

    # The polynomial beta weight realizes all rational-density derivatives.
    beta_polynomial = sp.Poly((1-x)**3*(1+x),x)
    beta_value = sum(value/(X-2+power[0]) for power,value in beta_polynomial.terms())/12
    assert sp.cancel(beta_value-1/((X*X-1)*(X*X-4))) == 0

    # General chamber commutator is coefficientwise in a Laurent series.
    # The monomial conditions below prove it for every integer pair, and the
    # finite grid is an implementation check of those conditions.
    for r in range(-4,5):
        for q in range(-4,5):
            first = int(r<=-1 and q==-r-1)
            second = -int(q<=-1 and r==-q-1)
            assert first-second == int(r+q==-1)
    bands = {}
    for j in (1,2):
        residue = sp.Rational(1,2*j*(2*j*j-5))
        physical = -12*(-1)**j*residue
        assert physical == (-2 if j==1 else -1)
        bands[str(j)] = {"kernel_residue":str(residue),
                         "density_over_pi2_csc2":str(physical),
                         "localized_spin":str(sp.Rational(j+1,2)),
                         "localized_q":"i*(h+(j+1)/2)-i*a"}

    q = sp.symbols("q")
    gluon_energy = sp.digamma(sp.Rational(3,2)+sp.I*q)+sp.digamma(sp.Rational(3,2)-sp.I*q)-2*sp.digamma(1)
    assert sp.simplify(gluon_energy.subs(q,sp.I/2)-1) == 0
    assert sp.simplify(sp.diff(gluon_energy,q).subs(q,sp.I/2)-sp.I) == 0
    delta = sp.symbols("delta")
    gluon_density = -sp.pi**2/sp.cosh(sp.pi*delta+sp.I*sp.pi/2)**2
    assert sp.limit(delta**2*gluon_density,delta,0) == 1
    assert sp.limit(sp.diff(delta**2*gluon_density,delta),delta,0) == 0

    record = {
        "scope":"Local all-moment harmonic generators and exceptional residue chambers; global contour equality is separate",
        "local_energy":"f_N(a)=-1/(2a)+sum_{j=1}^N 1/(j-a)-sum_{r>=1} zeta(2r+1)*a^(2r)",
        "exact_generator":"F_N(t,s)=Res_a [pi/sin(pi*a)] exp(s*a+t*f_N(a))",
        "rational_generator":"F_N^0(t,s)=Res_a exp(s*a+t*(-1/(2a)+sum_{j=1}^N1/(j-a)))/a",
        "universal_dressing":"[pi*partial_s/sin(pi*partial_s)] exp[-t sum_{r>=1}zeta(2r+1)*partial_s^(2r)] F_N^0",
        "rational_coefficients":{str(k):str(rational.coeff(t,k)) for k in range(order+1)},
        "full_coefficients":{str(k):str(full.coeff(t,k)) for k in range(order+1)},
        "zero_index_generator":"J0(sqrt(2*t*s)) as a formal power series",
        "beta_kernel":"1/P(i*(M-a-b))=(1/12) integral_0^1 x^(M-3-a-b)*(1-x)^3*(1+x) dx; M>2 near a=b=0",
        "chamber_commutator":"Res_c Res_a F(a,c)/(c-a)-Res_a Res_c F(a,c)/(c-a)=Res_z F(z,z)",
        "exceptional_band":bands,
        "missing_lowest_gluon_pole":"-A^(-1)*(2*log(A)+k), iterated length at most one for all k",
        "checks":{"bell_generator":True,"universal_zeta_dressing":True,"digamma_local_series":True,
                  "beta_kernel":True,"chamber_monomials":True,"species_density":True,"lowest_gluon":True},
        "caution":"Formal removal of positive zetas locally does not alone prove that projection commutes with infinite sums or the physical contour prescription",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key not in ("rational_coefficients","full_coefficients")})


if __name__ == "__main__":
    main()
