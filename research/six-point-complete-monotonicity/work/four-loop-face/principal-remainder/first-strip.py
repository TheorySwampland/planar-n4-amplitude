"""Exact first-tangential strip of the unsymmetrized principal remainder."""
from collections import defaultdict
from functools import lru_cache
import json,sys
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
FACE=HERE.parent
sys.path.insert(0,str(FACE))
from principal_mzv import known as mzv,comp
normal=json.loads((FACE/'first-normal.json').read_text())
C={w:sp.sympify(c,rational=True)for w,c in normal['constant'].items()}
B={w:sp.sympify(c,rational=True)for w,c in normal['linear'].items()}
P=defaultdict(lambda:sp.S.Zero)
for row in json.loads((FACE/'normal-family-principal-tensor.json').read_text())['term']:
 if row['x'].count('1')==1:P[row['y']]+=sp.sympify(row['coefficient'])
D=defaultdict(lambda:sp.S.Zero)
for d,sign in [(B,1),(P,-1)]:
 for w,c in d.items():D[w]+=sign*c
D={w:c for w,v in D.items()if(c:=sp.expand(v))!=0}
leading=defaultdict(lambda:sp.S.Zero)
for d in [C,D]:
 for w,c in d.items():leading[w]+=c
leading={w:c for w,v in leading.items()if(c:=sp.expand(v))!=0}

@lru_cache(None)
def shuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 d=defaultdict(int)
 for w,c in shuffle(a[1:],b).items():d[a[0]+w]+=c
 for w,c in shuffle(a,b[1:]).items():d[b[0]+w]+=c
 return dict(d)
@lru_cache(None)
def regularize(word):
 if not word:return {(0,''):sp.S.One}
 if word[0]=='0':return {(0,word):sp.S.One}
 if set(word)=={'1'}:return {(len(word),''):1/sp.factorial(len(word))}
 sh=shuffle('1',word[1:]);factor=sh[word];out=defaultdict(lambda:sp.S.Zero)
 for (p,w),c in regularize(word[1:]).items():out[p+1,w]+=c/factor
 for other,m in sh.items():
  if other==word:continue
  for key,c in regularize(other).items():out[key]-=sp.Rational(m,factor)*c
 return {key:c for key,v in out.items()if(c:=sp.expand(v))!=0}
end=defaultdict(lambda:sp.S.Zero)
regular=defaultdict(lambda:sp.S.Zero)
for w,c in leading.items():
 for (p,tail),a in regularize(w).items():
  regular[p,tail]+=c*a
  if p>=1:end[p]+=c*a*(mzv[comp(tail)]if tail else 1)
end={p:sp.expand(c)for p,c in end.items()}
report={'definition':'[x](Fmixed-S)(x,y)=C(y)/y+D(y), up to a y-independent constant','C':{w:str(c)for w,c in C.items()},'D':{w:str(c)for w,c in D.items()},'endpoint_log_coefficient':{str(p):str(c)for p,c in sorted(end.items(),reverse=True)}}
(HERE/'first-strip.json').write_text(json.dumps(report,indent=2)+'\n')
print(report['endpoint_log_coefficient'])
