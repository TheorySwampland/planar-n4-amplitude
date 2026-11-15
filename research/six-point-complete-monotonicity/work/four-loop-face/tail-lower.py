"""Analytic coefficient lower bound; no finite coefficient box is evaluated."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import itertools,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');s=sp.Symbol('z3');t=sp.Symbol('z5')
r=2*q*q/5;z6=8*q**3/35
D={w:sp.sympify(c)for w,c in json.loads((HERE/'radial.json').read_text())['function']['E4'].items()if'1'in w and'2'in w}
subs={q:sp.zeta(2),s:sp.zeta(3),t:sp.zeta(5)}
end={'01':q,'001':s,'011':s,'0001':r,'0011':r/4,'0101':3*r/4,'0111':r}
R={w:c for w,c in D.items()if'0'not in w};gaps=[];dropped=[]
for w,c in D.items():
    if '0'not in w:continue
    lo,hi=interval(c)
    if lo>=0:dropped.append(w);continue
    assert hi<0,(w,c)
    cuts=[k for k in range(1,len(w))if w[k]=='0' and w[k-1]!='0' and {'1','2'}<=set(w[:k])]
    if cuts:
        cut=cuts[0];prefix,tail=w[:cut],w[cut:]
        M=end.get(tail.replace('2','1'),{5:t,6:z6}.get(len(tail)))
        assert M is not None,(w,tail)
    else:prefix,tail,M=w,'',sp.S.One
    factor=sp.S.One
    for k,a in enumerate(prefix):
        if a=='0':
            depth=sum(b!='0'for b in prefix[k+1:])
            assert depth>0
            factor/=depth
    plain=prefix.replace('0','')
    R[plain]=sp.expand(R.get(plain,0)+c*M*factor)
    gaps.append({'word':w,'coefficient':str(-c),'prefix':prefix,'tail':tail,'endpoint_upper':str(M),'zero_removal_factor':str(factor),'plain':plain})
coeff={}
for weight in range(2,9):
    for a in range(1,weight):
        words=[''.join(w)for w in itertools.product('12',repeat=weight)if w.count('1')==a]
        values=[R.get(w,sp.S.Zero)for w in words]
        k=min(range(len(words)),key=lambda k:float(values[k].subs(subs)))
        minimum=values[k]
        assert all(interval(sp.expand(v-minimum))[0]>=0 for v in values),(weight,a,minimum)
        if minimum!=0:coeff[(a,weight-a)]=minimum
print('product lower coefficients')
for key,c in coeff.items():print(key,c,float(c.subs(subs)))
output={'scope':'Coefficientwise product-HPL lower bound of the physical mixed face sector','gap':gaps,'dropped_positive_count':len(dropped),'coefficient':[{'x_depth':a,'y_depth':b,'coefficient':str(c)}for(a,b),c in coeff.items()]}
(HERE/'tail-lower.json').write_text(json.dumps(output,indent=2)+'\n')
