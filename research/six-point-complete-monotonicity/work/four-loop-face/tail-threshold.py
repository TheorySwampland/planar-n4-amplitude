"""Certified harmonic threshold search for the analytic product lower bound."""
from pathlib import Path
import json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');x,y,X,Y=sp.symbols('x y X Y')
items=json.loads((HERE/'tail-lower.json').read_text())['coefficient']
e3=lambda h:(h**3-3*q*h)/6
e5=lambda h:(h**5-10*q*h**3)/120
P=sp.S.Zero
for row in items:
    a,b=row['x_depth'],row['y_depth'];c=sp.sympify(row['coefficient'])
    lo,hi=interval(c)
    if hi<0:P+=c*x**(a-1)*y**(b-1)/(sp.factorial(a-1)*sp.factorial(b-1))
    else:
        assert lo>0
        left={1:sp.S.One,2:x,4:e3(x),6:e5(x)}[a]
        right={1:sp.S.One,2:y,4:e3(y),6:e5(y)}[b]
        P+=c*left*right
P=sp.expand(P)
report={'polynomial':str(P),'domain':'x=H_(i-1)>=5,y=H_(j-1)>=5','threshold':None}
for H in range(5,31):
    shifted=sp.Poly(P.subs({x:H+X,y:H+Y}).expand(),X,Y)
    negative=[]
    for powers,c in shifted.terms():
        if interval(c)[0]<0:negative.append((powers,str(c),float(interval(c)[0])))
    print(H,'negativecoeff',len(negative),'constantlower',float(interval(P.subs({x:H,y:H}))[0]))
    if not negative:
        report['threshold']=H
        report['shifted']=[{'powers':list(p),'coefficient':str(c),'lower':str(interval(c)[0])}for p,c in shifted.terms()]
        break
(HERE/'tail-threshold.json').write_text(json.dumps(report,indent=2)+'\n')
