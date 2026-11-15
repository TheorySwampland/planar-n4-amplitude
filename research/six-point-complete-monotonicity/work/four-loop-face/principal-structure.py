"""Exact harmonic regularization of the four-loop principal tensor core."""
from collections import defaultdict
from functools import lru_cache
import hashlib,json
import sys
from pathlib import Path
import sympy as sp
from principal_mzv import known as mzv
HERE=Path(__file__).resolve().parent
SOURCE=HERE/'normal-family-principal-tensor.json'
rows=json.loads(SOURCE.read_text())['term']
h,k=sp.symbols('h k')

@lru_cache(None)
def stuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 out=defaultdict(int)
 for tail,c in stuffle(a[1:],b).items():out[(a[0],)+tail]+=c
 for tail,c in stuffle(a,b[1:]).items():out[(b[0],)+tail]+=c
 for tail,c in stuffle(a[1:],b[1:]).items():out[(a[0]+b[0],)+tail]+=c
 return dict(out)

@lru_cache(None)
def regularize(indices):
 """Return dict (H1power, convergent indices)-> rational coefficient."""
 if not indices:return {(0,()):sp.S.One}
 if indices==(1,):return {(1,()):sp.S.One}
 if indices[0]>1:return {(0,indices):sp.S.One}
 out=defaultdict(lambda:sp.S.Zero)
 rest=indices[1:];product=stuffle((1,),rest);factor=product[indices]
 for (power,tail),c in regularize(rest).items():out[(power+1,tail)]+=c/factor
 for other,m in product.items():
  if other==indices:continue
  for key,c in regularize(other).items():out[key]-=sp.Rational(m,factor)*c
 return {key:c for key,v in out.items()if(c:=sp.expand(v))!=0}

def composition(word):return tuple(len(z)+1 for z in word[:-1].split('1'))
def expression(word,var,tag):
 comp=composition(word);assert comp[0]==1
 return sum(c*var**p*(sp.Symbol(tag+'_'.join(map(str,t)))if t else 1)for(p,t),c in regularize(comp[1:]).items())
core=sp.S.Zero;remainder=[]
for row in rows:
 if row['x'].startswith('1')and row['y'].startswith('1'):
  core+=sp.sympify(row['coefficient'])*expression(row['x'],h,'a')*expression(row['y'],k,'b')
 else:remainder.append(row)
core=sp.Poly(sp.expand(core),h,k)
record={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'interpretation':'h=H_(i-1),k=H_(j-1); a_indices,b_indices are convergent finite strict sums; normalized coefficient i*j','core':[{'h_power':p,'k_power':q,'coefficient':str(sp.factor(c))}for(p,q),c in core.terms()],'leading_zero_term':remainder}
endpoint=sp.S.Zero
for (p,qpower),c in core.terms():
 substitutions={}
 for symbol in c.free_symbols:
  label=str(symbol)
  if label.startswith(('a','b')):
   substitutions[symbol]=mzv[tuple(map(int,label[1:].split('_')))]
 endpoint+=sp.expand(c.subs(substitutions))*h**p*k**qpower
qz=sp.Symbol('z2');a2=sp.Symbol('a2');b2=sp.Symbol('b2')
delta=2*qz-a2-b2
high6=h*k*(h*h+k*k)**2/128
high4=5*delta*(h**4+4*h*h*k*k+k**4)/128+h*k*(a2+b2-qz)*(h*h+k*k)/8+h*k*(a2-b2)*(h*h-k*k)/64
assert sp.expand(sum(c*h**p*k**r for (p,r),c in core.terms() if p+r==6)-high6)==0
assert sp.expand(sum(c*h**p*k**r for (p,r),c in core.terms() if p+r==4)-high4)==0
assert all(p+r!=5 for (p,r),c in core.terms())
record['positive_degree6']=str(high6)
record['positive_degree4_correlated']=str(high4)
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
formal_lo,formal_hi=interval(sp.expand(endpoint.subs({h:1,k:1})))
assert formal_hi<0
record['endpoint_formal_interval']=[str(formal_lo),str(formal_hi)]
record['endpoint_polynomial']=str(sp.expand(endpoint))
record['endpoint_at_formal_h_k_1']=str(sp.expand(endpoint.subs({h:1,k:1})))
record['endpoint_scope']='Formal replacement of every convergent finite harmonic sum by its MZV limit. h=k=1 with those endpoints is not a physical finite-index configuration.'
(HERE/'principal-structure.json').write_text(json.dumps(record,indent=2)+'\n')
for (p,q),c in core.terms():
 if p+q>=3:print((p,q),sp.factor(c))
