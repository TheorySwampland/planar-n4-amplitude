"""Test a new Hausdorff-moment hypothesis using existing coefficient balls.

No amplitude or coefficient recurrence is run. All finite-difference
enclosures use exact rational arithmetic on the retained printed balls.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import hashlib,json,re
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-bulk-line/certificate-coefficient.jsonl'
NMAX=KMAX=32
coefficients={}
with SOURCE.open()as stream:
 for line in stream:
  row=json.loads(line);n=row['n']
  if n>NMAX+KMAX:break
  match=re.fullmatch(r'\[([^\[\]]+) \+/- ([^\[\]]+)\]',row['ball'])
  assert match,row['ball']
  midpoint,radius=map(Q,match.groups())
  assert radius>=0
  coefficients[n]=(midpoint-radius,midpoint+radius)
assert set(coefficients)==set(range(1,NMAX+KMAX+1))
result=[];counts={'positive':0,'negative':0,'uncertain':0}
for n in range(1,NMAX+1):
 for order in range(1,KMAX+1):
  low=high=Q(0)
  for j in range(order+1):
   factor=(-1)**j*comb(order,j);lo,hi=coefficients[n+j]
   if factor>=0:low+=factor*lo;high+=factor*hi
   else:low+=factor*hi;high+=factor*lo
  sign='positive'if low>0 else'negative'if high<0 else'uncertain'
  counts[sign]+=1
  result.append({'n':n,'order':order,'lower':str(low),'upper':str(high),'sign':sign})
negative=[row for row in result if row['sign']=='negative']
first=min(negative,key=lambda row:(row['order'],row['n']))if negative else None
report={'hypothesis':'c_(1,1,n)=integral_0^1 r^(n-1) W_11(r)dr with nonnegative W_11',
 'difference':'sum_(j=0)^order (-1)^j binom(order,j)c_(1,1,n+j)',
 'source':str(SOURCE.relative_to(HERE.parent)),
 'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
 'normalization':'Retained n is directly c_(1,1,n), not the derivative coefficient n*c_(1,1,n).',
 'tested_n':[1,NMAX],'tested_order':[1,KMAX],
 'source_indices_used':[1,NMAX+KMAX],'count':counts,
 'first_negative_by_order_then_n':first,'finite_difference':result,
 'method':'Exact Fraction arithmetic on existing rigorous printed midpoint-radius balls; no coefficient engine, precision rerun, or added amplitude sample.'}
(HERE/'density-test.json').write_text(json.dumps(report,indent=2)+'\n')
print(counts)
if first:
 print('First negative by order,n:',first['order'],first['n'])
 print('Exact interval:',first['lower'],first['upper'])
 print('Approximate interval:',float(Q(first['lower'])),float(Q(first['upper'])))
