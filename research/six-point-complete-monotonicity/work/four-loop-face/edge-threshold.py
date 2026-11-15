"""Uniform edge tail of the four-loop face coefficient lower bound."""
from pathlib import Path
import json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');x,X=sp.symbols('x X')
items=json.loads((HERE/'tail-lower.json').read_text())['coefficient']
# This covers1<=H_(j-1)<=7; the complementary square is in tail-threshold.json.
P=sp.Rational(15,16)*(x**5-10*q*x**3)/120
for row in items:
    c=sp.sympify(row['coefficient']);lo,hi=interval(c)
    if hi>=0:continue
    a,b=row['x_depth'],row['y_depth']
    factor=sp.Integer(7)**max(b-2,0)
    P+=c*factor*x**(a-1)/(sp.factorial(a-1)*sp.factorial(b-1))
P=sp.expand(P)
report={'polynomial':str(P),'lower_bound':'i*j*c_ij >= H_(j-1)*P(H_(i-1)) when H_(i-1)>=5 and1<=H_(j-1)<=7','threshold':None}
for H in range(7,41):
    shifted=sp.Poly(P.subs(x,H+X).expand(),X)
    negative=[(p,str(c))for p,c in shifted.terms()if interval(c)[0]<0]
    print(H,len(negative),'constantlower',float(interval(P.subs(x,H))[0]))
    if not negative:
        report['threshold']=H;report['shifted']=[{'power':p[0],'coefficient':str(c),'lower_bound':str(interval(c)[0])}for p,c in shifted.terms()];break
(HERE/'edge-threshold.json').write_text(json.dumps(report,indent=2)+'\n')
