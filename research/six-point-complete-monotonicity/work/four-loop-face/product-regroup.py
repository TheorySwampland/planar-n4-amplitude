"""Bounded LP regrouping of weight-eight shuffle products with tail compensation.

No amplitude coefficient grid is evaluated. Floating LP discovers a candidate;
any rationalized pack is reconstructed exactly from the source afterwards.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib,itertools,json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
from principal_mzv import known,comp
q,s,t=sp.symbols('z2 z3 z5')
sub={q:sp.zeta(2),s:sp.zeta(3),t:sp.zeta(5)}
val=lambda x:float(sp.sympify(x).subs(sub))
D={w:sp.sympify(c)for w,c in json.loads((HERE/'radial.json').read_text())['function']['E4'].items()if'1'in w and'2'in w}

@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    out=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():out[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():out[b[0]+w]+=c
    return dict(out)

def product(a,b):
    out=defaultdict(int)
    for u,v in [(a,b)] if a==b else[(a,b),(b,a)]:
        for w,c in shuffle(u,v.replace('1','2')).items():out[w]+=c
    return dict(out)

@lru_cache(None)
def domination(word):
    cuts=[i for i in range(1,len(word))if word[i]=='0' and word[i-1]!='0' and {'1','2'}<=set(word[:i])]
    if cuts:
        cut=cuts[0];prefix,tail=word[:cut],word[cut:]
        M=known[comp(tail.replace('2','1'))]
    else:prefix=word;tail='';M=sp.S.One
    factor=sp.S.One
    for i,a in enumerate(prefix):
        if a=='0':factor/=sum(b!='0'for b in prefix[i+1:])
    return prefix.replace('0',''),sp.expand(M*factor)

backbones=['1'*r+'0'*ss+'1'for r in range(1,6)for ss in range(1,6)if r+ss+1<8]
pures=['1'*r for r in range(1,8)]
setpairs=set()
for a in backbones:
    for b in pures+backbones:
        if len(a)+len(b)==8:setpairs.add(tuple(sorted((a,b))))
candidates=[{'left':a,'right':b,'word':product(a,b)}for a,b in sorted(setpairs)]
zero_words={w for w in D if len(w)==8 and '0'in w}
zero_words.update(w for P in candidates for w in P['word'])
zero_words=sorted(zero_words)
# Lower-weight negative costs are fixed. Weight8 costs are LP variables.
base={w:c for w,c in D.items()if'0'not in w}
for w,c in D.items():
    if '0'not in w or len(w)==8:continue
    if interval(c)[1]<0:
        plain,M=domination(w);base[plain]=sp.expand(base.get(plain,0)+c*M)
plains=set(base)
for w in zero_words:plains.add(domination(w)[0])
for n in range(2,8):
    plains.update(''.join(w)for w in itertools.product('12',repeat=n)if'1'in w and'2'in w)
groups=sorted({(w.count('1'),w.count('2'))for w in plains if len(w)<8})
plain_rows=sorted(w for w in plains if len(w)<8)
npd,nz,ng=len(candidates),len(zero_words),len(groups)
wi={w:i for i,w in enumerate(zero_words)};gi={p:i for i,p in enumerate(groups)}
A=lil_matrix((nz+len(plain_rows),npd+nz+ng));rhs=np.zeros(A.shape[0])
for w,i in wi.items():
    rhs[i]=val(D.get(w,0));A[i,npd+i]=-1
for p,P in enumerate(candidates):
    for w,c in P['word'].items():A[wi[w],p]=c
for j,w in enumerate(plain_rows):
    row=nz+j;rhs[row]=val(base.get(w,0));A[row,npd+nz+gi[(w.count('1'),w.count('2'))]]=1
plain_index={w:nz+j for j,w in enumerate(plain_rows)}
for w,i in wi.items():
    plain,M=domination(w);A[plain_index[plain],npd+i]=val(M)
bounds=[(0,None)]*(npd+nz)+[(None,0)]*ng


def e_lower(m,h,shift=False):
    if m==0:return sp.S.One
    H=sp.sympify(h)-(1 if shift else 0)
    z2=q-(1 if shift else 0)
    if m==1:return H
    return (H**m-sp.binomial(m,2)*z2*H**(m-2))/sp.factorial(m)

def factor_lower(word,h):
    if '0'not in word:return e_lower(len(word)-1,h)
    r=len(word)-len(word.lstrip('1'))
    assert word[r:-1].strip('0')=='' and r>=1
    return e_lower(r-1,h,True)


def exact_pack(amounts):
    remainder=D.copy()
    for P,a in zip(candidates,amounts):
        if not a:continue
        for w,c in P['word'].items():remainder[w]=sp.expand(remainder.get(w,0)-a*c)
    reduced={w:c for w,c in remainder.items()if'0'not in w}
    for w,c in remainder.items():
        if '0'not in w:continue
        lo,hi=interval(c)
        if lo>=0:continue
        assert hi<0,(w,c)
        plain,M=domination(w);reduced[plain]=sp.expand(reduced.get(plain,0)+c*M)
    reducedgroups={}
    for group in groups:
        vals=[reduced.get(w,sp.S.Zero)for w in plain_rows if(w.count('1'),w.count('2'))==group]
        m=min(vals,key=val)
        assert all(interval(sp.expand(c-m))[0]>=0 for c in vals)
        reducedgroups[group]=m
    return reducedgroups

baseline=exact_pack([sp.S.Zero]*npd)
records=[]
old_records=[]
if '--certificate-only' in sys.argv:
    old_records=json.loads((HERE/'product-regroup.json').read_text())['result']
for H in [6,5]:
    objective=np.zeros(npd+nz+ng)
    for p,P in enumerate(candidates):
        score=factor_lower(P['left'],H)*factor_lower(P['right'],H)*(1 if P['left']==P['right'] else 2)
        objective[p]=-val(score)
    for group,i in gi.items():
        a,b=group;objective[npd+nz+i]=-H**(a+b-2)/(sp.factorial(a-1)*sp.factorial(b-1))
    if old_records:
        saved=next(r for r in old_records if r['H']==H)
        allocation={(r['left'],r['right']):sp.Rational(r['amount'])for r in saved['pack']}
        amounts=[allocation.get((P['left'],P['right']),sp.S.Zero)for P in candidates]
    else:
        result=linprog(objective,A_ub=A.tocsr(),b_ub=rhs,bounds=bounds,method='highs')
        print('H',H,'LP',result.success,result.message,flush=True)
        if not result.success:
            records.append({'H':H,'success':False,'message':result.message});continue
        amounts=[sp.Rational(F(float(x)).limit_denominator(1000000))for x in result.x[:npd]]
    exact=exact_pack(amounts)
    gain=sum(a*factor_lower(P['left'],H)*factor_lower(P['right'],H)*(1 if P['left']==P['right'] else 2)for P,a in zip(candidates,amounts))
    gain+=sum((exact[pair]-baseline[pair])*H**(sum(pair)-2)/(sp.factorial(pair[0]-1)*sp.factorial(pair[1]-1))for pair in groups)
    gain=sp.expand(gain);lo,hi=interval(gain)
    row={'H':H,'success':True,'gain':str(gain),'gain_lower':str(lo),'gain_upper':str(hi),'pack':[{'left':P['left'],'right':P['right'],'amount':str(a)}for P,a in zip(candidates,amounts)if a>0],'lower_product':[{'left_depth':a,'right_depth':b,'coefficient':str(c)}for(a,b),c in exact.items()if c!=0]}
    records.append(row)
    print('nonzero products',len(row['pack']),'gain_lower',float(lo),flush=True)

# A proof after discovery: all signs below use exact rational zeta enclosures.
x,y,X,Y=sp.symbols('x y X Y')
best=next(r for r in records if r['H']==6)
top={(2,6):sp.Rational(15,16),(4,4):sp.Rational(9,16),(6,2):sp.Rational(15,16)}
for letters in itertools.product('12',repeat=8):
    word=''.join(letters)
    if '1'not in word or '2'not in word:continue
    assert interval(D.get(word,sp.S.Zero)-top.get((word.count('1'),word.count('2')),0))[0]>=0
P=sp.Rational(15,16)*(x*e_lower(5,y)+y*e_lower(5,x))
P+=sp.Rational(9,16)*e_lower(3,x)*e_lower(3,y)
for r in best['lower_product']:
    a,b,c=r['left_depth'],r['right_depth'],sp.sympify(r['coefficient'])
    assert interval(c)[1]<0
    P+=c*x**(a-1)*y**(b-1)/(sp.factorial(a-1)*sp.factorial(b-1))
for r in best['pack']:
    a,b,c=r['left'],r['right'],sp.Rational(r['amount'])
    P+=c*(factor_lower(a,x)*factor_lower(b,y)
          +(factor_lower(b,x)*factor_lower(a,y)if a!=b else 0))
P=sp.expand(P)
assert sp.expand(P-P.xreplace({x:y,y:x}))==0
region=[]
for a,b in [(sp.Rational(53,8),sp.Rational(53,8)),
            (sp.Rational(3,2),sp.Rational(47,4)),(2,11),(3,10),(4,9),
            (5,sp.Rational(33,4)),(6,sp.Rational(29,4))]:
    shifted=sp.Poly(P.subs({x:X+a,y:Y+b}).expand(),X,Y)
    coefficients=[]
    for powers,c in shifted.terms():
        lower=interval(c)[0]
        assert lower>=0,(a,b,powers,c,float(lower))
        coefficients.append({'powers':list(powers),'coefficient':str(c),'lower':str(lower)})
    constant=interval(P.subs({x:a,y:b}))[0]
    assert constant>0
    region.append({'x_min':str(a),'y_min':str(b),'constant_lower':str(constant),
                   'shifted_coefficient':coefficients})
    print('uniform region',a,b,'constant lower',float(constant),flush=True)
proof={'domain':'min(x,y)>=1 and max(x,y)>=3, with x=H_(i-1), y=H_(j-1)',
       'polynomial':str(P),'region':region,'transpose_regions_also_valid':True}
(HERE/'product-regroup.json').write_text(json.dumps({
    'candidate_count':npd,'negative_slack_count':nz,'row_count':A.shape[0],
    'source_sha256':hashlib.sha256((HERE/'radial.json').read_bytes()).hexdigest(),
    'scope':'Exact rational shuffle-product allocation with covered-tail compensation; uniform harmonic regions certified after numerical LP discovery',
    'result':records,'uniform_bound':proof},indent=2)+'\n')
