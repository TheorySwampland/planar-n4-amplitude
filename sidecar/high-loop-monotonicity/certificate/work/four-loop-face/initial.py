"""Low-order analytic challenges to the four-loop face mixed signs."""
from fractions import Fraction as Q
from functools import lru_cache
import json
import sys
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
source=json.loads((HERE/'radial.json').read_text())['function']['E4']
terms={w:sp.sympify(c)for w,c in source.items()if'1'in w and'2'in w}

@lru_cache(None)
def coefficient(w,i,j):
    if not w:return Q(int(i==j==0))
    if i+j==0:return Q(0)
    if w[0]=='0':return coefficient(w[1:],i,j)/(i+j)
    if w[0]=='1':return sum((coefficient(w[1:],k,j)for k in range(i)),Q(0))/(i+j)
    return sum((coefficient(w[1:],i,k)for k in range(j)),Q(0))/(i+j)

records=[]
for i,j in [(1,1),(1,2),(1,3),(2,2)]:
    c=sp.expand(sum(c*sp.Rational(coefficient(w,i,j))for w,c in terms.items()))
    numerical=c.subs({sp.Symbol('z'+str(n)):sp.zeta(n)for n in range(2,9)}).evalf(60)
    lo,hi=interval(c)
    assert lo>0,(i,j,c,lo,hi)
    record={'i':i,'j':j,'exact':str(c),'value':str(numerical),'lower_bound':str(lo),'upper_bound':str(hi),'certified_sign':'positive'}
    records.append(record);print(record)
(HERE/'initial.json').write_text(json.dumps({'scope':'Four named low-order derivative challenges, not a positivity scan','result':records},indent=2)+'\n')
