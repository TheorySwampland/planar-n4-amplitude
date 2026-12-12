"""Scalar zeta enclosures shared by the boundary tests."""
from fractions import Fraction
import sympy as sp

Z = tuple(sp.Symbol('z'+str(s)) for s in [2,3,5,7])


def zeta_bounds(s,N=10000,digits=30):
    scale=10**digits
    lo_sum=sum(scale//n**s for n in range(1,N+1))
    lo=Fraction(lo_sum,scale)+Fraction(1,(s-1)*(N+1)**(s-1))
    hi=Fraction(lo_sum+N,scale)+Fraction(1,(s-1)*N**(s-1))
    return lo,hi


ZBOUNDS={z:zeta_bounds(int(str(z)[1:])) for z in Z}


def interval(expr):
    expr=sp.expand(expr)
    if expr==0:
        return Fraction(0),Fraction(0)
    lo=hi=Fraction(0)
    for powers,c in sp.Poly(expr,*Z).terms():
        l=h=Fraction(c)
        for z,k in zip(Z,powers):
            zl,zh=ZBOUNDS[z]
            if l>=0:
                l,h=l*zl**k,h*zh**k
            elif h<=0:
                l,h=l*zh**k,h*zl**k
            else:
                raise AssertionError('monomial sign')
        lo+=l;hi+=h
    return lo,hi
