"""Exact all-normal-order recurrence; write selected one-variable HPL strips."""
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
    return {key:v for key,c in out.items() if (v:=sp.expand(c))!=0}

@lru_cache(None)
def moment(power,word):
    """Integral from0 tox of t^power H_word(t)dt, power>=0."""
    den=sp.Rational(1,power+1)
    if not word:return {(power+1,''):den}
    terms=[(den,{(power+1,word):sp.S.One})]
    if word[0]=='0':terms.append((-den,moment(power,word[1:])))
    else:
        terms.append((-den,{(0,word):sp.S.One}))
        terms.extend((den,moment(k,word[1:])) for k in range(power+1))
    return linear(terms)

def integrate(letter,terms):
    terms=linear([(1,terms)])
    if letter=='0':assert terms.get((0,''),0)==0
    out=[]
    for (power,word),c in terms.items():
        if letter=='0':
            part={(0,'0'+word):sp.S.One} if power==0 else moment(power-1,word)
        else:
            part=linear([(1,{(0,'1'+word):sp.S.One})]+[(-1,moment(k,word)) for k in range(power)])
        out.append((c,part))
    return linear(out)

@lru_cache(None)
def normal(word,j):
    """Return x^j [y^j]G_word(x,y) as polynomial*x HPL."""
    if j==0:return {} if '2'in word else {(0,word):sp.S.One}
    if not word:return {}
    if word[0] in '01':return integrate(word[0],normal(word[1:],j))
    out=[]
    for k in range(j):
        for (power,tail),c in normal(word[1:],k).items():
            out.append((c,moment(j-k-1+power,tail)))
    return linear(out)

output={'definition':'h_j(x)=x^j [y^j](-E3(1-x,1-y,1)); h_j=sum x^power coefficient H_word(x)','normal':{}}
for j in [1,2]:
    expression=linear((sp.sympify(c),normal(w,j)) for w,c in source['function']['minus_E3'].items())
    output['normal'][str(j)]={str(p):{w:str(c) for (power,w),c in expression.items() if power==p} for p in sorted({p for p,w in expression})}
    print('normal',j,'terms',len(expression),flush=True)
(HERE/'normal-family.json').write_text(json.dumps(output,indent=2)+'\n')
