"""Exact 20-case positive-index core complementing the uniform tail proofs."""
import hashlib,importlib.util,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'amplitude-kernel/effective_series.py'
spec=importlib.util.spec_from_file_location('effective_source',SOURCE)
source=importlib.util.module_from_spec(spec);spec.loader.exec_module(source)
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval,ZBOUNDS
q=sp.Symbol('z2');rows=[]
for i in range(1,5):
    for j in range(i,5):
        for k in range(j,5):
            triple=source.coefficient(i,j,k)
            expr=sp.expand(sp.Rational(triple[0])*2*q*q/5+sp.Rational(triple[1])*q+sp.Rational(triple[2]))
            lo,hi=interval(expr)
            assert lo>0,(i,j,k,triple,lo,hi)
            row={'index':[i,j,k],'exact_triple':{name:str(v)for name,v in zip(['zeta4','zeta2','one'],triple)},'polynomial':str(expr),'lower_bound':str(lo),'upper_bound':str(hi)}
            rows.append(row)
            print(row['index'],'lower',float(lo),flush=True)
assert len(rows)==20
(HERE/'positive-initial.json').write_text(json.dumps({'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'region':'1<=i<=j<=k<=4, exactly20triples left by the positive-index uniform proofs','zeta2_bounds':[str(v)for v in ZBOUNDS[q]],'result':rows},indent=2)+'\n')
