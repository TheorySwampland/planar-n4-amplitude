"""All-order certificate for [y]E4(1-x,1-y,1).

Convergent-tail MZV bounds plus an analytic harmonic tail leave only degrees
0..11 to certify exactly. No arbitrary Taylor cutoff is used.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
SOURCE=HERE/'first-normal.json'
data=json.loads(SOURCE.read_text())
q,s,t=sp.symbols('z2 z3 z5');r=2*q*q/5
zeta={0:sp.S.One,2:q,3:s,4:r,5:t,6:8*q**3/35}
exact_endpoint={'0011':r/4,'0101':3*r/4}
records={};lower={}
for name,key in [('C','constant'),('B','linear')]:
    terms={w:sp.sympify(c)for w,c in data[key].items()}
    K=defaultdict(lambda:sp.S.Zero);gaps=[];dropped=[]
    for word,c in terms.items():
        lo,hi=interval(c)
        if lo>=0:
            if set(word)<={'1'}:K[len(word)]+=c
            else:dropped.append({'word':word,'coefficient':str(c)})
        else:
            assert hi<0,(word,c,lo,hi)
            stripped=word.lstrip('0');leading=len(word)-len(stripped)
            b=len(stripped)-len(stripped.lstrip('1'));tail=stripped[b:]
            assert b>=1 and(not tail or tail.startswith('0'))
            M=exact_endpoint.get(tail,zeta[len(tail)])if tail else sp.S.One
            K[b]+=c*M
            gaps.append({'word':word,'coefficient':str(-c),'leading_zero_count':leading,'one_prefix_length':b,'tail':tail,'endpoint_upper':str(M),'rule':'delete leading zeros; convergent tail; MZV sum formula if not explicit'})
    K={b:sp.expand(c)for b,c in K.items()};lower[name]=K
    records[name]={'pure_one_lower':{str(b):str(c)for b,c in K.items()},'gap':gaps,'dropped_positive':dropped}
for b,c in lower['C'].items():assert interval(c)[0]>0,(b,c)
K=lower['B']
for b in [0,1,3,5,6]:assert interval(K[b])[0]>0,(b,K[b])
for b in [2,4]:assert interval(K[b])[1]<0,(b,K[b])
H,R=sp.symbols('H R')
P=sp.expand(K[1]+K[2]*H+K[3]*(H*H-q)/2+K[4]*H**3/6+K[5]*(H**4/24-q*H*H/4-r/4))
shift=sp.Poly(sp.expand(P.subs(H,3+R)),R)
shift_bounds=[]
for (power,),c in shift.terms():
    lo,hi=interval(c)
    assert lo>0,(power,c,lo,hi)
    shift_bounds.append({'power':power,'coefficient':str(c),'lower_bound':str(lo),'upper_bound':str(hi)})
assert sum(Q(1,k)for k in range(1,12))>3

@lru_cache(None)
def coeff(word,n):
    if not word:return Q(int(n==0))
    if n==0:return Q(0)
    if word[0]=='0':return coeff(word[1:],n)/n
    return sum((coeff(word[1:],k)for k in range(n)),Q(0))/n
C={w:sp.sympify(c)for w,c in data['constant'].items()};B={w:sp.sympify(c)for w,c in data['linear'].items()}
initial=[]
for n in range(12):
    c=sp.expand(sum(v*sp.Rational(coeff(w,n+1))for w,v in C.items())+sum(v*sp.Rational(coeff(w,n))for w,v in B.items()))
    lo,hi=interval(c)
    assert lo>0,(n,c,lo,hi)
    initial.append({'degree':n,'coefficient':str(c),'lower_bound':str(lo),'upper_bound':str(hi)})
record={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'claim':'g1=[y]E4(1-x,1-y,1) has strictly positive Taylor coefficients for every degree n>=0','decomposition':records,'tail':{'range':'n>=12','H_definition':'H_(n-1)>=H11>3','lower_polynomial':str(P),'positive_shift_at3':shift_bounds},'finite_initial':initial}
(HERE/'first-normal-certificate.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'certified':True,'finite_count':12,'tail':'alln>=12','C_lower':{str(b):str(c)for b,c in lower['C'].items()},'P3_lower_decimal':float(interval(P.subs(H,3))[0]),'minimum_initial_lower_decimal':min(float(interval(sp.sympify(row['coefficient']))[0])for row in initial)},indent=2))
