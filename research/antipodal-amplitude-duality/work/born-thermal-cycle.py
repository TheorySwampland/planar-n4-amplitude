# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Ordered thermal double-residue implementation of complete Born moments."""

from functools import cache
from math import comb, factorial
from pathlib import Path
import json

import sympy as sp


def main():
    a,c,x,ell,zeta2 = sp.symbols("a c x ell zeta2")
    maximum_power = 6
    @cache
    def harmonic(n,p):
        return sum(sp.Rational(1,j**p) for j in range(1,n+1))
    @cache
    def body(n,k,cap):
        energy = -sp.Rational(1,2)/a+sum(harmonic(n,p+1)*a**p for p in range(cap+2))
        # The k=0,1 benchmark can involve the density zeta2 on resonant bands.
        thermal = 1/a+zeta2*a
        exponential = sum(ell**p*a**p/factorial(p) for p in range(2*cap+5))
        expression = sp.expand(thermal*exponential*energy**k)
        return {p:expression.coeff(a,p) for p in range(-k-1,cap+2)}
    @cache
    def kernel(delta,order,cap):
        v = sp.symbols("v")
        rational = 1/((1-v*v)*(4-v*v))
        derivative = (-1)**order*sp.diff(rational,v,order).subs(v,delta+c)/factorial(order)
        series = sp.series(derivative,c,0,cap+2).removeO().expand()
        return {p:series.coeff(c,p) for p in range(-order-1,cap+2)}
    def mode(m,n,k):
        total = 0
        for j in range(k+1):
            left,right = body(m,j,k),body(n,k-j,k)
            for order in range(j+1):
                first = left[-order-1]
                if first == 0: continue
                second = sum(value*right.get(-power-1,0) for power,value in kernel(m-n,order,k).items())
                total += comb(k,j)*first*second
        return sp.expand(-12*(-1)**(m+n)*total)
    records = {}
    logarithm = sp.series(sp.log(1+x),x,0,maximum_power+3).removeO()
    physical0 = 2-2*x*ell-2*(1+x)**2*logarithm/x
    u,b = x/(1+x),1/(1+x)
    physical1 = 2*(-logarithm+u)*(-ell-logarithm+b)/(u*b)
    for k,physical in ((0,physical0),(1,physical1)):
        expected = sp.series(physical,x,0,maximum_power+1).removeO().expand()
        coefficient = {}
        for power in range(1,maximum_power+1):
            value = sum(mode(m,power-1-m,k) for m in range(power))
            if power == 1: value -= 2*ell+k
            value = sp.expand(value)
            assert value.coeff(zeta2) == 0
            assert sp.expand(value-expected.coeff(x,power)) == 0,(k,power,value,expected.coeff(x,power))
            coefficient[power] = str(value)
        records[k] = coefficient
    result = {
        "scope":"New ordered thermal-cycle representation benchmark, not an independent loop-duality check",
        "physical_domain":"A=exp(2sigma)>1, x=1/A, ell=log(A)",
        "moment_formula":"B_k=-12 sum_m,n>=0 (-1)^(m+n) A^(-m-n-1) Res_c Res_a [pi² exp((a+c)ell)(f_m(a)+f_n(c))^k/(P(i(m-n-a+c))sin(pi a)sin(pi c))]-A^(-1)(2ell+k)",
        "residue_chamber":"a is taken first, |a|<<|c|; resonant bands are retained as higher ordered residues",
        "lowest_gluon":"-A^(-1)(2ell+k), iterated length <=1",
        "benchmark_power":maximum_power,"coefficient":records,
        "resonant_density_zeta2_cancels":True,
        "normalization_checks_passed":True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key!="coefficient"})


if __name__ == "__main__":
    main()
