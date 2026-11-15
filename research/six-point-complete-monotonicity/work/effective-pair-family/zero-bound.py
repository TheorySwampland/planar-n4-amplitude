"""Uniform analytic lower bounds for e_(0,j,k), j=1..4, k>=K."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import ZBOUNDS
q,c,f,z=sp.symbols('q c f z')
ql,qh=F(3,2),F(5,3)


def polynomial_interval(expr,ranges):
    variables=tuple(ranges)
    lo=hi=F(0)
    for powers,coef in sp.Poly(sp.expand(expr),*variables).terms():
        a=b=F(coef)
        for variable,power in zip(variables,powers):
            l,h=ranges[variable]
            if a>=0:a,b=a*l**power,b*h**power
            else:a,b=a*h**power,b*l**power
        lo+=a;hi+=b
    return lo,hi

rows=[]
for j in range(1,5):
    y=sp.harmonic(j);b=sp.Rational(1,j+1);p=sp.harmonic(j,2);Cj=sp.harmonic(j,3)
    e=q-p
    xi=Cj-sum((sp.harmonic(r-1)/r**2 for r in range(1,j+1)),sp.S.Zero)-y*e
    for K in [5]:
        T=sp.Rational(1,j)+(1-b)/K
        expression=(4-2*b-2*c)*y*z+(q+2)*(y+z)+4-Cj-sp.Rational(5,4)+sp.Rational(3,2)*xi-q*(2*(b+c)+3*T)+2*b*c*(b+c)+2*(b*b+c*c)+2*(b+c)+b*c*(y+z)+b*y+c*z+2*b*b*(z-y)+2*c*c*(y-z)+e*(-sp.Rational(5,2)*b-2*c+2*y-2*z-5)+f*(-2*b-sp.Rational(5,2)*c-2*y+2*z-5)
        expression=sp.expand(expression)
        slope=expression.coeff(z,1);constant=expression.coeff(z,0)
        assert sp.expand(expression-slope*z-constant)==0
        ranges={q:(ql,qh),c:(F(0),F(1,K+1)),f:(F(0),F(1,K+1)+F(1,(K+1)**2))}
        al,ah=polynomial_interval(slope,ranges);bl,bh=polynomial_interval(constant,ranges)
        endpoint=al*F(sp.harmonic(K))+bl
        row={'j':j,'K':K,'slope':str(slope),'constant':str(constant),'slope_lower':str(al),'constant_lower':str(bl),'endpoint_lower':str(endpoint),'success':al>0 and endpoint>0}
        print(j,K,'A',float(al),'B',float(bl),'endpoint',float(endpoint),row['success'],flush=True)
        if row['success']:
            rows.append(row);break
    else:rows.append(row)
(HERE/'zero-bound.json').write_text(json.dumps({'input':'Strong-axis unspecialized zero-slab lower formula, with Ck<=5/4,xi_k>=0,Tjk<=1/j+(j/(j+1))/K','zeta2_bounds':[str(ql),str(qh)],'result':rows},indent=2)+'\n')
