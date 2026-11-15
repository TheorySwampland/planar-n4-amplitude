"""Analytic normal-index bands using exact finite elementary harmonic sums."""
from fractions import Fraction as Q
import json,sys
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');x,X=sp.symbols('x X')
items=json.loads((HERE/'tail-lower.json').read_text())['coefficient']


def elementary(n,max_depth=5):
    e=[Q(1)]+[Q(0)]*max_depth
    for k in range(1,n+1):
        for r in range(max_depth,0,-1):e[r]+=e[r-1]/k
    return [sp.Rational(v)for v in e]

bands=[(2,2),(3,3),(4,7),(8,15),(16,31),(32,63),(64,127),(128,255),(256,639)]
report=[]
for low,high in bands:
    minimum,maximum=elementary(low-1),elementary(high-1)
    P=sp.S.Zero
    for row in items:
        a,b=row['x_depth'],row['y_depth'];c=sp.sympify(row['coefficient'])
        lo,hi=interval(c)
        if hi<0:P+=c*x**(a-1)*maximum[b-1]/sp.factorial(a-1)
        else:
            assert lo>0
            left={2:x,4:(x**3-3*q*x)/6,6:(x**5-10*q*x**3)/120}[a]
            P+=c*left*minimum[b-1]
    P=sp.expand(P)
    row={'normal_index_band':[low,high],'lower_polynomial':str(P),'harmonic_threshold':None}
    for H in range(5,21):
        shifted=sp.Poly(P.subs(x,H+X).expand(),X)
        if all(interval(c)[0]>=0 for p,c in shifted.terms()):
            row['harmonic_threshold']=H;row['constant_lower']=str(interval(P.subs(x,H))[0]);break
    report.append(row)
    print(low,high,'Hmax threshold',row['harmonic_threshold'],'constantlower',float(Q(row['constant_lower']))if row['harmonic_threshold'] else None,flush=True)
(HERE/'banded-threshold.json').write_text(json.dumps({'method':'Positive elementary harmonic moments use bandlowerendpoint; negative terms use bandupperendpoint. Noamplitudecoefficientsaresampled.','result':report},indent=2)+'\n')
