"""Refine the radial face lower bound with exact MZVs and index-aware zeros."""
from collections import defaultdict
from pathlib import Path
import argparse,itertools,json,sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
from principal_mzv import known,comp
q=sp.Symbol('z2');s=sp.Symbol('z3');t=sp.Symbol('z5')
parser=argparse.ArgumentParser();parser.add_argument('--minimum-index',type=int,default=3);parser.add_argument('--output',default='refined-tail.json');args=parser.parse_args();N=args.minimum_index
D={w:sp.sympify(c)for w,c in json.loads((HERE/'radial.json').read_text())['function']['E4'].items()if'1'in w and'2'in w}
subs={q:sp.zeta(2),s:sp.zeta(3),t:sp.zeta(5)}
R={w:c for w,c in D.items()if'0'not in w};gaps=[]
for w,c in D.items():
    if '0'not in w:continue
    lo,hi=interval(c)
    if lo>=0:continue
    assert hi<0,(w,c)
    cuts=[k for k in range(1,len(w))if w[k]=='0' and w[k-1]!='0' and {'1','2'}<=set(w[:k])]
    if cuts:
        cut=cuts[0];prefix,tail=w[:cut],w[cut:]
        M=known[comp(tail.replace('2','1'))]
    else:prefix,tail,M=w,'',sp.S.One
    factor=sp.S.One;zero_bound=[]
    for k,a in enumerate(prefix):
        if a!='0':continue
        depth=sum(b!='0'for b in prefix[k+1:])
        outer=set(prefix[:k])-{'0'}
        minimum=max(depth,2*N if not outer else N if len(outer)==1 else depth)
        factor/=minimum;zero_bound.append([k,minimum])
    plain=prefix.replace('0','')
    R[plain]=sp.expand(R.get(plain,0)+c*M*factor)
    gaps.append({'word':w,'coefficient':str(-c),'prefix':prefix,'tail':tail,'endpoint':str(M),'zero_removal_factor':str(factor),'zero_lower_denominator':zero_bound,'plain':plain})
coeff={}
for weight in range(2,9):
    for a in range(1,weight):
        words=[''.join(w)for w in itertools.product('12',repeat=weight)if w.count('1')==a]
        values=[R.get(w,sp.S.Zero)for w in words]
        k=min(range(len(words)),key=lambda k:float(values[k].subs(subs)))
        minimum=values[k]
        assert all(interval(sp.expand(v-minimum))[0]>=0 for v in values),(weight,a,minimum)
        if minimum!=0:coeff[(a,weight-a)]=minimum
print('minimum indices',N)
for key,c in coeff.items():print(key,c,float(c.subs(subs)))
output={'scope':f'Coefficientwise product-HPL lower bound valid only for both Taylor indices >= {N}','minimum_index':N,'gap':gaps,'coefficient':[{'x_depth':a,'y_depth':b,'coefficient':str(c)}for(a,b),c in coeff.items()]}
(HERE/args.output).write_text(json.dumps(output,indent=2)+'\n')
