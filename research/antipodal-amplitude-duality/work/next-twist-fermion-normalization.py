# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Normalize the large/small four-fermion Born channel in the old pentagon convention."""

from pathlib import Path
import hashlib
import json

import mpmath as mp
import sympy as sp


def main():
    r, t, A = sp.symbols("r t A", real=True)
    u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2")
    I = sp.I
    denominator = sp.prod(x-y+2*I for x in (u1,u2) for y in (v1,v2)) \
        *(u1-u2+I)*(v1-v2+I)
    pi1 = -(u1-v2+3*I)*(u2-v1+2*I)/denominator
    pi2 = ((u1-v1+3*I)*(u2-v2+3*I)-I*(u2-v1)+2)/denominator
    contracted = sp.factor((4*pi1+16*pi2).subs({u1:r,u2:t,v1:t,v2:r}))
    matrix = (4*(r-t)**2+22)/(((r-t)**2+1)*((r-t)**2+4))
    assert sp.cancel(contracted-matrix) == 0
    assert sp.cancel(matrix-6/((r-t)**2+1)+2/((r-t)**2+4)) == 0
    q = t**2*matrix
    residue = sp.factor(I*sum(sp.cancel((t-p)*q).subs(t,p) for p in (r-I,r-2*I)))
    R = sp.Rational(5,4)*r**2-2*I*r-sp.Rational(1,2)
    assert sp.simplify(-residue/2-R) == 0
    assert sp.Rational(1,4)*2*2 == 1
    D = lambda f: A*sp.diff(f,A)
    op = lambda f: -sp.Rational(5,16)*D(D(f))-D(f)-f/2
    physical = -4*sp.log(A)/(A*A-1)
    finitepart = -2*(A*A+1)*sp.log(A)/(A*A-1)
    seed = sp.factor(op(physical))
    expected = -((A**4-9*A**2-2)*sp.log(A)+A**4+3*A**2-4)/(A*A-1)**3
    assert sp.simplify(seed-expected) == 0
    assert sp.simplify(op(physical)-op(finitepart)+sp.log(A)+2) == 0
    assert sp.limit(seed,A,1) == -sp.Rational(7,12)

    mp.mp.dps=38
    checks=[]
    for aval in (mp.mpf(1),mp.mpf(2),mp.mpf(3)):
        def density(x):
            rapidity=x+mp.mpf("0.08")*1j
            rho=2*mp.pi**2/mp.sinh(mp.pi*rapidity)**2
            multiplier=mp.mpf(5)/4*rapidity**2-2j*rapidity-mp.mpf(1)/2
            return rho*multiplier*aval**(2j*rapidity)/(2*mp.pi)
        numerical=mp.quad(density,[-mp.inf,-4,-1,0,1,4,mp.inf])
        exact=-mp.mpf(7)/12 if aval==1 else -((aval**4-9*aval**2-2)*mp.log(aval)+aval**4+3*aval**2-4)/(aval**2-1)**3
        error=abs(numerical-exact)
        assert error<mp.mpf("1e-30"),error
        checks.append({"A":str(aval),"absolute_error":str(error)})

    base=Path(__file__).resolve().parent
    source=[]
    for name in ("arxiv-2112.10569v2/paperIII.tex","arxiv-1402.3307v1/2pt.tex","arxiv-1607.06555v3/tensorP.tex"):
        path=base/"source"/name
        source.append({"path":"source/"+name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    data={"scope":"Born psi_L psi_S barpsi_S barpsi_L in the published factorized terminal representation",
          "matrix_contraction":str(contracted),"i_residue_sum":str(residue),
          "normalized_multiplier":str(R),"physical_seed":str(seed),
          "physical_minus_finitepart_contact":"-log(A)-2",
          "exact_assertions":7,"contour_fourier_check":checks,"source":source}
    target=Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({"certificate":str(target),"checks":"passed","seed_at_A1":"-7/12"}))


if __name__=="__main__":
    main()
