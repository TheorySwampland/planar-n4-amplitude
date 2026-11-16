# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact rate-three homogeneous sewing normalization and top rational kernel."""

import json
from pathlib import Path
import sympy as sp


def main():
    A, x = sp.symbols("A x", nonzero=True)
    r = sp.symbols("r", real=True)
    I = sp.I
    D = lambda f: A*sp.diff(f, A)
    recurrence_sum = sum(1/(I*r+n)+1/(-I*r+n) for n in (-1, 0, 1))
    assert sp.cancel(recurrence_sum) == 0
    cosine_product = sp.expand_trig(sp.cosh(sp.pi*(r+3*I/2))*sp.cosh(sp.pi*(r-3*I/2)))
    assert sp.simplify(cosine_product-sp.sinh(sp.pi*r)**2) == 0
    R3 = 4*(x**3+x**-3)/((x+A)*(x+1/A))
    c0 = 4*(A**2+1+A**-2)
    c3 = 4*(A**6+1)/(A**2*(A**2-1))
    for pole, residue in ((0,c0),(-A,c3),(-1/A,-c3)):
        assert sp.cancel(sp.residue(R3,x,pole)-residue) == 0
    K = sp.factor(-D(D(R3))/32)
    k0 = -(A**4+1)/(2*A**2)
    kp = -(A**2+1)*(A**8-4*A**6+8*A**4-4*A**2+1)/(2*A**2*(A**2-1)**3)
    for pole, residue in ((0,k0),(-A,kp),(-1/A,-kp)):
        assert sp.cancel(sp.residue(K,x,pole)-residue) == 0
    assert sp.cancel(kp+D(D(c3))/32) == 0
    remainder = sp.cancel(K-k0/x-kp/(x+A)+kp/(x+1/A))
    for pole in (0,-A,-1/A):
        assert sp.cancel(sp.residue(remainder,x,pole)) == 0
    out={"scope":"Coordinate homogeneous representative only; j=3 continuation contacts are not evaluated",
         "spectral_multiplier":"rho_2=(r^2/8) mu_3",
         "coordinate_operator":"-D_A^2/32",
         "raw_rate_three_kernel":str(R3),
         "rate_three_simple_residue":{"0":str(c0),"-A":str(c3),"-1/A":str(-c3)},
         "bound_pair_simple_residue":{"0":str(k0),"-A":str(kp),"-1/A":str(-kp)},
         "assertion_count":12}
    target=Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({"certificate":str(target),"checks":"passed"}))


if __name__=="__main__":
    main()
