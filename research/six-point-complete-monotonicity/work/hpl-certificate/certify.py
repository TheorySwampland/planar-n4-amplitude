"""Convert discovered LPs to exact symbolic domination certificates."""
import ast
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import qr
import sympy as sp

from common import HERE, SOURCE, Z, ZBOUNDS as zbounds, interval, parse_data

rows=json.loads((HERE/'search.json').read_text())
parsed=parse_data()


def expression(expr):
    return str(sp.factor(expr))


out=[]
for row in rows:
    label=tuple(row['label'])
    terms={w:sp.expand(c) for w,c in parsed[label].items() if c!=0}
    cert=row['certificate']
    words=sorted(set(terms)|{w for edge in cert for w,c in edge['input']}|{e['output'] for e in cert})
    wi={w:i for i,w in enumerate(words)}
    mat=sp.zeros(len(words),len(cert))
    for j,e in enumerate(cert):
        for w,c in e['input']:
            mat[wi[w],j]+=sp.Rational(Fraction(c).limit_denominator(100))
        mat[wi[e['output']],j]-=1
    rhs=sp.Matrix([terms.get(w,0) for w in words])
    if cert:
        numeric=np.array(mat,dtype=float)
        numeric_rhs=np.array([float(c.subs({z:sum(zbounds[z])/2 for z in Z})) for c in rhs])
        numeric_x=np.array([e['amount'] for e in cert])
        residual=numeric_rhs-numeric@numeric_x
        active=np.flatnonzero(np.abs(residual)<1e-7)
        _,r,pivot=qr(numeric[active].T,pivoting=True,mode='economic')
        selected=active[pivot[:len(cert)]]
        assert len(selected)==len(cert)
        basis=mat[list(selected),:]
        exact_x=basis.inv()*rhs[list(selected),:]
        exact_x=exact_x.applyfunc(sp.expand)
        exact_residual=(rhs-mat*exact_x).applyfunc(sp.expand)
    else:
        exact_x=[]
        exact_residual=rhs
    failures=[]
    for kind,exprs in [('allocation',exact_x),('residual',exact_residual)]:
        for i,c in enumerate(exprs):
            l,h=interval(c)
            if l<0:
                failures.append((kind,i,str(c),float(l),float(h)))
    record={'label':list(label),'certified':not failures,'allocation_count':len(cert),'nonzero_residual_count':sum(c!=0 for c in exact_residual),'failures':failures}
    record['certificate']=[{**{k:v for k,v in e.items() if k not in ['amount','input']},'input':[[w,str(Fraction(v).limit_denominator(100))] for w,v in e['input']],'amount':expression(c)} for e,c in zip(cert,exact_x)]
    record['residual']={w:expression(c) for w,c in zip(words,exact_residual) if c!=0}
    out.append(record)
    print({k:v for k,v in record.items() if k not in ['certificate','residual']},flush=True)
(HERE/'certificate.json').write_text(json.dumps({'zeta_bound_method':'10000-term rational lower sums at 30 decimals plus integral-test tail','zeta_bounds':{str(z):[str(l),str(h)] for z,(l,h) in zbounds.items()},'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'result':out},indent=2)+'\n')
