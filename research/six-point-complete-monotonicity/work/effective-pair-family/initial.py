"""Exact finite initial cases forced by the four zero-pair tail bounds."""
from fractions import Fraction as F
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
q=sp.Symbol('z2')
rows=[]
for j in range(1,5):
    for k in range(j,5):
        triple=source.coefficient(0,j,k)
        expression=sp.expand(sp.Rational(triple[0])*2*q*q/5+sp.Rational(triple[1])*q+sp.Rational(triple[2]))
        lo,hi=interval(expression)
        assert lo>0,(j,k,triple,lo,hi)
        row={'index':[0,j,k],'exact_triple':{name:str(v)for name,v in zip(['zeta4','zeta2','one'],triple)},'polynomial':str(expression),'lower_bound':str(lo),'upper_bound':str(hi)}
        rows.append(row)
        print(row['index'],row['exact_triple'],'lower',float(lo),flush=True)
(HERE/'initial.json').write_text(json.dumps({'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'region':'0,j,k with1<=j<=k<=4, exactly the finite complement of the four k>=5 bounds','zeta2_bounds':[str(v)for v in ZBOUNDS[q]],'result':rows},indent=2)+'\n')
