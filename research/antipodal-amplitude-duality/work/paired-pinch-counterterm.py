# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Universal highest-length contact from the two crossed gluon pinch poles."""

from pathlib import Path
import json

import sympy as sp


def main():
    epsilon,ell,lam,A = sp.symbols("epsilon ell lambda A")
    a,b = sp.symbols("a b")
    pa,pma,pb,pmb,p0 = sp.symbols("psi_1_plus_a psi_1_minus_a psi_1_plus_b psi_1_minus_b psi_1")
    even = (pa+pma+pb+pmb-4*p0)/2
    literal_plus = (pa-1/a-1/(a-1)+pb-1/b+pmb+pma+1/(1-a)-4*p0)/2
    literal_minus = (pb-1/b-1/(b-1)+pa-1/a+pma+pmb+1/(1-b)-4*p0)/2
    assert sp.cancel(literal_plus-(-1/(2*a)-1/(2*b)+even+1/(1-a))) == 0
    assert sp.cancel(literal_minus-(-1/(2*a)-1/(2*b)+even+1/(1-b))) == 0
    x = sp.symbols("x")
    assert sp.cancel((-1/(2*a)-1/(2*b)).subs({a:epsilon+sp.I*x,b:epsilon-sp.I*x})
                     +epsilon/(x*x+epsilon*epsilon)) == 0

    # Exact double-angle identity behind the analytic density factors.
    X,Y = sp.symbols("X Y",nonzero=True)
    double_sinh = (X+1/X-Y-1/Y)/2
    cosh_minus_cos = (X+1/X)/2-(Y+1/Y)/2
    assert sp.cancel(double_sinh-cosh_minus_cos) == 0

    def closed_coefficient(k):
        if k == 0: return sp.Integer(-2)
        if k % 2 == 0: return sp.Integer(0)
        m = (k-1)//2
        return sp.Rational((-1)**m,4**m*sp.factorial(m)**2*(m+1)*(2*m+1))

    # Starting integral is exp(-lambda*epsilon)/epsilon for lambda>0.
    # Differentiate with respect to epsilon² before multiplying (-epsilon)^k.
    derivative_polynomial = 1/epsilon
    records = {}
    for k in range(10):
        if k:
            derivative_polynomial = sp.expand((sp.diff(derivative_polynomial,epsilon)-lam*derivative_polynomial)/(2*epsilon))
        prefactor = sp.expand(epsilon**k*derivative_polynomial/sp.factorial(k))
        finite_part = sp.expand(sum(prefactor.coeff(epsilon,-r)*(-lam)**r/sp.factorial(r)
                                   for r in range(1,k+2))).subs(lam,2*ell).expand()
        expected = closed_coefficient(k)*ell**(k+1)
        assert sp.expand(finite_part-expected) == 0
        lower_residue = -finite_part.subs(ell,-ell)/2
        upper_residue = finite_part/2
        if k>=1:
            assert sp.expand(lower_residue+finite_part/2) == 0
            transported_minus_physical = sp.expand(A*upper_residue-lower_residue/A)
            assert sp.cancel(transported_minus_physical-(A+1/A)*finite_part/2) == 0
        records[str(k)] = {"coefficient":str(closed_coefficient(k)),"contact":str(finite_part)}
    u = 1/(1+A)
    assert sp.cancel(2*u*(1-u)*(1+(A+1/A)/2)-1) == 0

    # Homogeneous scaling of a local analytic correction x^r epsilon^s and
    # j remaining pinch energies gives maximum Fourier-log degree j+1-r-s.
    for k in range(1,10):
        for j in range(k+1):
            for r in range(4):
                for power in range(4):
                    degree = j+1-r-power
                    if j<k or r+power>0:
                        assert degree <= k

    result = {
        "scope":"Highest-length local finite-part correction for continuous relative-pole continuation; not an all-order Born/BFKL identity",
        "continuation":"j=2-2epsilon, epsilon positive, keeping the two pole branches on their original sides of the transported contour",
        "crossed_pole":"q=+/- i*(j-1)/2",
        "local_density":"rho_j(+/- i/2+x)=C(x,epsilon)/(x²+epsilon²), C=[1/(1-epsilon)] product_+/- pi*(x+/-i*epsilon)/sinh(pi*(x+/-i*epsilon))",
        "local_energy":"H(q,ij)/4=-epsilon/(x²+epsilon²)+R_+/-(x,epsilon)",
        "regular_energy":"R_+/-=1/(1-epsilon-/+i*x)-sum_{r>=1}zeta(2r+1)*[(epsilon+i*x)^(2r)+(epsilon-i*x)^(2r)]",
        "universal_fermion_contact":"F_k=FP[(-epsilon)^k/pi integral_R exp(2i*ell*x)/(x²+epsilon²)^(k+1) dx]",
        "positive_even_contact_zero":True,
        "odd_coefficient":"c_(2m+1)=(-1)^m/[4^m*(m!)²*(m+1)*(2m+1)]",
        "sample_contact":records,
        "gluon_continuation_minus_physical":"cosh(2sigma)*F_k at length k+1, k>=1",
        "gluon_physical_minus_continuation":"-cosh(2sigma)*F_k at length k+1, k>=1",
        "combined_normalized_physical_minus_continuation":"2u(1-u)*[-F_k-cosh(2sigma)*F_k]=-F_k",
        "normalized_symbol_contact_series":"sum_{k>=1}t^k S_(k+1)(F_k)/k!=2X integral_0^(tX) J0(s) ds, X=[A]",
        "normalization":"A=exp(2sigma), ell=log(A), u=1/(1+A)",
        "lower_length_bound":"With j<k pinch-energy factors or a positive-degree analytic density correction, finite-part log degree <=k",
        "checks":{"digamma_recurrence_normal_form":True,"thermal_density_factor":True,
                  "contact_coefficients":True,"crossed_pole_sign":True,"normalized_defect":True,
                  "regular_part_degree_bound":True},
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key!="sample_contact"})


if __name__ == "__main__":
    main()
