"""Exact small-weight shuffle ranks and supplied lower-basis identities.

This does not construct a weight-six differential ansatz or solve its equations.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import hashlib,itertools,json,re
import sympy as sp
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-scan/system-exact.json'
data=json.loads(SOURCE.read_text())
z2,z3,z5=sp.symbols('z2 z3 z5')
period=(z2,z3,z5)
incoming=defaultdict(list)
for letter,rows in data['matrix'].items():
 for target,parent,c in rows:
  incoming[target].append((letter,parent,Q(c)))

def add(*args):
 out=defaultdict(Q)
 for scale,vec in args:
  for key,c in vec.items():out[key]+=scale*c
 return {key:c for key,c in out.items()if c}

def scale(a,vec):return {k:a*c for k,c in vec.items()if a*c}

@lru_cache(None)
def shuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 out=defaultdict(int)
 for tail,c in shuffle(a[1:],b).items():out[(a[0],)+tail]+=c
 for tail,c in shuffle(a,b[1:]).items():out[(b[0],)+tail]+=c
 return dict(out)

def multiply(a,b):
 out=defaultdict(Q)
 for (worda,pa),ca in a.items():
  for (wordb,pb),cb in b.items():
   power=tuple(i+j for i,j in zip(pa,pb))
   for word,m in shuffle(worda,wordb).items():out[(word,power)]+=ca*cb*m
 return {key:c for key,c in out.items()if c}

def product(*vectors):
 out={((),(0,0,0)):Q(1)}
 for vec in vectors:out=multiply(out,vec)
 return out

@lru_cache(None)
def signature(index):
 boundary=data['boundary'][index]['exact']
 expr=sp.sympify(re.sub(r'Z\[(\d+)\]',r'z\1',boundary)).subs(sp.Symbol('z4'),sp.Rational(2,5)*z2**2)
 out=defaultdict(Q)
 for powers,c in sp.Poly(expr,*period).terms():
  if c:out[((),powers)]+=Q(c)
 for letter,parent,c in incoming[index]:
  for (word,powers),v in signature(parent).items():out[((letter,)+word,powers)]+=c*v
 return {key:c for key,c in out.items()if c}

def G(weight,index):return signature(data['offset'][weight]+index-1)
logs=[G(1,i)for i in range(1,4)]
D=[G(2,i)for i in (2,4,6)]
Z2={((),(1,0,0)):Q(1)};Z3={((),(0,1,0)):Q(1)}
phi=G(3,13)

def rank(candidates,symbol_only=False):
 pivots={};dependent=[];independent=[]
 for name,original in candidates:
  vec={k:v for k,v in original.items()if not symbol_only or k[1]==(0,0,0)}
  relation={name:Q(1)}
  while vec:
   key=min(vec)
   if key not in pivots:
    lead=vec[key]
    vec=scale(1/lead,vec);relation={k:v/lead for k,v in relation.items()}
    pivots[key]=(vec,relation);independent.append(name);break
   other,other_relation=pivots[key];lead=vec[key]
   vec=add((1,vec),(-lead,other))
   for k,v in other_relation.items():relation[k]=relation.get(k,Q(0))-lead*v
   relation={k:v for k,v in relation.items()if v}
  else:dependent.append({k:str(v)for k,v in relation.items()})
 return {'rank':len(pivots),'count':len(candidates),'independent':independent,'relation':dependent}

def power_products(degree):
 return [(f'ell{a+1}'+''.join(f'*ell{j+1}'for j in rest),product(*(logs[j]for j in (a,)+rest)))
         for indices in itertools.combinations_with_replacement(range(3),degree)
         for a,rest in [(indices[0],indices[1:])]]

identities=[]
for a in range(3):
 b=(a+1)%3;c=(a+2)%3
 difference=add((1,logs[b]),(-1,logs[c]))
 g2=add((2,Z2),(Q(1,2),product(logs[a],logs[a])),(Q(1,2),product(difference,difference)))
 assert G(2,2*a+1)==g2
 identities.append({'left':f'G[2,{2*a+1}]','right':f'2*zeta2+(ell{a+1}^2+(ell{b+1}-ell{c+1})^2)/2'})
 g3=add((2,product(Z2,logs[a])),(Q(1,6),product(logs[a],logs[a],logs[a])),(Q(1,2),product(logs[a],difference,difference)))
 assert G(3,4*a+1)==g3
 identities.append({'left':f'G[3,{4*a+1}]','right':f'2*zeta2*ell{a+1}+ell{a+1}^3/6+ell{a+1}*(ell{b+1}-ell{c+1})^2/2'})
 g32=product(D[a],add((1,logs[c]),(-1,logs[b])))
 assert G(3,4*a+2)==g32
 identities.append({'left':f'G[3,{4*a+2}]','right':f'(ell{c+1}-ell{b+1})*G[2,{2*a+2}]'})

even2=[(f'G[2,{i}]',G(2,i))for i in(2,4,6)]+power_products(2)+[('zeta2',Z2)]
even3=[(f'G[3,{i}]',G(3,i))for i in(3,4,7,8,11,12)]
even3 += [(f'ell{a+1}*G[2,{2*b+2}]',product(logs[a],D[b]))for a in range(3)for b in range(3)]
even3 += power_products(3)+[(f'zeta2*ell{a+1}',product(Z2,logs[a]))for a in range(3)]+[('zeta3',Z3)]
odd4_product=[(f'ell{a+1}*G[3,13]',product(logs[a],phi))for a in range(3)]
odd4=odd4_product+[(f'G[4,{i}]',G(4,i))for i in(26,27)]
odd5_product=[(f'ell{a+1}*G[4,{i}]',product(logs[a],G(4,i)))for a in range(3)for i in(26,27)]
odd5_product += [(f'({name})*G[3,13]',product(vec,phi))for name,vec in even2]
odd5=odd5_product+[(f'G[5,{i}]',G(5,i))for i in range(49,55)]
result={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'signature_convention':'Exact recursively integrated coproduct word and boundary period monomial; product is the Chen shuffle. Equal signatures prove equality of supplied functions. Ranks labelled symbol omit all positive period powers.',
 'identity':identities,'even2':rank(even2),'even2_symbol':rank(even2,True),
 'even3':rank(even3),'even3_symbol':rank(even3,True),
 'odd4_product':rank(odd4_product),'odd4_combined':rank(odd4),'odd4_symbol':rank(odd4,True),
 'odd5_product':rank(odd5_product),'odd5_combined':rank(odd5),'odd5_symbol':rank(odd5,True)}
(HERE/'product-low.json').write_text(json.dumps(result,indent=2)+'\n')
for key,value in result.items():
 if isinstance(value,dict)and'rank'in value:print(key,value['rank'],value['count'],'relations',len(value['relation']),flush=True)
