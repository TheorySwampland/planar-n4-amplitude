"""Construct an analytic lower polynomial for every sufficiently large line coefficient."""
import json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q,s,z5,H=sp.symbols('z2 z3 z5 H')
data=json.loads((HERE/'hpl.json').read_text())['HPL']
# n*[x^n]H_{1^r 0^s1} >= e_(r-1)(1/2,...,1/(n-1)).
# Union bound for repeated indices gives a simple polynomial lower bound.
def elem(m):
    if m==0:return sp.S.One
    if m==1:return H-1
    return ((H-1)**m-sp.binomial(m,2)*(q-1)*(H-1)**(m-2))/sp.factorial(m)
selected={'10000001':0,'11000001':1,'11100001':2,'11110001':3,'11111001':4,'11111101':5,
          '100001':0,'110001':1,'111001':2,'111101':3,'1001':0,'1101':1}
P=sp.S.Zero
for word,m in selected.items():
    c=sp.sympify(data[word]);assert interval(c)[0]>0
    P+=c*elem(m)
negative={'11':H,'111':H*H/2,'1111':H**3/6,'011':sp.S.One,'0101':q}
for word,bound in negative.items():
    c=sp.sympify(data[word]);assert interval(c)[1]<0
    P+=c*bound
for word,coefficient in data.items():
    if not word:continue
    lo,hi=interval(sp.sympify(coefficient))
    assert hi<0 if word in negative else lo>=0,(word,coefficient)
P=sp.expand(P)
shift=sp.Symbol('t')
record={'selected_word':selected,'negative_bound':{w:str(b)for w,b in negative.items()},'lower_polynomial':str(P),'threshold':6,'shifted_coefficient':[]}
for(power,),c in sp.Poly(sp.expand(P.subs(H,shift+6)),shift).terms():
    lo,hi=interval(c)
    record['shifted_coefficient'].append({'power':power,'coefficient':str(c),'lower_bound':str(lo),'upper_bound':str(hi)})
    print('power',power,'lower',float(lo),flush=True)
    assert lo>0,(power,c,lo,hi)
(HERE/'tail.json').write_text(json.dumps(record,indent=2)+'\n')
print('n*c_n >= P(H_(n-1)) >0 wheneverH_(n-1)>=6')
