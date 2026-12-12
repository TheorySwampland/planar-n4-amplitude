"""Analytic shifted-harmonic lower bound for the second normal family."""
from collections import defaultdict
from fractions import Fraction as Q
import hashlib,json,math
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q,s,t=sp.symbols('z2 z3 z5');zeta={0:sp.S.One,2:q,3:s,4:2*q*q/5,5:t,6:8*q**3/35}
endpoint={'0011':q*q/10,'0101':3*q*q/10}
source=json.loads((HERE/'normal-family.json').read_text())['normal']['2']
K=defaultdict(lambda:sp.S.Zero);rules=[]
for power,terms in source.items():
    p=int(power)
    for word,c in terms.items():
        c=sp.sympify(c);lo,hi=interval(c)
        if not word:continue
        if lo>=0:
            if set(word)=={'1'}:K[p,len(word)]+=c
        else:
            assert hi<0,(p,word,c)
            tail=word.lstrip('0');b=len(tail)-len(tail.lstrip('1'));tail=tail[b:]
            M=endpoint.get(tail,zeta[len(tail)])if tail else sp.S.One
            K[p,b]+=c*M
            rules.append({'power':p,'word':word,'coefficient':str(-c),'endpoint_upper':str(M),'one_length':b})
K={key:sp.expand(c)for key,c in K.items()}
for key,c in sorted(K.items()):print(key,str(c),float(c.subs({q:sp.zeta(2),s:sp.zeta(3),t:sp.zeta(5)})))
H,R=sp.symbols('H R');success=None
for N,h0 in [(64,Q(4)),(128,Q(5)),(256,Q(5)),(512,Q(6)),(1024,Q(6)),(1536,Q(39,5)),(2048,Q(8))]:
    if sum(Q(1,k)for k in range(1,N))<h0:continue
    P=sp.S.Zero
    for (p,b),c in K.items():
        d=b-1;lo,hi=interval(c)
        shift=2-p
        if lo>=0:
            U=H**d/sp.factorial(d)
            if d>=2:U-=sp.binomial(d,2)*q*H**(d-2)/sp.factorial(d)
            if interval(U.subs(H,sp.Rational(h0)))[0]<0:break
            P+=c*sp.Rational(N,N+shift)*U
        else:
            assert hi<0,(p,b,c)
            P+=c*(H+sp.Rational(shift,N))**d/sp.factorial(d)
    else:
        P=sp.expand(P)
        shifts=sp.Poly(sp.expand(P.subs(H,sp.Rational(h0)+R)),R)
        bounds=[interval(c)[0]for (power,),c in shifts.terms()]
        ok=all(v>0 for v in bounds)
        print('threshold',N,'H0',h0,'coefflower',[float(v)for v in bounds],ok,flush=True)
        if ok:
            success={'N':N,'H0':str(h0),'P':str(P),'shifted':[{'power':power,'coefficient':str(c),'lower':str(interval(c)[0])}for(power,),c in shifts.terms()]};break
report={'source_sha256':hashlib.sha256((HERE/'normal-family.json').read_bytes()).hexdigest(),'normal_order':2,'pure_one_lower':[{'power':p,'length':b,'coefficient':str(c)}for(p,b),c in sorted(K.items())],'rules':rules,'success':success}
(HERE/'normal-family-tail.json').write_text(json.dumps(report,indent=2)+'\n')
