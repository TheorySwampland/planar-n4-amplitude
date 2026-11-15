"""Search a finite product-HPL certificate for the all-normal principal part."""
from collections import defaultdict
import json,itertools
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import dominates
q=sp.Symbol('z2');s=sp.Symbol('z3');r=2*q*q/5
val=lambda c:float(sp.sympify(c).subs({q:sp.zeta(2),s:sp.zeta(3)}))
source=json.loads((HERE/'top-normal-tensor.json').read_text())['term']
terms={(row['x'],row['y']):sp.sympify(row['coefficient'])for row in source}
words={w for pair in terms for w in pair}|{'1','11','111','1111','001','011','101'}
M={'01':q,'001':s,'011':s,'0001':r,'0011':r/4,'0101':3*r/4,'0111':r}
uni=[]
for a,b in itertools.permutations(words,2):
 if dominates(a,b):uni.append(({a:1,b:-1},'dominance'))
for target in words:
 for cut in range(1,len(target)):
  prefix,tail=target[:cut],target[cut:]
  if tail in M and prefix.endswith('1'):uni.append(({prefix:M[tail],target:-1},'tail'))
for d in range(2,5):
 a='1'*(d-1)+'01';b='0'+'1'*d
 if a in words and b in words:uni.append(({a:1,b:-d},'last-zero'))
uni.extend([({'001':5,'101':1,'011':-3},'three-term'),({'111':1,'1':(q+1)/2,'11':-1},'harmonic-square'),({'1101':1,'1':2*s,'11':-q},'tail-complement')])
words.update(w for row,rule in uni for w in row)
nodes=sorted(itertools.product(words,repeat=2));index={p:i for i,p in enumerate(nodes)}
edges=[]
for other in words:
 for side in [0,1]:
  for row,rule in uni:
   edges.append(({(w,other)if side==0 else(other,w):c for w,c in row.items()},rule))
edges.append(({('111','1'):1,('1','111'):1,('1','1'):q,('11','11'):-1},'two-color-variance'))
A=lil_matrix((len(nodes),len(edges)))
for j,(row,rule)in enumerate(edges):
 for p,c in row.items():A[index[p],j]=val(c)
b=np.array([val(terms.get(p,0))for p in nodes])
result=linprog(np.ones(len(edges)),A_ub=A.tocsr(),b_ub=b,bounds=(0,None),method='highs')
report={'success':result.success,'message':result.message,'nodes':len(nodes),'edges':len(edges)}
if result.success:report['certificate']=[{'rule':rule,'terms':[{'x':x,'y':y,'coefficient':str(c)}for(x,y),c in row.items()],'amount':float(v)}for(row,rule),v in zip(edges,result.x)if v>1e-10]
(HERE/'top-search.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items()if k!='certificate'})
