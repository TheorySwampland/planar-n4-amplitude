# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""All-order boundary polynomial of the bilocal BFKL target."""

from collections import defaultdict
from fractions import Fraction
from math import comb,factorial
from pathlib import Path
import json

import sympy as sp


def add(*terms):
    result=defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items(): result[word]+=scale*value
    return {word:value for word,value in result.items() if value}


def multiply(first,second):
    result=defaultdict(Fraction)
    for a,c in first.items():
        for b,d in second.items(): result[a+b]+=c*d
    return {word:value for word,value in result.items() if value}


def main():
    degree=10
    s={(0,):Fraction(1),(1,):Fraction(1)}
    x={(0,):Fraction(-1),(1,):Fraction(1)}
    q=[s]
    for k in range(1,degree+1):
        result=add(*[(Fraction(comb(k-1,j),2),multiply(q[j],q[k-1-j])) for j in range(k)],
                   *(([(-Fraction(1,2),multiply(x,x))]) if k==1 else []))
        q.append(result)
    lam,ell=sp.symbols("lambda ell")
    records={}
    for k in range(1,degree+1):
        boundary=sp.Integer(0)
        for a in range(1,k+1):
            b=k+1-a
            coefficient=Fraction(comb(k-1,a-1),2**(k-1))
            assert q[k].get((0,)*a+(1,)*b,0)==coefficient
            boundary += sp.Rational(coefficient.numerator,coefficient.denominator)*(lam-ell)**a*(lam+ell)**b/(factorial(a)*factorial(b))
        boundary=sp.expand(boundary)
        jacobi=sp.cancel((lam*lam-ell*ell)*ell**(k-1)*sp.jacobi(k-1,1,1,lam/ell)/(k*factorial(k)))
        assert sp.cancel(boundary-jacobi)==0
        assert sp.expand((lam*lam-ell*ell)*sp.diff(boundary,lam,2)-k*(k+1)*boundary)==0
        assert sp.expand(boundary.subs(lam,ell))==0
        assert sp.expand(boundary.subs(lam,-ell))==0
        finite=sp.expand(boundary.subs(lam,0))
        if k%2==0:
            expected=0
        else:
            m=(k+1)//2
            expected=sp.Rational((-1)**m,2**(2*m-2)*factorial(m)*factorial(m-1)*(2*m-1))*ell**(2*m)
        assert sp.expand(finite-expected)==0
        records[k]={"full_boundary_polynomial":str(boundary),"finite_part":str(finite),"Jacobi_identity":True,"differential_equation":True}
    result={
        "scope":"Exact zeta-free common-x endpoint polynomial of the BFKL bilocal target; matching to a physical contour contact is separate",
        "normalization":"q_k=partial_t^k Q(t)|t=0, not coefficient[t^k]Q",
        "letter":["U=[u]","B=[1-u]"],
        "two_block_coefficient":"[U^a B^b]q_(a+b-1)=2^(2-a-b)*binomial(a+b-2,a-1), a,b>=1",
        "endpoint":"p=x/(A+x), q=1/(1+A*x); lambda=log(x), ell=log(A)",
        "Jacobi_boundary":"T_k=(lambda^2-ell^2)*ell^(k-1)*P_(k-1)^(1,1)(lambda/ell)/(k*k!)",
        "boundary_ODE":"(lambda^2-ell^2)*partial_lambda^2 T_k=k(k+1)*T_k",
        "finite_part_even":"T_(2m)(0,ell)=0",
        "finite_part_odd":"T_(2m-1)(0,ell)=(-1)^m*2^(2-2m)*ell^(2m)/(m!*(m-1)!*(2m-1))",
        "zeroth_boundary":"T_0=2lambda; finite part=0",
        "implementation_check_degree":degree,
        "coefficient":records,
        "all_order_proof":"Riccati two-block Pascal recurrence, followed by the binomial coefficient of (1-z)^2(1-z^2)^(k-1)",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({"checked_degree":degree,"finite_parts":{k:r["finite_part"] for k,r in records.items()}})


if __name__=="__main__":
    main()
