"""Exact targeted coefficient and diagonal logarithmic layer of the remainder."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib,json,sys
from pathlib import Path
import sympy as sp
from principal_mzv import known as mzv, comp
HERE=Path(__file__).resolve().parent
SOURCE=HERE/'normal-family-remainder.json'
terms={w:sp.sympify(c,rational=True) for w,c in json.loads(SOURCE.read_text())['term'].items()}
assert not any(c.has(sp.Float) for c in terms.values())
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
@lru_cache(None)
def coefficient(w,i,j):
    if not w:return Q(int(i==j==0))
    if i+j==0:return Q(0)
    if w[0]=='0':return coefficient(w[1:],i,j)/(i+j)
    if w[0]=='1':return sum((coefficient(w[1:],k,j)for k in range(i)),Q(0))/(i+j)
    return sum((coefficient(w[1:],i,k)for k in range(j)),Q(0))/(i+j)
@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    out=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():out[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():out[b[0]+w]+=c
    return dict(out)
@lru_cache(None)
def regularize(word):
    """Exact HPL -> sum coefficient * L^power * convergent HPL."""
    if not word:return {(0,''):sp.S.One}
    if word[0]=='0':return {(0,word):sp.S.One}
    if set(word)=={'1'}:return {(len(word),''):1/sp.factorial(len(word))}
    tail=word[1:];sh=shuffle('1',tail);factor=sh[word]
    out=defaultdict(lambda:sp.S.Zero)
    for (p,t),c in regularize(tail).items():out[(p+1,t)]+=c/factor
    for other,m in sh.items():
        if other==word:continue
        for key,c in regularize(other).items():out[key]-=sp.Rational(m,factor)*c
    return {key:c for key,c in out.items() if c}
diagonal=defaultdict(lambda:sp.S.Zero)
for w,c in terms.items():diagonal[w.replace('2','1')]+=c
diagonal={w:c for w,v in diagonal.items() if (c:=sp.expand(v))!=0}
regular=defaultdict(lambda:sp.S.Zero)
for w,c in diagonal.items():
    for key,v in regularize(w).items():regular[key]+=c*v
regular={key:c for key,v in regular.items() if (c:=sp.expand(v))!=0}
layer=defaultdict(lambda:sp.S.Zero)
for (p,t),c in regular.items():
    if p>=2:layer[p]+=c*(mzv[comp(t)] if t else 1)
layer={p:sp.expand(c) for p,c in layer.items()}
length_layer={}
for length in sorted({len(w)for w in terms}):
    block=defaultdict(lambda:sp.S.Zero)
    for w,c in terms.items():
        if len(w)!=length:continue
        for(p,t),v in regularize(w.replace('2','1')).items():
            if p>=2:block[p]+=c*v*(mzv[comp(t)] if t else 1)
    length_layer[str(length)]={str(p):str(sp.expand(c))for p,c in sorted(block.items())}
q,s,t=sp.symbols('z2 z3 z5')
assert sp.expand(layer[6])==0
assert sp.expand(layer[5]-s/12)==0
assert sp.expand(layer[4]-q*q/160)==0
assert sp.expand(layer[3]-25*q*s/48-49*t/96)==0
assert sp.expand(layer[2]-53*q**3/48+s*s/2)==0
assert sp.sympify(length_layer['8']['6'])==-q/36
assert sp.sympify(length_layer['6']['6'])==q/36
record={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'scope':'One targeted bivariate coefficient and exact diagonal logarithmic powers >=2; no finite box scan','mixed_coefficient':{},'diagonal_hpl':{w:str(c)for w,c in sorted(diagonal.items())},'diagonal_exact_log_hpl':[{'log_power':p,'word':w,'coefficient':str(c)}for(p,w),c in sorted(regular.items())],'diagonal_endpoint_layer':{str(p):str(c)for p,c in sorted(layer.items())},'word_length_endpoint_layer':length_layer,'normalization':'Actual physical E4; genuine zeta(5,3) constant cancels from the mixed remainder.','parsing':'rational=True preserves the finitely many dyadic decimal source literals exactly.'}
for i,j in [(1,1)]:
    c=sp.expand(sum(c*sp.Rational(coefficient(w,i,j))for w,c in terms.items()))
    lo,hi=interval(c)
    record['mixed_coefficient'][f'{i},{j}']={'exact':str(c),'lower':str(lo),'upper':str(hi),'sign':('positive' if lo>0 else 'negative' if hi<0 else 'undetermined')}
    print('coefficient',i,j,c,'interval',float(lo),float(hi))
print('diagonal',len(diagonal),'regular terms',len(regular))
for p,c in sorted(layer.items(),reverse=True):print('L^',p,c)
(HERE/'remainder-layer.json').write_text(json.dumps(record,indent=2)+'\n')
