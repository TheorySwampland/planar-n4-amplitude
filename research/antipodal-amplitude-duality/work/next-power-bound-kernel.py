# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Certify the j=3 homogeneous kernel and bound-pair pinch normalization."""

from pathlib import Path
import json
import sympy as sp

HERE=Path(__file__).resolve().parent
A,x,z,eps,ell,r=sp.symbols("A x z eps ell r", real=True)
D=lambda f:sp.factor(A*sp.diff(f,A))

mu3=4*sp.pi**2/sp.sinh(sp.pi*r)**2
rho2=sp.pi**2*r**2/(2*sp.sinh(sp.pi*r)**2)
assert sp.simplify(rho2-r*r*mu3/8)==0

K3=4*A*(x**3+x**-3)/((A+x)*(1+A*x))
R2=-D(D(K3))/32
H=(A*A+1)*(A**8-4*A**6+8*A**4-4*A*A+1)/(2*A*A*(A*A-1)**3)
simple=-(A*A+A**-2)/(2*x)-H*(1/(x+A)-1/(x+1/A))
residual=sp.cancel(R2-simple)
residues={}
for pole in [0,-A,-1/A]:
    got=sp.factor(sp.residue(R2,x,pole))
    expected=sp.factor(sp.residue(simple,x,pole))
    assert sp.simplify(got-expected)==0
    assert sp.simplify(sp.residue(residual,x,pole))==0
    residues[str(pole)]=str(got)

a=eps+sp.I*z
b=eps-sp.I*z
f=lambda N,w:-1/(2*w)+sum(1/(n-w) for n in range(1,N+1))
principal=-eps/(z*z+eps*eps)
Rcentral=1/(1-a)+1/(1-b)
Rminus=1/(1-b)+1/(2-b)
Rplus=1/(1-a)+1/(2-a)
assert sp.simplify(f(1,a)+f(1,b)-principal-Rcentral)==0
assert sp.simplify(f(0,a)+f(2,b)-principal-Rminus)==0
assert sp.simplify(f(2,a)+f(0,b)-principal-Rplus)==0

def universal(k):
    return sp.simplify((-2*ell)**(k+1)*sp.prod(k-2*n for n in range(k)) /
                       (2**k*sp.factorial(k)*sp.factorial(k+1)))

def upper_finite_part(k):
    # Exact Leibniz derivative at z=i eps; extract the finite eps term of exp(-2 eps ell).
    out=0
    for m in range(k+1):
        n=k+1-m
        out += (sp.I*(-1)**k/sp.factorial(k)*sp.binomial(k,m)*(2*sp.I*ell)**m*
                (-1)**(k-m)*sp.rf(k+1,k-m)*(2*sp.I)**(-2*k-1+m)*
                (-2*ell)**n/sp.factorial(n))
    return sp.simplify(out)

table=[]
for k in range(1,11):
    C=universal(k)
    assert sp.simplify(upper_finite_part(k)-C/2)==0
    assert sp.simplify(C.subs(ell,-ell)-C)==0
    central=sp.simplify(-sp.diff(C,ell,2)/4)
    if central:
        assert sp.degree(central,ell)<=k-1
    bound_coord_minus_physical=-(A*A+A**-2)*C/4
    # At highest length only D differentiations of the rational prefactor survive.
    from_auxiliary=sp.simplify(-D(D(2*(A*A+1+A**-2)))*C/32)
    assert sp.simplify(bound_coord_minus_physical-from_auxiliary)==0
    table.append({"k":k,"C_k":str(C),"central_polynomial_bound":str(central),
                  "bound_coordinate_minus_physical":str(sp.factor(bound_coord_minus_physical))})

out={"scope":"Highest iterated length k+1 at positive moments k; localized bound-pair physical input",
     "spectral_identity":"rho_2(r) = r^2 mu_3(r) / 8",
     "coordinate_identity":"B_2,coord = -(A d/dA)^2 I_3,coord / 32",
     "homogeneous_kernel":str(K3),"differentiated_kernel":str(sp.factor(R2)),
     "simple_pole_kernel":str(simple),"simple_pole_residues":residues,
     "remainder_has_rational_primitive":True,
     "contour_difference":"+gamma_[i(1-j)/2] - gamma_[-i(1-j)/2], 1<j<3",
     "pinch_centers":["-i","0","+i"],
     "physical_minus_coordinate":"(A^2 + A^-2) C_k(log A) / 4",
     "local_regular_energy_at_center":{"0":"2","-i":"3/2","+i":"3/2"},
     "moment_certificate":table}
(HERE/"next-power-bound-kernel.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"spectral_coefficient":True,"kernel_residues":residues,
                  "checked_positive_moments":len(table),"first_contacts":table[:3]},indent=2))
