"""Certified harmonic tail thresholds for an index-aware refined word bound."""
from pathlib import Path
import argparse,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
parser=argparse.ArgumentParser();parser.add_argument('--input',default='refined-tail.json');parser.add_argument('--output',default='refined-threshold.json');args=parser.parse_args()
data=json.loads((HERE/args.input).read_text());items=data['coefficient'];N=data['minimum_index']
q=sp.Symbol('z2');x,y,X,Y=sp.symbols('x y X Y');P=sp.S.Zero
for row in items:
 a,b=row['x_depth'],row['y_depth'];c=sp.sympify(row['coefficient'])
 if interval(c)[1]<0:P+=c*x**(a-1)*y**(b-1)/(sp.factorial(a-1)*sp.factorial(b-1))
 else:
  left={1:sp.S.One,2:x,3:(x*x-q)/2,4:(x**3-3*q*x)/6,6:(x**5-10*q*x**3)/120}[a]
  right={1:sp.S.One,2:y,3:(y*y-q)/2,4:(y**3-3*q*y)/6,6:(y**5-10*q*y**3)/120}[b]
  P+=c*left*right
P=sp.expand(P);bulk=None
for H in range(5,14):
 if all(interval(c)[0]>=0 for p,c in sp.Poly(P.subs({x:H+X,y:H+Y}).expand(),X,Y).terms()):bulk=H;break
assert bulk is not None
hmin=sp.harmonic(N-1)
E=(x**5-10*q*x**3)/128
for row in items:
 c=sp.sympify(row['coefficient'])
 if interval(c)[1]>=0:continue
 a,b=row['x_depth'],row['y_depth']
 factor=1/hmin if b==1 else sp.Integer(bulk)**(b-2)
 E+=c*factor*x**(a-1)/(sp.factorial(a-1)*sp.factorial(b-1))
E=sp.expand(E);edge=None
for H in range(bulk,20):
 if all(interval(c)[0]>=0 for p,c in sp.Poly(E.subs(x,H+X).expand(),X).terms()):edge=H;break
out={'minimum_index':N,'bulk_harmonic_threshold':bulk,'bulk_polynomial':str(P),'bulk_constant_lower':str(interval(P.subs({x:bulk,y:bulk}))[0]),'edge_harmonic_threshold':edge,'edge_polynomial':str(E),'edge_constant_lower':str(interval(E.subs(x,edge))[0])if edge else None}
(HERE/args.output).write_text(json.dumps(out,indent=2)+'\n')
print('minimum_index',N,'bulk',bulk,'edge',edge)
