"""Strengthen the exact compensated pack using finite inner-index sums.

Only harmonic bound polynomials are evaluated; no amplitude Taylor box.
"""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import argparse,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');x,y,X,Y=sp.symbols('x y X Y')
parser=argparse.ArgumentParser();parser.add_argument('--inner-cutoff',type=int,default=8);parser.add_argument('--output',default='refined-band.json');args=parser.parse_args();M=args.inner_cutoff
source=json.loads((HERE/'product-regroup.json').read_text())
pack=next(r for r in source['result']if r['H']==6)

@lru_cache(None)
def factor(word,H):
    if '0'not in word:
        m=len(word)-1
        return sp.S.One if m==0 else H if m==1 else (H**m-sp.binomial(m,2)*q*H**(m-2))/sp.factorial(m)
    r=len(word)-len(word.lstrip('1'));s=len(word)-r-1
    assert word[r:]==s*'0'+'1'
    m=r-1;out=sp.S.Zero
    for k in range(1,M+1):
        h=H-sp.harmonic(k);v=q-sp.harmonic(k,2)
        e=sp.S.One if m==0 else h if m==1 else (h**m-sp.binomial(m,2)*v*h**(m-2))/sp.factorial(m)
        out+=e/sp.Integer(k)**(s+1)
    return sp.expand(out)

@lru_cache(None)
def exact(word,n):
    """Return n*[z^n]H_word, with n positive."""
    if '0'not in word:indices=(1,)*(len(word)-1)
    else:
        r=len(word)-len(word.lstrip('1'));s=len(word)-r-1
        indices=(1,)*(r-1)+(s+1,)
    if not indices:return sp.S.One
    values=[Q(1)]+[Q(0)]*len(indices)
    # Tail lengths: appending an outer summation index uses old shorter tail.
    for k in range(1,n):
        previous=values[:]
        for length in range(1,len(indices)+1):
            exponent=indices[-length]
            values[length]+=previous[length-1]/k**exponent
    return sp.Rational(values[-1])

# Positivity needed when one finite normal moment is replaced by a lower endpoint.
for row in pack['pack']:
    for w in [row['left'],row['right']]:
        f=factor(w,x)
        assert all(interval(c)[0]>=0 for p,c in sp.Poly(f.subs(x,5+X).expand(),X).terms()),w

P=sp.Rational(15,16)*(x*factor('111111',y)+y*factor('111111',x))+sp.Rational(9,16)*factor('1111',x)*factor('1111',y)
for row in pack['lower_product']:
    a,b,c=row['left_depth'],row['right_depth'],sp.sympify(row['coefficient'])
    assert interval(c)[1]<0
    P+=c*x**(a-1)*y**(b-1)/(sp.factorial(a-1)*sp.factorial(b-1))
for row in pack['pack']:
    a,b,c=row['left'],row['right'],sp.Rational(row['amount'])
    P+=c*(factor(a,x)*factor(b,y)+(factor(b,x)*factor(a,y)if a!=b else 0))
P=sp.expand(P)
regions=[]
for lower in [sp.Rational(3),sp.Rational(4),sp.Rational(5),sp.Rational(6),None]:
    for k in range(40,97):
        upper=sp.Rational(k,8);lo=upper if lower is None else lower
        if upper<lo:continue
        # Both pure depth-four bounds and the two depth-two backbone bounds are nonnegative here.
        shifted=sp.Poly(P.subs({x:lo+X,y:upper+Y}).expand(),X,Y)
        if all(interval(c)[0]>=0 for p,c in shifted.terms()):
            regions.append({'x_min':str(lo),'y_min':str(upper),'constant_lower':str(interval(P.subs({x:lo,y:upper}))[0])})
            print('corner',lo,upper,flush=True);break

bands=[(3,3),(4,7),(8,15),(16,31),(32,63),(64,127),(128,255),(256,479)]
records=[]
for low,high in bands:
    B=sp.Rational(15,16)*(x*exact('111111',low)+factor('111111',x)*exact('11',low))
    B+=sp.Rational(9,16)*factor('1111',x)*exact('1111',low)
    for row in pack['lower_product']:
        a,b,c=row['left_depth'],row['right_depth'],sp.sympify(row['coefficient'])
        B+=c*x**(a-1)*exact('1'*b,high)/sp.factorial(a-1)
    for row in pack['pack']:
        a,b,c=row['left'],row['right'],sp.Rational(row['amount'])
        B+=c*(factor(a,x)*exact(b,low)+(factor(b,x)*exact(a,low)if a!=b else 0))
    B=sp.expand(B);entry={'normal_index_band':[low,high],'lower_polynomial':str(B)}
    for k in range(40,113):
        h=sp.Rational(k,8)
        if all(interval(c)[0]>=0 for p,c in sp.Poly(B.subs(x,h+X).expand(),X).terms()):
            entry.update({'harmonic_threshold':str(h),'constant_lower':str(interval(B.subs(x,h))[0])});break
    assert'harmonic_threshold'in entry
    records.append(entry);print('band',low,high,entry['harmonic_threshold'],flush=True)

(HERE/args.output).write_text(json.dumps({'inner_cutoff':M,'inner_cutoff_harmonic':str(sp.harmonic(M)), 'scope':'Exact positive backbone lower bound, both indices > inner_cutoff for global corners; tangential index > inner_cutoff for bands. No amplitude coefficient sampling.', 'backbone':[{'word':w,'lower_polynomial':str(factor(w,x))}for w in sorted({r[k]for r in pack['pack']for k in ['left','right']})],'global_lower_polynomial':str(P),'region':regions,'band':records},indent=2)+'\n')
