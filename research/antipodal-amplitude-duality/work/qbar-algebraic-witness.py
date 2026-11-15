# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact character-specific dlog evaluations of the full finite source tensor."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json
import sympy as s

p=Path(__file__).resolve().parent
u,v,t=s.symbols('u v t')
w=1-u-v
q=u*w/v
D=json.loads((p/'qbar-pole-difference.json').read_text())
T=json.loads((p/'qbar-full-finite.json').read_text())
labels=T['label']
factor={k:s.sympify(d['polynomial'],locals={'u':u,'v':v}) for k,d in D['factor_registry'].items()}
P0={k:{k:F(1)} for k in factor}
P0.update({k:{f:F(c) for f,c in d.items()} for k,d in D['generator_projection'].items()})
P0['delta']={}
# The chi13 projection of Z13_j is half the anti-invariant part of A13.
chi={k:{} for k in labels}
chi['A13']={'A13':F(1)}
chi['B13']={'B13':F(1)}
for k in labels:
 if k.startswith('Z13_'):
  chi[k]={'A13':F(1,2)}
# Roots of p13=x²+(1+u)x-q. Differentiate at fixed v.
adiff=-((v*t+2*u+v-1)/(v*(2*t+u+1)))
anti={'A13':adiff/t-s.diff(q,u)/(2*q),
      'B13':adiff/(t+1)-s.diff(q+u,u)/(2*(q+u))}

def val(expr,subs):
 value=s.cancel(expr.subs(subs,simultaneous=True))
 assert value.is_Rational, value
 return F(int(value.p),int(value.q))

# Independently chosen evaluations in the five tensor slots. A scalar tensor
# test must apply linear functionals separately; no multiplication identity
# between slots is assumed.
points=[]
for i in range(5):
 ui=s.Rational(1,i+3)
 ti=s.Rational(i+2,i+4)
 vi=s.cancel(ui*(1-ui)/((ti+1)*(ti+ui)))
 points.append({u:ui,v:vi,t:ti})
mat=[]
for point in points:
 rational={k:val(s.diff(expr,u)/expr,point) for k,expr in factor.items()}
 cval={k:val(expr,point) for k,expr in anti.items()}
 mat.append({'0':{k:sum(c*rational[f] for f,c in P0[k].items()) for k in labels},
             '13':{k:sum(c*cval[f] for f,c in chi[k].items()) for k in labels}})

def evaluate(info,positions):
 result=F(0)
 functionals=[mat[i]['13' if i in positions else '0'] for i in range(5)]
 for word,c in info['symbol']:
  value=F(c)
  for i,j in enumerate(word):
   value*=functionals[i][labels[j]]
   if not value:break
  result+=value
 return result

record={'scope':'Exact slotwise character13 dlog functional on the finite bulk source',
        'normalization':'chi13=(1/|G|) sum_g chi13(g)g on logarithmic classes; other slots use the trivial-character projection',
        'evaluation':'In each slot apply partial_u at fixed v after its character projection. alpha13=t at the listed rational point.',
        'point':[{str(k):str(vv) for k,vv in point.items()} for point in points],
        'chi13_log_map':{k:{f:str(c) for f,c in row.items()} for k,row in chi.items() if row},
        'value':[]}
for count in (2,4):
 for positions in combinations(range(5),count):
  values={name:evaluate(info,positions) for name,info in T['sector'].items()}
  if any(values.values()):
   row={'chi13_slot_zero_based':list(positions),'sector':{k:str(v) for k,v in values.items()}}
   record['value'].append(row)
   print(row)
(p/'qbar-algebraic-witness.json').write_text(json.dumps(record,indent=2)+'\n')
print('nonzero tests',len(record['value']))
