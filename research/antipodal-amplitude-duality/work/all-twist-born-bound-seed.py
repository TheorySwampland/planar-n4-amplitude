# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Certify the exact infinite Born bound-pair seed sum."""

from pathlib import Path
import hashlib
import json

import mpmath as mp
import sympy as sp

HERE=Path(__file__).resolve().parent
A,q,y,B=sp.symbols("A q y B",positive=True)
Delta=(A*A+q*A+1)**2-4*A*A
assert sp.expand(Delta-((A-1)**2+q*A)*((A+1)**2+q*A))==0
q_in_AB=B+1/B-A-1/A
assert sp.simplify((y+A)*(y+1/A)+q_in_AB*y-(y+B)*(y+1/B))==0
z,w,xlift,ylift=sp.symbols("z w xlift ylift")
X=-(1-z)*(1-w)
Y=X/(z*w)
assert sp.simplify(X-(A*q_in_AB).subs({B:z/A}).subs(A**2,z*w))==0
assert sp.simplify((X+Y+X*Y)**2-4*X*Y-Y**2*(z-w)**2)==0
assert sp.simplify(Y.subs(w,(z-1)/((1+ylift)*z-1))-ylift)==0
assert sp.simplify(X.subs(w,1+xlift/(1-z))-xlift)==0

P1=-2*A*sp.log(A)/(A*A-1)
P2=A*A*((A*A+1)*sp.log(A)-(A*A-1))/(A*A-1)**3
assert sp.simplify(A*A/(2*(A*A-1))*sp.diff(P1,A)-P2)==0

coefficients=[]
for a in range(1,9):
    exact=(-1)**a*sp.factorial(a-1)**2/(a*sp.factorial(2*a-1))
    # The integrated sinh seed uses q=T^2; avoid a square-root expansion.
    T=sp.symbols("T")
    derived=sp.series(-4*sp.asinh(T/2)**2,T,0,2*a+2).removeO().coeff(T,2*a)
    assert sp.simplify(exact-derived)==0
    coefficients.append({"a":a,"P_a_at_A_1":str(exact)})

mp.mp.dps=45
samples=[]
for av,qv in [(mp.mpf("1"),mp.mpf("0.7")),(mp.mpf("2"),mp.mpf("0.3")),
              (mp.mpf("0.4"),mp.mpf("1.2")),(mp.mpf("3"),mp.mpf("8"))]:
    C=(av+1/av)/2
    closed=mp.log(av)**2-mp.acosh(C+qv/2)**2
    integral=-mp.quad(lambda yy:mp.log1p(qv*yy/((yy+av)*(yy+1/av)))/yy,
                     [0,1,mp.inf])
    error=abs(closed-integral)
    assert error<mp.mpf("1e-35")
    samples.append({"A":str(av),"q":str(qv),"value":mp.nstr(closed,35),
                    "integral_error":mp.nstr(error,5)})

# A direct Fourier normalization check independent of the charge-summed formula.
fourier=[]
for a in [1,2,3]:
    av=mp.mpf("1.7")
    density=lambda rr:(-1)**a*(mp.gamma(mp.mpf(a)/2+1j*rr)*
                             mp.gamma(mp.mpf(a)/2-1j*rr))**2/(mp.gamma(a)*mp.gamma(a+1))
    direct=mp.quad(lambda rr:density(rr)*mp.cos(2*rr*mp.log(av))/mp.pi,
                   [0,1,3,8,mp.inf]).real
    C=(av+1/av)/2
    convolution=(-1)**a/mp.mpf(a)*2*mp.quad(lambda zz:(2*(mp.cosh(zz)+C))**(-a),
                                          [0,1,3,8,mp.inf])
    error=abs(direct-convolution)
    assert error<mp.mpf("1e-35")
    fourier.append({"a":a,"A":str(av),"value":mp.nstr(direct,35),"error":mp.nstr(error,5)})

sources=["source/arxiv-1407.1736v1/GluonPaper.tex",
         "source/arxiv-2105.13367v2/paperII.tex",
         "source/arxiv-2112.10569v2/paperIII.tex"]
out={"scope":"Exact Born seed sum, conditional on localized bound-pair FF terminal; no energy insertion",
     "formula":"S0(q,A) = log(A)^2 - acosh((A + 1/A + q)/2)^2",
     "rational_Euler_kernel":"- integral_0^infinity dy/y log(1 + q*y/((y+A)*(y+1/A)))",
     "discriminant":str(sp.factor(Delta)),"rationalizing_map":"q = B + 1/B - A - 1/A",
     "uniform_lift":{"x":"-(1-z)(1-w)","y":"-(1-z)(1-w)/(z*w)",
                     "seed":"log(z)*log(w)","fixed_y":"w=(z-1)/((1+y)*z-1)",
                     "fixed_x":"w=1+x/(1-z)"},
     "physical_positive_q_continuation":True,
     "seed_series_radius":"A + 1/A + 2",
     "Fourier_charge_exchange_domain":"|q| < 4",
     "L1_spectral_norm":"Gamma(a)^2 / (a*Gamma(2*a))",
     "seed_recurrence":"P_(a+1)=A^2/((a+1)*(A^2-1))*d_A P_a",
     "A_1_coefficients":coefficients,"Euler_integral_samples":samples,"Fourier_samples":fourier,
     "source_sha256":{p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in sources}}
(HERE/"all-twist-born-bound-seed.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"factorization":True,"seed_recurrence":True,
                  "Euler_samples":samples,"Fourier_samples":fourier},indent=2))
