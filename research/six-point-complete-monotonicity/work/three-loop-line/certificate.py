"""Prove positive Taylor coefficients of nonconstant -E3(u,1,1).

Exact coefficients through 63 plus an analytic harmonic lower bound for every
n >= 64. No numerical Taylor sampling is used in the proof.
"""
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import ZBOUNDS, interval

source=HERE/'hpl.json'
data=json.loads(source.read_text())
q=sp.Symbol('z2')
terms={w:sp.sympify(c) for w,c in data['function']['minus_E3'].items() if w}
assert terms['11']==-11*q*q/10
selected={'1001':q/2,'1101':3*q/4,'100001':sp.Rational(3,2),'110001':sp.Rational(3,2)}
for word,coefficient in selected.items():
    assert sp.expand(terms[word]-coefficient)==0
for word,coefficient in terms.items():
    if word!='11':
        assert interval(coefficient)[0]>=0,(word,coefficient)

N=63
@lru_cache(None)
def coefficients(word):
    if not word:
        return (Fraction(1),)+(Fraction(0),)*N
    previous=coefficients(word[1:])
    result=[Fraction(0)]*(N+1)
    if word[0]=='0':
        assert previous[0]==0
        for n in range(1,N+1):
            result[n]=previous[n]/n
    else:
        running=Fraction(0)
        for n in range(1,N+1):
            running+=previous[n-1]
            result[n]=running/n
    return tuple(result)

records=[]
for n in range(1,N+1):
    coefficient=sp.expand(sum(c*sp.Rational(coefficients(w)[n]) for w,c in terms.items()))
    lo,hi=interval(coefficient)
    assert lo>0,(n,coefficient,lo,hi)
    records.append({'power':n,'coefficient':str(coefficient),'lower_bound':str(lo),'upper_bound':str(hi)})

S2=sum(sp.Rational(1,k*k) for k in range(1,4))
S4=sum(sp.Rational(1,k**4) for k in range(1,4))
C2=sum(sp.harmonic(k)/k**2 for k in range(1,4))
C4=sum(sp.harmonic(k)/k**4 for k in range(1,4))
A=sp.expand(3*q*S2/4+3*S4/2-11*q*q/10)
B=sp.expand(q/2+sp.Rational(3,2)-3*q*C2/4-3*C4/2)
H63=sum(Fraction(1,k) for k in range(1,64))
assert H63>Fraction(9,2)
loA,hiA=interval(A)
C=sp.expand(sp.Rational(9,2)*A+B)
loC,hiC=interval(C)
assert loA>0 and loC>0
report={'function':'-E3(u,1,1)-(-E3(1,1,1))','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'claim':'all positive-degree Taylor coefficients in z=1-u are strictly positive','finite_power_range':[1,63],'finite_certificate':records,'tail':{'range':'all n >= 64','inequality':'n*[z^n]F >= A(zeta2)*H_(n-1)+B(zeta2) > (9/2)*A(zeta2)+B(zeta2) > 0','A':str(A),'B':str(B),'A_lower_bound':str(loA),'positive_tail_constant':str(C),'tail_constant_lower_bound':str(loC),'H63':str(H63)},'zeta_bounds':{str(z):[str(l),str(h)] for z,(l,h) in ZBOUNDS.items()}}
(HERE/'certificate.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'certified':True,'finite_coefficients':63,'tail':'all n>=64','tail_positive_constant_lower_bound_decimal':float(loC),'source_sha256':report['source_sha256']},indent=2))
