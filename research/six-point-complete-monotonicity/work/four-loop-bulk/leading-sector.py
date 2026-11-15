"""Extract homogeneous origin-log sectors from exact residue matrices.

This is finite symbolic algebra, not a coefficient scan or a bulk sign proof.
"""
from collections import defaultdict
from fractions import Fraction as Q
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-scan/system-exact.json'
data=json.loads(SOURCE.read_text());dim=data['dimension'];offset=data['offset']
edges=[defaultdict(list)for _ in range(3)]
for axis,(ordinary,parity)in enumerate(zip(['u','v','w'],['yu','yv','yw'])):
 merged=defaultdict(Q)
 for name in [ordinary,parity]:
  for target,parent,coefficient in data['matrix'][name]:merged[target,parent]+=Q(coefficient)
 for (target,parent),coefficient in merged.items():
  if coefficient:edges[axis][target].append((parent,coefficient))

def sector(start,seed):
 polynomials={offset[start]+index:{(0,0,0):Q(value)}for index,value in enumerate(seed)if value}
 for weight in range(start+1,9):
  degree=weight-start
  for target in range(offset[weight],offset[weight]+dim[weight]):
   poly=defaultdict(Q)
   for axis in range(3):
    for parent,coefficient in edges[axis][target]:
     for powers,value in polynomials.get(parent,{}).items():
      shifted=list(powers);shifted[axis]+=1
      poly[tuple(shifted)]+=coefficient*value/degree
   polynomials[target]={powers:value for powers,value in poly.items()if value}
 amplitude=defaultdict(Q)
 for target,coefficient in data['amplitude']['4']:
  for powers,value in polynomials[target].items():amplitude[powers]+=Q(coefficient)*value
 return {powers:value for powers,value in amplitude.items()if value}

top=sector(0,[1]);zeta2=sector(2,[2,-1,2,-1,2,-1])
def multiply(left,right):
 out=defaultdict(Q)
 for a,c in left.items():
  for b,d in right.items():out[tuple(x+y for x,y in zip(a,b))]+=c*d
 return dict(out)
S2={(2,0,0):Q(1),(0,2,0):Q(1),(0,0,2):Q(1)}
P2={(1,1,0):Q(1),(1,0,1):Q(1),(0,1,1):Q(1)}
square=multiply(S2,S2)
expected_top={p:c/6144 for p,c in multiply(square,square).items()}
quadratic={p:3*c for p,c in S2.items()}
quadratic.update({p:2*c for p,c in P2.items()})
expected_zeta2={p:c/256 for p,c in multiply(square,quadratic).items()}
assert top==expected_top and zeta2==expected_zeta2
def rows(poly):return [{'log_power':list(powers),'coefficient':str(value)}for powers,value in sorted(poly.items(),reverse=True)]
report={'scope':'Exact degree-eight and zeta2 degree-six homogeneous origin-log sectors of the physical E4. No estimate for the omitted full-amplitude coefficient remainder.',
 'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'normalization':'amplitude[4] in system-exact.json, already euvw[4]/16',
 'origin_residue':['M_u+M_yu','M_v+M_yv','M_w+M_yw'],
 'factorization_degree8':'(log(u)^2+log(v)^2+log(w)^2)^4/6144',
 'factorization_zeta2_degree6':'zeta2*S2^2*(3*S2+2*P2)/256, S2=sum log(ui)^2, P2=sum_(i<j) log(ui)*log(uj)',
 'log_degree8':rows(top),'zeta2_log_degree6':rows(zeta2),
 'seed_weight2_origin_constant':['2*zeta2','-zeta2','2*zeta2','-zeta2','2*zeta2','-zeta2'],
 'degree7':'Zero: all supplied weight-one functions are -log(u_i), with no origin constant.'}
(HERE/'leading-sector.json').write_text(json.dumps(report,indent=2)+'\n')
print('Exact origin sectors:',len(top),'degree-eight monomials,',len(zeta2),
      'zeta2 degree-six monomials; both factorizations passed.')
