"""Explore finite HPL domination on the exact three-loop line restriction."""
import json
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
ns={'__file__':str(HERE.parent/'hpl-certificate/search.py')}
rules=(HERE.parent/'hpl-certificate/search.py').read_text().split('records=[]')[0]
rules=rules.replace('edges.extend(hyperedges)', "edges.extend(hyperedges)\n    if all(w in index for w in ['01','1101','11']):\n        edges.append(([('01',5),('1101',1)],'11','harmonic-bound'))")
exec(compile(rules,'<rules>','exec'),ns)
data=json.loads((HERE/'hpl.json').read_text())
out={}
for name in ['minus_E3','h3']:
    expr={w:sp.sympify(c) for w,c in data['function'][name].items() if w}
    terms={w:mp.mpf(str(c.evalf(80,subs={sp.Symbol('z'+str(k)):sp.zeta(k) for k in [2,3,5,7]}))) for w,c in expr.items()}
    result=ns['solve'](terms,True)
    out[name]=result
    print(name,{k:v for k,v in result.items() if k not in ['certificate','residual']},flush=True)
(HERE/'certificate-search.json').write_text(json.dumps(out,indent=2)+'\n')
