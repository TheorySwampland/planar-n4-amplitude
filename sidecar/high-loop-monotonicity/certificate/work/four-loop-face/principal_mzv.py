"""Exact MZV endpoint table through weight six from shuffle, stuffle and duality."""
from collections import defaultdict
from functools import lru_cache
import sympy as s
q,z3,z5=s.symbols('z2 z3 z5')
@lru_cache(None)
def compositions(n):
 if n==0:return ((),)
 return tuple((a,)+b for a in range(1,n+1)for b in compositions(n-a))
@lru_cache(None)
def stuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 out=defaultdict(int)
 for t,c in stuffle(a[1:],b).items():out[(a[0],)+t]+=c
 for t,c in stuffle(a,b[1:]).items():out[(b[0],)+t]+=c
 for t,c in stuffle(a[1:],b[1:]).items():out[(a[0]+b[0],)+t]+=c
 return dict(out)
@lru_cache(None)
def shuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 out=defaultdict(int)
 for t,c in shuffle(a[1:],b).items():out[a[0]+t]+=c
 for t,c in shuffle(a,b[1:]).items():out[b[0]+t]+=c
 return dict(out)
def word(a):return ''.join('0'*(k-1)+'1'for k in a)
def comp(w):return tuple(len(v)+1 for v in w[:-1].split('1'))
known={():s.S.One}
for weight in range(2,7):
 inds=[a for a in compositions(weight)if a[0]>=2];symbols={a:s.Symbol('Z'+'_'.join(map(str,a)))for a in inds};equations=[]
 val=lambda a:known[a]if a in known else symbols[a]
 for a in inds:
  dual=comp(word(a)[::-1].translate(str.maketrans('01','10')))
  equations.append(val(a)-val(dual))
 for n in range(2,weight-1):
  for a in compositions(n):
   if a[0]<2:continue
   for b in compositions(weight-n):
    if b[0]<2:continue
    product=known[a]*known[b]
    equations.append(sum(c*val(t)for t,c in stuffle(a,b).items())-product)
    equations.append(sum(c*val(comp(t))for t,c in shuffle(word(a),word(b)).items())-product)
 for a in compositions(weight-1):
  if a[0]<2:continue
  combined=defaultdict(int)
  for t,c in stuffle((1,),a).items():combined[t]+=c
  for t,c in shuffle('1',word(a)).items():combined[comp(t)]-=c
  equations.append(sum(c*val(t)for t,c in combined.items()if c))
 base={2:q,3:z3,4:2*q*q/5,5:z5,6:8*q**3/35}[weight]
 equations.append(symbols[(weight,)]-base)
 sol=s.solve(equations,list(symbols.values()),dict=True)[0]
 assert len(sol)==len(inds),(weight,len(sol),len(inds))
 for a,v in symbols.items():known[a]=s.expand(sol[v])
if __name__ == '__main__':
 print(known)
