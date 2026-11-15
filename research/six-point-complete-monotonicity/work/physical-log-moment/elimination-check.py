import sympy as z
from collections import defaultdict
U,V,W,s,t=z.symbols('U V W s t')
def const(f):return {(0,0):f}
def mul(A,B):
 out=defaultdict(lambda:z.S.Zero)
 for (a,b),f in A.items():
  for (c,d),g in B.items():out[a+c,b+d]+=f.subs({U:U+c,V:V+d},simultaneous=True)*g
 return {k:v for k,x in out.items()if(v:=z.expand(x))!=0}
def add(*items):
 out=defaultdict(lambda:z.S.Zero)
 for A in items:
  for k,v in A.items():out[k]+=v
 return {k:v for k,x in out.items()if(v:=z.expand(x))!=0}
def neg(A):return {k:-v for k,v in A.items()}
X={(1,0):U+W+1};Y={(0,1):V+W+1};C=const(U+V+1);a=const(s+1);M=const(U+V+s+2);K=const(U+V+s+3)
Lu=add(const(U*(U-s-t)),neg(mul(X,C)))
Lv=add(const(V*(V+t)),neg(mul(Y,C)))
P=add(mul(X,K),const(-U*(U+1-t)))
Q=add(mul(Y,K),const(-V*(V+1+s+t)))
D3=add(mul(add(Y,const(-V)),Lu),mul(add(const(U),neg(X)),Lv))
D3_exp=add(mul(X,const(V*(U+1-t))),neg(mul(Y,const(U*(V+1+s+t)))),const(-U*V*(U-V-s-2*t)))
J=add(mul(const(U),Y),mul(const(V),X),const(-U*V))
checks={
'PQ commute':add(mul(P,Q),neg(mul(Q,P))),
'LuLv commute':add(mul(Lu,Lv),neg(mul(Lv,Lu))),
'D3 expansion':add(D3,neg(D3_exp)),
'factorized compatibility':add(mul(mul(Q,M),Lu),neg(mul(mul(P,M),Lv)),neg(mul(mul(a,M),D3))),
'source factorization':add(mul(const(U),Q),mul(const(V),P),neg(mul(M,J))) }
for label,res in checks.items():print(label, res)
