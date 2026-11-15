"""Exact symmetric-principal subtraction and conservative radial tail bound."""
from collections import defaultdict
from functools import lru_cache
import argparse,itertools,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
from principal_mzv import known,comp
q=sp.Symbol('z2');s=sp.Symbol('z3');t=sp.Symbol('z5')
subs={q:sp.zeta(2),s:sp.zeta(3),t:sp.zeta(5)}
D={w:sp.sympify(c)for w,c in json.loads((HERE/'radial.json').read_text())['function']['E4'].items()if'1'in w and'2'in w}
T=json.loads((HERE/'normal-family-principal-tensor.json').read_text())['term']

@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    out=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():out[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():out[b[0]+w]+=c
    return dict(out)

principal=defaultdict(lambda:sp.S.Zero)
for row in T:
    c=sp.sympify(row['coefficient'])/2
    for a,b in [(row['x'],row['y']),(row['y'],row['x'])]:
        for w,m in shuffle(a,b.replace('1','2')).items():principal[w]+=c*m
principal={w:c for w,v in principal.items()if(c:=sp.expand(v))!=0}
R={w:c for w in set(D)|set(principal)if(c:=sp.expand(D.get(w,0)-principal.get(w,0)))!=0}
(HERE/'principal-residual.json').write_text(json.dumps({'definition':'Mixed radial part of F4 minus the average of its two principal tensor orientations','principal':{w:str(c)for w,c in principal.items()},'residual':{w:str(c)for w,c in R.items()}},indent=2)+'\n')
print('symmetricprincipalwords',len(principal),'residualwords',len(R),flush=True)

parser=argparse.ArgumentParser()
parser.add_argument('--minimum-index',type=int,nargs='+',default=[1,3,8])
args=parser.parse_args()
for N in args.minimum_index:
    reduced={w:c for w,c in R.items()if'0'not in w}
    neg=0
    for w,c in R.items():
        if '0'not in w:continue
        lo,hi=interval(c)
        if lo>=0:continue
        assert hi<0,(w,c)
        neg+=1
        cuts=[k for k in range(1,len(w))if w[k]=='0'and w[k-1]!='0'and {'1','2'}<=set(w[:k])]
        if cuts:
            cut=cuts[0];prefix,tail=w[:cut],w[cut:];M=known[comp(tail.replace('2','1'))]
        else:prefix=w;M=sp.S.One
        factor=sp.S.One
        for k,a in enumerate(prefix):
            if a!='0':continue
            depth=sum(b!='0'for b in prefix[k+1:]);outer=set(prefix[:k])-{'0'}
            factor/=max(depth,2*N if not outer else N if len(outer)==1 else depth)
        plain=prefix.replace('0','')
        reduced[plain]=sp.expand(reduced.get(plain,0)+c*M*factor)
    output=[]
    for weight in range(2,9):
        for ones in range(1,weight):
            words=[''.join(w)for w in itertools.product('12',repeat=weight)if w.count('1')==ones]
            values=[reduced.get(w,sp.S.Zero)for w in words]
            m=min(values,key=lambda c:float(c.subs(subs)))
            assert all(interval(sp.expand(c-m))[0]>=0 for c in values)
            if m!=0:output.append({'x_depth':ones,'y_depth':weight-ones,'coefficient':str(m)})
    result={'minimum_index':N,'negative_tail_words':neg,'product_lower':output}
    (HERE/f'principal-residual-tail-{N}.json').write_text(json.dumps(result,indent=2)+'\n')
    print('N',N,result,flush=True)
