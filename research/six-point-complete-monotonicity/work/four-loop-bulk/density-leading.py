"""Highest joint logarithmic sector of the actual single-channel density."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-scan/system-exact.json'
data=json.loads(SOURCE.read_text());dimension=data['dimension'];offset=data['offset']
combinations=[{'u':-1,'yu':-1},{'v':-1,'yv':-1},
 {'w':1,'1-w':1,'yu':-1,'yv':-1,'yw':1}]
operators=[]
for combination in combinations:
 rows=defaultdict(lambda:defaultdict(Q))
 for letter,factor in combination.items():
  for target,parent,c in data['matrix'][letter]:rows[target][parent]+=factor*Q(c)
 operators.append({target:{parent:c for parent,c in row.items()if c}for target,row in rows.items()})
state={offset[1]+2:{(0,0,0):Q(1)}}
for weight in range(2,9):
 degree=weight-1
 for target in range(offset[weight],offset[weight]+dimension[weight]):
  poly=defaultdict(Q)
  for direction,operator in enumerate(operators):
   for parent,factor in operator.get(target,{}).items():
    for powers,c in state.get(parent,{}).items():
     shifted=list(powers);shifted[direction]+=1
     poly[tuple(shifted)]+=factor*c/degree
  state[target]={powers:c for powers,c in poly.items()if c}
result=defaultdict(Q)
for target,c in data['amplitude']['4']:
 for powers,value in state[target].items():result[powers]+=Q(c)*value
result={powers:c for powers,c in result.items()if c}
mixed={powers:c for powers,c in result.items()if powers[0]>0 and powers[1]>0}
assert mixed.get((1,1,5))==Q(13,640)
rows=lambda p:[{'power_h_k_L':list(k),'coefficient':str(v)}for k,v in sorted(p.items(),reverse=True)]
report={'definition':'Highest total-log degree-seven sector of -Disc_w E4/(2*pi*i), u,v->0,w=1-1/r->-infinity',
 'variables':{'h':'-log(u)','k':'-log(v)','L':'-log(r)'},
 'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'operators':combinations,'initial_cut_state':'G[1,3]=-log(w), density +1',
 'full_polynomial':rows(result),'mixed_polynomial':rows(mixed),
 'mixed_h_k_L5':'13/640',
 'method':'Finite exact rational residue propagation only; no amplitude or density sampling.'}
(HERE/'density-leading.json').write_text(json.dumps(report,indent=2)+'\n')
print('Full terms',len(result),'mixed terms',len(mixed))
print(json.dumps(rows(mixed),indent=2))
