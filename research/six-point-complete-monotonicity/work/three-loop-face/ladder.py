"""Tensor-HPL w=1 restrictions of the exact enveloping ladder coproducts."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
Z={i:s.Symbol('z'+str(i)) for i in range(2,8)}
MAX=6

def clean(d): return {w:s.expand(c) for w,c in d.items() if s.expand(c)!=0}
def lin(*terms):
 d=defaultdict(lambda:s.S.Zero)
 for c,a in terms:
  for w,b in a.items(): d[w]+=c*b
 return clean(d)
@lru_cache(None)
def sh(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 d=defaultdict(int)
 for w,n in sh(a[1:],b).items():d[a[0]+w]+=n
 for w,n in sh(a,b[1:]).items():d[b[0]+w]+=n
 return dict(d)
def prod(a,b):
 d=defaultdict(lambda:s.S.Zero)
 for (u,v),c in a.items():
  for (x,y),h in b.items():
   for U,p in sh(u,x).items():
    for V,q in sh(v,y).items():d[U,V]+=c*h*p*q
 return clean(d)
def power(a,n):
 d={('',''):s.S.One}
 for _ in range(n):d=prod(d,a)
 return d
D={}
def c(L,k):
 if L==-1 and k==1:return -1
 if L==0 and k==0:return s.Rational(1,2)
 if k<0 or L<1:return s.S.Zero
 return 2**s.Integer(k-1)*s.binomial(k+L-1,k)
def get(t,L,k):
 if k<0 or L<1:return {('',''):s.S.One} if t=='Om' and L==0 and k==0 else {}
 return D[t,L,k]
logratio={('1',''):-1,('','1'):1}
@lru_cache(None)
def kap(n):
 d={}
 for j in range(n//2+1):
  om=-1 if j==0 else -(4*j-2)*Z[2*j]
  d=lin((1,d),(-om/s.factorial(n-2*j),power(logratio,n-2*j)))
 return d

def boundary(t,L,k):
 if t in ['W','O'] or k%2:return 0
 return -(4*(L+k//2)-2)*Z[2*L+k]*c(L-1,k+1) if t=='Om' else -(4*(L+k//2)-2)*Z[2*L+k]*c(L,k)
def coprods(t,L,k):
 n=2*L+k+({'W':-1,'Om':0,'T':0,'O':1}[t]);K=kap(n-1)
 if t=='W':
  base=lin((2,get('Om',L,k-2)),(-1,get('T',L-1,k)))
  a=lin((1,base),(-1,get('W',L,k-1)),(-c(L-2,k),K))
  b=lin((1,base),(1,get('W',L,k-1)),(-c(L-2,k),K))
  return a,b,get('Om',L-1,k),{},{ }
 if t=='Om':
  a=lin((-1,get('Om',L,k-1)),(s.Rational(1,2),get('W',L,k)),(-c(L-1,k),K))
  b=lin((1,get('Om',L,k-1)),(s.Rational(1,2),get('W',L,k)),(c(L-1,k),K))
  J=lin((s.Rational(1,2),get('O',L-1,k)))
  return a,b,{},J,{}
 if t=='T':
  a=lin((-1,get('T',L,k-1)),(-c(L,k-1),K))
  b=lin((1,get('T',L,k-1)),(c(L,k-1),K))
  cc=lin((-s.Rational(1,2),get('W',L,k)))
  yy=lin((s.Rational(1,2),get('O',L-1,k)))
  J=lin((1,yy),(1,get('O',L,k-2)))
  return a,b,cc,J,yy
 if t=='O':
  a=lin((-1,get('O',L,k-1)))
  b=lin((1,get('O',L,k-1)))
  J=lin((1,get('Om',L,k)),(1,get('T',L,k)),(-c(L,k),K))
  yy=lin((1,get('Om',L,k)),(-2*c(L,k),K))
  return a,b,{},J,yy

def integrate(t,L,k):
 mu,mv,cc,J,yw=coprods(t,L,k)
 au=lin((1,mu),(-1,J),(1,yw));bu=lin((1,mu),(1,cc),(-1,J))
 av=lin((1,mv),(1,J),(-1,yw));bv=lin((1,mv),(1,cc),(1,J))
 out={('',''):boundary(t,L,k)}
 for letter,terms in [('0',au),('1',bu)]:
  for (u,v),co in terms.items():
   assert letter!='0' or u,(t,L,k,'ulog',v,co)
   out=lin((1,out),(co,{(letter+u,v):1}))
 for letter,terms in [('0',av),('1',bv)]:
  for (u,v),co in terms.items():
   if u:continue
   assert letter!='0' or v,(t,L,k,'vlog',co)
   out=lin((1,out),(co,{('',letter+v):1}))
 return clean(out)

for weight in range(1,MAX+1):
 for t,offset in [('W',-1),('Om',0),('T',0),('O',1)]:
  for L in range(1,5):
   k=weight-2*L-offset
   if k>=0:D[t,L,k]=integrate(t,L,k)

physical={}
for L in [2,3]:
 out={}
 for n in range(L):
  out=lin((1,out),((-s.Rational(1,4))**n*s.catalan(n),get('Om',L-n,2*n)))
 physical['Omega'+str(L)]=out
for name,out in physical.items():
 print(name,len(out),'mixed negative',[(w,str(c)) for w,c in out.items() if all(w) and float(c.subs({z:s.zeta(n) for n,z in Z.items()}))<0])
(HERE/'ladder.json').write_text(json.dumps({name:{u+','+v:str(c) for (u,v),c in out.items()} for name,out in physical.items()},indent=2)+'\n')
