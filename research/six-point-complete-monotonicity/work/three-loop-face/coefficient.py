"""Exact finite diagnostic of radial face Taylor coefficients."""
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
N=24
q=sp.Symbol('z2')
source=json.loads((HERE/'radial.json').read_text())
terms={w:sp.Poly(sp.sympify(c),q) for w,c in source['function']['minus_E3'].items() if '1' in w and '2' in w}

@lru_cache(None)
def coeff(w):
    out=[[Q(0) for j in range(N+1-i)] for i in range(N+1)]
    if not w:
        out[0][0]=Q(1);return out
    previous=coeff(w[1:])
    for degree in range(1,N+1):
        for i in range(degree+1):
            j=degree-i
            if w[0]=='0':
                out[i][j]=previous[i][j]/degree
            elif w[0]=='1':
                out[i][j]=sum((previous[k][j] for k in range(i)),Q(0))/degree
            else:
                out[i][j]=sum((previous[i][k] for k in range(j)),Q(0))/degree
    return out

bad=[];records=[]
for degree in range(2,N+1):
    for i in range(1,degree):
        j=degree-i
        p=sp.Poly(0,q)
        for w,c in terms.items():
            p+=c*sp.Rational(coeff(w)[i][j])
        expr=p.as_expr();lo,hi=interval(expr)
        row={'i':i,'j':j,'coefficient':str(expr),'lower_bound_decimal':float(lo),'upper_bound_decimal':float(hi)}
        if hi<0:bad.append(row)
        records.append(row)
print('checked',len(records),'negative',bad[:10])
print('first',records[:12])
(HERE/'coefficient-diagnostic.json').write_text(json.dumps({'max_total_degree':N,'negative':bad,'coefficient':records},indent=2)+'\n')
