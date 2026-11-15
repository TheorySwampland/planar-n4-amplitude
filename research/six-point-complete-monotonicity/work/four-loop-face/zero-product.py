"""Extract provably positive tensor products from unused positive radial words."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import itertools,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import sympy as sp
HERE=Path(__file__).resolve().parent
source=json.loads((HERE/'radial.json').read_text())['function']['E4']
available={w:sp.Rational(c)for w,c in source.items()if len(w)==8 and '0'in w and '1'in w and '2'in w and sp.Rational(c)>0}

@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    out=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():out[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():out[b[0]+w]+=c
    return dict(out)

def words(n):return [''.join(w)+'1'for w in itertools.product('01',repeat=n-1)]

def coef(w,n):
    if not w:return Q(int(n==0))
    if n==0:return Q(0)
    if w[0]=='0':return coef(w[1:],n)/n
    return sum((coef(w[1:],k)for k in range(n)),Q(0))/n

def large_lower(w,h=7):
    if '0'not in w:
        m=len(w)-1;a=h;p=sp.zeta(2)
    else:
        r=len(w)-len(w.lstrip('1'))
        if r==0 or w[r:-1].strip('0'):return 0.
        m=r-1;a=h-1;p=sp.zeta(2)-1
    if m==0:return 1.
    if m==1:return float(a)
    return max(0.,float((a**m-sp.binomial(m,2)*p*a**(m-2))/sp.factorial(m)))

candidates=[]
eligible=[]
seen=set()
for left_weight in range(1,8):
    for left in words(left_weight):
        for right in words(8-left_weight):
            key=tuple(sorted((left,right)))
            if key in seen or ('0'not in left and '0'not in right):continue
            seen.add(key)
            row=defaultdict(int)
            for w,c in shuffle(left,right.replace('1','2')).items():row[w]+=c
            if left!=right:
                for w,c in shuffle(right,left.replace('1','2')).items():row[w]+=c
            if not all(w in available for w in row):continue
            eligible.append({'left':left,'right':right,'maximum_coefficient':str(min(available[w]/c for w,c in row.items()))})
            score=large_lower(left)*float(2*coef(right,2))
            if left!=right:score+=large_lower(right)*float(2*coef(left,2))
            # Small secondary objective permits products useful in the bulk.
            score+=1e-4*large_lower(left)*large_lower(right)
            if score<=0:continue
            candidates.append((left,right,dict(row),score))
print('positive product candidates',len(candidates),'eligible products',len(eligible),'available zero words',len(available),flush=True)
if not candidates:
    report={'scope':'Symmetrized product of two single-variable HPLs, totalweight8, containingzeros; every shuffle word must already have a strictly positive source coefficient','eligible':eligible,'candidate_count':0,'status':'No candidate with positive selected edge/bulk lower-score; no packing or amplitude coefficient box performed'}
    (HERE/'zero-product.json').write_text(json.dumps(report,indent=2)+'\n')
    raise SystemExit(0)
keys=sorted(available);index={w:i for i,w in enumerate(keys)}
A=lil_matrix((len(keys),len(candidates)))
for j,(_,_,row,_)in enumerate(candidates):
    for w,c in row.items():A[index[w],j]=c
r=linprog(-np.array([score for a,b,row,score in candidates]),A_ub=A.tocsr(),b_ub=np.array([float(available[w])for w in keys]),bounds=(0,None),method='highs')
assert r.success,r.message
packing=[];used=defaultdict(lambda:sp.S.Zero)
for (a,b,row,score),x in zip(candidates,r.x):
    if x<=1e-10:continue
    amount=sp.Rational(Q(float(x)).limit_denominator(1000000))
    packing.append({'left':a,'right':b,'symmetric_pair':a!=b,'coefficient':str(amount),'score':score})
    for w,c in row.items():used[w]+=amount*c
assert all(used[w]<=available[w]for w in used),'Rational allocation needs adjustment'
report={'scope':'Exact nonnegative shuffle-product packing inside positive weight-eight zero-containing radial words, disjoint from the existing binary lower bound','candidate_count':len(candidates),'packing':packing,'unused_word_count':sum(available[w]-used[w]>0 for w in available),'total_objective':sum(float(sp.Rational(row['coefficient']))*row['score']for row in packing)}
(HERE/'zero-product.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
