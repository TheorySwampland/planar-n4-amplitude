"""Sharper analytic edge after the first two normal families are proved."""
import json,sys
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');x,X=sp.symbols('x X')
items=json.loads((HERE/'tail-lower.json').read_text())['coefficient']
P=(x**5-10*q*x**3)/128
for row in items:
    c=sp.sympify(row['coefficient'])
    if interval(c)[1]>=0:continue
    a,b=row['x_depth'],row['y_depth']
    factor=sp.Rational(2,3) if b==1 else sp.Integer(7)**(b-2)
    P+=c*factor*x**(a-1)/(sp.factorial(a-1)*sp.factorial(b-1))
P=sp.expand(P)
report={'domain':'H_(j-1) in [3/2,7],i,j>=3; first2normalfamiliescoverminindex<=2','polynomial':str(P),'threshold':None}
for H in range(7,14):
    shifted=sp.Poly(P.subs(x,H+X).expand(),X)
    if all(interval(c)[0]>=0 for p,c in shifted.terms()):
        report['threshold']=H;report['shifted']=[{'power':p[0],'coefficient':str(c),'lower_bound':str(interval(c)[0])}for p,c in shifted.terms()];break
(HERE/'edge-after-second.json').write_text(json.dumps(report,indent=2)+'\n')
print('newedgeharmonicthreshold',report['threshold'],'constantlower',float(interval(P.subs(x,report['threshold']))[0]))
