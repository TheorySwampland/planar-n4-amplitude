"""Closed all-j formula for the top polynomial coefficient of x^j g_j."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
source=json.loads((HERE/'radial.json').read_text())


def linear(items):
    out=defaultdict(lambda:sp.S.Zero)
    for c,terms in items:
        for key,v in terms.items():out[key]+=c*v
    return {key:c for key,v in out.items() if (c:=sp.expand(v))!=0}

def top_integral(terms):
    out=defaultdict(lambda:sp.S.Zero)
    for (word,power,indices),coefficient in terms.items():
        sign=1
        for cut in range(len(word)+1):
            out[(word[cut:],power+cut+1,indices)]+=sign*coefficient
            if cut<len(word):sign*=1 if word[cut]=='1' else -1
    return dict(out)

@lru_cache(None)
def top(word):
    if not word:return {}
    lower=top(word[1:])
    if word[0] in '01':return linear([(1 if word[0]=='0' else -1,top_integral(lower))])
    partial=defaultdict(lambda:sp.S.Zero)
    if '2'not in word[1:]:partial[(word[1:],0,())]+=1
    for (hpl,power,indices),c in lower.items():
        assert power>=1
        partial[(hpl,0,(power,)+indices)]+=c
    return linear([(1,top_integral(dict(partial)))])

expression=linear((sp.sympify(c),top(w)) for w,c in source['function']['minus_E3'].items())
record={'definition':'A_j(x)=coefficient of x^j in the polynomial-times-HPL normal form of x^j[y^j]F; every entry is coefficient * H_word(x)*j^(-power)*H_{j-1}(indices), strict harmonic sums','term':[{'word':w,'power':p,'harmonic':list(h),'coefficient':str(c)} for (w,p,h),c in sorted(expression.items())]}
(HERE/'top-normal.json').write_text(json.dumps(record,indent=2)+'\n')

tensor=defaultdict(lambda:sp.S.Zero)
for (word,power,indices),c in expression.items():
    if not word:continue
    yword='0'*(power-1)+'1'+''.join('0'*(k-1)+'1' for k in indices)
    tensor[(word,yword)]+=c
(HERE/'top-normal-tensor.json').write_text(json.dumps({'term':[{'x':x,'y':y,'coefficient':str(sp.expand(c))} for (x,y),c in tensor.items() if sp.expand(c)!=0]},indent=2)+'\n')

@lru_cache(None)
def harmonic(n,indices):
    if not indices:return sp.S.One
    return sum((harmonic(k-1,indices[1:])/sp.Integer(k)**indices[0] for k in range(1,n+1)),sp.S.Zero)
normal=json.loads((HERE/'normal-family.json').read_text())['normal']
for j in [1,2]:
    actual=defaultdict(lambda:sp.S.Zero)
    for (w,p,h),c in expression.items():actual[w]+=c*harmonic(j-1,h)/sp.Integer(j)**p
    expected={w:sp.sympify(c) for w,c in normal[str(j)][str(j)].items()}
    assert all(sp.expand(actual.get(w,0)-expected.get(w,0))==0 for w in set(actual)|set(expected))

# The coefficient of x has H_word coefficient one exactly for 0^(k-1)1.
first=defaultdict(lambda:sp.S.Zero)
for (w,p,h),c in expression.items():
    if w and w.count('1')==1 and w.endswith('1'):first[(p,h)]+=c
first={key:s for key,c in first.items() if (s:=sp.expand(c))!=0}
(HERE/'top-normal-first.json').write_text(json.dumps({'term':[{'power':p,'harmonic':list(h),'coefficient':str(c)} for (p,h),c in sorted(first.items())]},indent=2)+'\n')
print('all-j top form terms',len(expression),'first-x terms',len(first))
print('power1 first-x:',{h:str(c) for (p,h),c in first.items() if p==1})
