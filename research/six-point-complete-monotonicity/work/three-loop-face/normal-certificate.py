"""Exact proof certificate for the second normal derivative family."""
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
source=HERE/'normal-family.json';data=json.loads(source.read_text())['normal']['2']
A={int(p):{w:sp.sympify(c) for w,c in terms.items()} for p,terms in data.items()}
q=sp.Symbol('z2');s=sp.Symbol('z3');r=2*q*q/5
b=s/4-sp.Rational(23,128)
delta=3*q/16-s/4-sp.Rational(1,128)
c1=43*q*q/80-3*q/8-sp.Rational(1,16)-b*(q+1)/2
body={w:c for w,c in A[2].items() if w not in ['1','11','101','111','10001','10011','11001','11011','10111','11101']}
body.update({'1':c1,'111':delta})
gaps=[
(3*q/8,{'1':q,'101':-1},'convergent-tail'),
(sp.Rational(1,8),{'1':r,'10001':-1},'convergent-tail'),
(sp.Rational(1,8),{'1':r/4,'10011':-1},'convergent-tail'),
(sp.Rational(1,8),{'11':s,'11001':-1},'prefixed-convergent-tail'),
(sp.Rational(1,8),{'11':s,'11011':-1},'prefixed-convergent-tail'),
(sp.Rational(3,16),{'1':r,'10111':-1},'convergent-tail'),
(sp.Rational(3,16),{'111':q,'11101':-1},'prefixed-convergent-tail'),
(b,{'111':1,'1':(q+1)/2,'11':-1},'harmonic-square'),
]
rebuild=defaultdict(lambda:sp.S.Zero)
for w,c in body.items():
    assert interval(c)[0]>0,(w,c,interval(c))
    rebuild[w]+=c
for coefficient,terms,rule in gaps:
    assert interval(coefficient)[0]>0
    for w,c in terms.items():rebuild[w]+=coefficient*c
assert all(sp.expand(A[2].get(w,0)-rebuild.get(w,0))==0 for w in set(A[2])|set(rebuild))

@lru_cache(None)
def coefficient(word,n):
    if n<0:return Q(0)
    if not word:return Q(int(n==0))
    if not n:return Q(0)
    if word[0]=='0':return coefficient(word[1:],n)/n
    return sum((coefficient(word[1:],k) for k in range(n)),Q(0))/n

finite=[]
for m in range(20):
    expr=sp.expand(sum(c*sp.Rational(coefficient(w,m-p)) for p in [0,1] for w,c in A[p].items()))
    lo,hi=interval(expr)
    if m<2:assert expr==0
    else:assert lo>0,(m,expr,lo,hi)
    finite.append({'degree':m,'coefficient':str(expr),'lower_bound':str(lo),'upper_bound':str(hi)})
K=sp.expand(15*q/32-sp.Rational(7,32)-3*r/64-sp.Rational(20,19)*(3*q/32+s/4)-sp.Rational(20,361)*(q/8+sp.Rational(1,64)))
loK,hiK=interval(K)
assert loK>0
record={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'normal_order':2,'claim':'[y^2](-E3(1-x,1-y,1)) is absolutely monotone for 0<x<1','A2':{'positive':{w:str(c) for w,c in body.items()},'gap':[{'coefficient':str(c),'terms':{w:str(v) for w,v in terms.items()},'rule':rule} for c,terms,rule in gaps]},'D':{'definition':'A0+x*A1','finite':finite,'tail_range':'all m>=20','tail_bound':'m*[x^m]D>=K','K':str(K),'K_lower_bound':str(loK)},'delta_lower_bound':str(interval(delta)[0])}
(HERE/'normal-certificate.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'certified':True,'normal_order':2,'D_tail_margin_lower_decimal':float(loK),'A2_small_positive_scalar_lower_decimal':float(interval(delta)[0])},indent=2))
