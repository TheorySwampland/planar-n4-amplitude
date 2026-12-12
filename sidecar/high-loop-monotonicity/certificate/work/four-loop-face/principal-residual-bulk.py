"""Certify a full-face harmonic tail by retaining the principal polynomial."""
from pathlib import Path
import argparse,hashlib,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
parser=argparse.ArgumentParser()
parser.add_argument('--minimum-index',type=int,default=64)
parser.add_argument('--threshold',default='81/16')
args=parser.parse_args()
x,y,X,Y=sp.symbols('x y X Y')
principal_path=HERE/'principal-bulk-reserve.json'
tail_path=HERE/f'principal-residual-tail-{args.minimum_index}.json'
principal=json.loads(principal_path.read_text())
tail=json.loads(tail_path.read_text())
Q=sum(sp.sympify(row['coefficient'])*X**row['power'][0]*Y**row['power'][1]for row in principal['polynomial'])
Q=sp.expand((Q+Q.xreplace({X:Y,Y:X}))/2)
h7=sp.Rational(363,140)
Q=sp.expand(Q.subs({X:x-h7,Y:y-h7}))
R=sp.S.Zero
for row in tail['product_lower']:
 c=sp.sympify(row['coefficient']);assert interval(c)[1]<0
 a,b=row['x_depth']-1,row['y_depth']-1
 R+=c*x**a*y**b/(sp.factorial(a)*sp.factorial(b))
P=sp.expand(Q+R)
threshold=sp.Rational(args.threshold)
assert threshold>sp.harmonic(max(8,args.minimum_index)-2)
rows=[]
for powers,c in sp.Poly(sp.expand(P.subs({x:X+threshold,y:Y+threshold})),X,Y).terms():
 lo,hi=interval(c)
 rows.append({'power':list(powers),'exact':str(c),'lower':str(lo),'upper':str(hi)})
success=all(sp.Rational(row['lower'])>0 for row in rows)
harmonic=sp.S.Zero;cutoff=1
while harmonic<threshold:
 harmonic+=sp.Rational(1,cutoff)
 cutoff+=1
result={'success':success,'definition':'i*j*[x^i*y^j]F4 >= P(H_(i-1),H_(j-1))',
 'minimum_index_in_residual':args.minimum_index,'harmonic_threshold':str(threshold),
 'integer_index_cutoff':cutoff,'harmonic_before_cutoff':str(harmonic-sp.Rational(1,cutoff-1)),
 'harmonic_at_cutoff':str(harmonic),
 'polynomial':str(P),'shifted_polynomial_coefficient':rows,
 'minimum_shifted_coefficient':str(min(sp.Rational(row['lower'])for row in rows)),
 'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()for path in [principal_path,tail_path]},
 'arithmetic':'Exact rational polynomial algebra with directed rational zeta enclosures.'}
name=f'principal-residual-bulk-{args.minimum_index}.json'
(HERE/name).write_text(json.dumps(result,indent=2)+'\n')
print('threshold',threshold,'success',success,'minimum',result['minimum_shifted_coefficient'],flush=True)
assert success
