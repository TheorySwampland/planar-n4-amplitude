# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Normalize the Born gluon-small-pair channel without aggregate FF data."""

from pathlib import Path
import hashlib
import json

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
r, t, A = sp.symbols("r t A", real=True)
g, K = sp.symbols("g K", positive=True)
mixed = [-sp.sqrt(g)*(r-t+sp.I/2)/(t*K), K/sp.sqrt(g),
         K/sp.sqrt(g), -sp.sqrt(g)*(r-t-sp.I/2)/(t*K)]
mixed_product = sp.factor(sp.prod(mixed))
assert sp.simplify(mixed_product-((r-t)**2+sp.Rational(1,4))/t**2)==0
assert sp.simplify((-K**2/g)*(-g/K**2))==1
singlet_factor = 4 * sp.Rational(1,2) * (-1)
q = 1/mixed_product
residue = sp.simplify(sp.I*sp.residue(q,t,r-sp.I/2))
assert sp.simplify(residue+(r-sp.I/2)**2)==0
relative_density = sp.factor(singlet_factor*residue)

P = -2*A*sp.log(A)/(A**2-1)
D = lambda f: A*sp.diff(f,A)
DF = sp.factor(-(D(D(P))+2*D(P)+P)/2)
P2 = A**2*((A**2+1)*sp.log(A)-(A**2-1))/(A**2-1)**3
assert sp.simplify(DF-4*P2/A)==0
assert sp.limit(DF,A,1)==sp.Rational(1,3)

mp.mp.dps=45
rap = mp.mpf("0.37")
q_mp=lambda z:z*z/((rap-z)**2+mp.mpf("0.25"))
contour=[]
for radius in [mp.mpf("2"),mp.mpf("5"),mp.mpf("11")]:
    line=mp.quad(q_mp,[radius,0,-radius])
    arc=mp.quad(lambda theta:q_mp(radius*mp.exp(1j*theta))*1j*radius*mp.exp(1j*theta),
                [-mp.pi,-mp.pi/2,0])
    total=(line+arc)/(2*mp.pi)
    target=-(rap-0.5j)**2
    error=abs(total-target)
    assert error<mp.mpf("1e-35")
    contour.append({"radius":str(radius),"line":mp.nstr(line,30),
                    "arc":str(mp.nstr(arc,30)),"error":mp.nstr(error,5)})

fourier=[]
for point in [mp.mpf("1"),mp.mpf("2"),mp.mpf("3")]:
    spectral=lambda u:2*(u-0.5j)**2*(-mp.pi**2/mp.cosh(mp.pi*u)**2)*point**(2j*u)/(2*mp.pi)
    integrated=mp.quad(spectral,[-mp.inf,-3,-1,0,1,3,mp.inf])
    exact=mp.mpf(1)/3 if point==1 else 4*point*((point**2+1)*mp.log(point)-(point**2-1))/(point**2-1)**3
    error=abs(integrated-exact)
    assert error<mp.mpf("1e-35")
    fourier.append({"A":str(point),"value":mp.nstr(integrated,35),"error":mp.nstr(error,5)})

paths=["source/arxiv-1402.3307v1/2pt.tex",
       "source/arxiv-1508.02987v2/Second-paper-v4.tex",
       "source/arxiv-2112.10569v2/paperIII.tex",
       "source/arxiv-1410.2534v2/fermionicnmhv.tex"]
out={"scope":"Conditional factorized FFOPE; independently normalized gluon-small-pair Born channel",
     "mixed_product":str(mixed_product),"singlet_factor":str(singlet_factor),
     "relative_density":str(relative_density),"seed":str(DF),"seed_at_1":"1/3",
     "bound_seed_identity":"DF = 4 P2 / A", "contour":"Closed counterclockwise lower half-moon; retain line and arc",
     "closed_contour_checks":contour,"fourier_checks":fourier,
     "source_sha256":{p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths}}
(HERE/"next-twist-gluon-normalization.json").write_text(json.dumps(out,indent=2)+"\n")
source=HERE/"source/arxiv-1410.2534v2"
prov={"source":"https://arxiv.org/src/1410.2534v2","retrieved":"2026-11-15",
      "scope":"Original-convention gluon-fermion pentagons, creation inverse, and small-sheet contour",
      "sha256":hashlib.sha256((source/"source.tar").read_bytes()).hexdigest(),
      "extracted":{"fermionicnmhv.tex":hashlib.sha256((source/"fermionicnmhv.tex").read_bytes()).hexdigest()}}
(source/"provenance.json").write_text(json.dumps(prov,indent=2)+"\n")
print(json.dumps({"relative_density":str(relative_density),"seed":str(DF),
                  "contour_checks":contour,"fourier_checks":fourier},indent=2))
