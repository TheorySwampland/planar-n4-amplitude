"""Exact first-normal coefficients needed for finite pure-line defect repair."""
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
source=json.loads((HERE/'first-normal.json').read_text())
C={w:sp.sympify(c)for w,c in source['constant'].items()}
B={w:sp.sympify(c)for w,c in source['linear'].items()}
@lru_cache(None)
def h(word,n):
    if not word:return Q(int(n==0))
    if n==0:return Q(0)
    if word[0]=='0':return h(word[1:],n)/n
    return sum((h(word[1:],k)for k in range(n)),Q(0))/n
rows=[]
for n in range(13):
    coefficient=sp.expand(sum(c*sp.Rational(h(w,n+1))for w,c in C.items())+sum(c*sp.Rational(h(w,n))for w,c in B.items()))
    rows.append({'n':n,'coefficient':str(coefficient)})
(HERE/'first-normal-coefficient.json').write_text(json.dumps({'definition':'c_(n,1)=[x^n y]E4(1-x,1-y,1)','purpose':'exact finite low-degree data for pure-line defect compensation; all-order positivity is separately proved','result':rows},indent=2)+'\n')
print('Wrote exact c_(n,1) for n=0..12.')
