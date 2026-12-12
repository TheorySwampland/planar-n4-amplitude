"""Directional principal-residual coverage using exact normal-index moments."""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import hashlib,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
x,y,X=sp.symbols('x y X');h0=sp.Rational(363,140)
uniform=json.loads((HERE/'principal-uniform-new.json').read_text())
reserve=json.loads((HERE/'principal-bulk-reserve.json').read_text())
B=sum(sp.Rational(r['simple_lower_coefficient'])*x**r['power'][0]*y**r['power'][1]for r in reserve['polynomial'])
B=sp.expand((B+B.xreplace({x:y,y:x}))/2)

@lru_cache(None)
def elementary(n,m):
    values=[Q(1)]+[Q(0)]*m
    for k in range(1,n+1):
        for r in range(m,0,-1):values[r]+=values[r-1]/k
    return sp.Rational(values[m])

records=[]
for low,high in [(j,j)for j in range(3,8)]+[(8,11),(12,15),(16,23),(24,31),(32,47),(48,63),(64,95),(96,127),(128,191),(192,255)]:
    if low<8:
        rows=[r for r in uniform['region']if r['region']=='strip'and r['fixed_index']==low]
        assert len(rows)==2
        principal=sum(sum(sp.Rational(c['lower'])*(x-h0)**c['power'][0]for c in r['coefficient'])for r in rows)/2
        N=3
    else:
        principal=B.subs({x:x-h0,y:sp.harmonic(low-1)-h0},simultaneous=True)
        N=8
    residual=json.loads((HERE/f'principal-residual-tail-{N}.json').read_text())
    P=principal
    for row in residual['product_lower']:
        a,b,c=row['x_depth'],row['y_depth'],sp.sympify(row['coefficient'])
        assert interval(c)[1]<0
        P+=c*x**(a-1)*elementary(high-1,b-1)/sp.factorial(a-1)
    P=sp.expand(P)
    for k in range(24,113):
        h=sp.Rational(k,8)
        shifted=sp.Poly(P.subs(x,h+X).expand(),X)
        if all(interval(c)[0]>=0 for p,c in shifted.terms()):
            assert interval(P.subs(x,h))[0]>0
            record={'normal_index_band':[low,high],'harmonic_threshold':str(h),'residual_minimum_index':N,'lower_polynomial':str(P),'shifted_coefficient':[{'power':p[0],'coefficient':str(c),'lower':str(interval(c)[0])}for p,c in shifted.terms()]}
            records.append(record);print(low,high,h,flush=True);break
    else:raise AssertionError((low,high))
(HERE/'principal-band.json').write_text(json.dumps({'scope':'For normal j in each band and free i>=8, coefficient i*j*c_ij is bounded below by the stored polynomial in H_(i-1). No amplitude Taylor coefficients sampled.','source_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()for name in ['principal-uniform-new.json','principal-bulk-reserve.json','principal-residual-tail-3.json','principal-residual-tail-8.json']},'band':records},indent=2)+'\n')
