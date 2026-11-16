# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Symbolic, unrestricted-charge certificate for uniform bound-pair evolution."""

from pathlib import Path
import json
import sympy as sp

HERE=Path(__file__).resolve().parent
a,m,r=sp.symbols("a m r", real=True)
q,A,z,v=sp.symbols("q A z v", positive=True)
x,y=sp.symbols("x y", positive=True)

# Gamma recurrence at general charge: no finite-charge fit.
ratio=((a/2)**2+r*r)**2/(a*(a+1)**2*(a+2))
odd_hyper=((m+sp.Rational(1,2)+sp.I*r)*(m+sp.Rational(1,2)-sp.I*r))**2 / (
    16*(m+sp.Rational(1,2))*(m+1)**2*(m+sp.Rational(3,2)))
even_hyper=((m+1+sp.I*r)*(m+1-sp.I*r))**2 / (
    16*(m+1)*(m+sp.Rational(3,2))**2*(m+2))
assert sp.simplify(ratio.subs(a,2*m+1)-odd_hyper)==0
assert sp.simplify(ratio.subs(a,2*m+2)-even_hyper)==0

# Exact scaling maps after x=q A, y=q/A.
plus_x=(q*z)*(A*z)
plus_y=(q*z)/(A*z)
minus_x=(q*z)*(A/z)
minus_y=(q*z)/(A/z)
assert sp.simplify(plus_x-q*A*z*z)==0
assert sp.simplify(plus_y-q/A)==0
assert sp.simplify(minus_x-q*A)==0
assert sp.simplify(minus_y-q*z*z/A)==0
jacobian=sp.simplify((4*z/(1-z*z)).subs(z,sp.sqrt(v))*sp.diff(sp.sqrt(v),v))
assert sp.simplify(jacobian-2/(1-v))==0

# The two Euler directions retain charge and rapidity independently.
monomial=q**a*A**(2*sp.I*r)
left=(q*sp.diff(monomial,q)+A*sp.diff(monomial,A))/2
right=(q*sp.diff(monomial,q)-A*sp.diff(monomial,A))/2
assert sp.simplify(left/monomial-(a/2+sp.I*r))==0
assert sp.simplify(right/monomial-(a/2-sp.I*r))==0
energy=(sp.polygamma(0,1+a/2+sp.I*r)+sp.polygamma(0,1+a/2-sp.I*r)
        -2*sp.polygamma(0,1))

out={
    "scope":"All positive charges, conditional localized Born bound-pair terminal; no descendants",
    "general_two_charge_ratio":str(ratio),
    "odd_hypergeometric_ratio_identity":True,
    "even_hypergeometric_ratio_identity":True,
    "hypergeometric_argument":"q^2 / 16",
    "safe_charge_fourier_disk":"abs(q) < 4",
    "seed":"log(A)^2 - acosh((A + A^-1 + q)/2)^2",
    "uniform_operator":"4 integral_0^1 z/(1-z^2) [F(q,A) - (F(qz,Az)+F(qz,A/z))/2] dz",
    "lift":{"x":"q A","y":"q/A"},
    "scaling_plus":[str(plus_x),str(plus_y)],
    "scaling_minus":[str(minus_x),str(minus_y)],
    "jacobian_under_v_z_squared":str(jacobian),
    "commuting_operator":"H_x F = integral_0^x [F(x,y)-F(s,y)]/(x-s) ds; H=H_x+H_y",
    "spectral_euler_exponents":[str(a/2+sp.I*r),str(a/2-sp.I*r)],
    "exact_total_energy":str(energy),
    "additional_physical_lift":"Keep charge c and attachment number h separate; physical diagonal c=h=q after evolution",
    "not_proved":"All-iterate finite hyperlogarithmic divisor closure or descendant resummation"
}
(HERE/"all-twist-born-bound.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"unrestricted_charge_ratios":True,"coordinate_scaling":True,
                  "jacobian":str(jacobian),"retained_euler_exponents":out["spectral_euler_exponents"]},indent=2))
