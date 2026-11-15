"""Explore positive lower-loop face products as a signed-word certificate cone."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import sympy as sp
HERE=Path(__file__).resolve().parent
raw3=json.loads((HERE.parent/'three-loop-face/radial.json').read_text())['function']
raw4=json.loads((HERE/'radial.json').read_text())['function']['E4']
q=sp.Symbol('z2')
subs={sp.Symbol('z'+str(k)):sp.zeta(k)for k in [2,3,5,7]}

def clean(d):return {w:c for w,v in d.items()if(c:=sp.expand(v))!=0}

def parse(d):return {w:sp.sympify(c)for w,c in d.items()if w}

@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    d=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():d[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():d[b[0]+w]+=c
    return dict(d)

def product(a,b):
    d=defaultdict(lambda:sp.S.Zero)
    for u,c in a.items():
        for v,e in b.items():
            for w,m in shuffle(u,v).items():d[w]+=c*e*m
    return clean(d)

def scale(c,a):return {w:sp.expand(c*v)for w,v in a.items()}

f1=parse(raw3['minus_E1']);f2=parse(raw3['E2']);f3=parse(raw3['minus_E3'])
f1sq=product(f1,f1)
functions={'f1_f3':product(f1,f3),'f2_squared':product(f2,f2),'f1_squared_f2':product(f1sq,f2),
           'f1_fourth':product(f1sq,f1sq),'z2_f1_f2':scale(q,product(f1,f2)),
           'z2_f3':scale(q,f3),'z2_squared_f2':scale(q*q,f2),'z2_squared_f1_squared':scale(q*q,f1sq)}
functions={name:{w:c for w,c in d.items()if'1'in w and'2'in w}for name,d in functions.items()}
target={w:sp.sympify(c)for w,c in raw4.items()if'1'in w and'2'in w}
words=sorted(set(target)|set().union(*(set(d)for d in functions.values())))
num=lambda c:float(sp.sympify(c).subs(subs).evalf(40))
A=np.array([[num(d.get(w,0))for d in functions.values()]for w in words])
b=np.array([num(target.get(w,0))for w in words])
r=linprog(np.ones(len(functions)),A_ub=A,b_ub=b,bounds=(0,None),method='highs')
report={'scope':'Mixed radial-word coefficients only; each generator is coefficientwise positive by the completed lower-loop face theorem after removing its constant','generator':{name:{w:str(c)for w,c in d.items()}for name,d in functions.items()},'direct_word_positive_feasible':bool(r.success),'message':r.message,'word_count':len(words)}
if r.success:report['allocation']={name:float(x)for name,x in zip(functions,r.x)if x>1e-10}
(HERE/'lower-loop-product.json').write_text(json.dumps(report,indent=2)+'\n')
print({'word_count':len(words),'generator_count':len(functions),'direct_word_positive_feasible':bool(r.success),'message':r.message},flush=True)
