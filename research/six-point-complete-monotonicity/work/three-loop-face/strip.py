"""Exact coefficient of y in the radial face expression, in one-variable HPLs."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
source=json.loads((HERE/'radial.json').read_text())


def clean(d):return {k:c for k,v in d.items() if (c:=sp.expand(v))!=0}

def linear(items):
    d=defaultdict(lambda:sp.S.Zero)
    for a,terms in items:
        for key,c in terms.items():d[key]+=a*c
    return clean(d)

@lru_cache(None)
def integral(word):
    if not word:return {(1,''):sp.S.One}
    if word[0]=='0':return linear([(1,{(1,word):sp.S.One}),(-1,integral(word[1:]))])
    return linear([(1,{(1,word):sp.S.One,(0,word):-sp.S.One}),(1,integral(word[1:]))])

def prepend(letter,terms):
    terms=clean(terms)
    if letter=='0':assert terms.get((0,''),0)==0
    out={}
    for (power,word),c in terms.items():
        if power==0:part={(0,letter+word):sp.S.One}
        elif letter=='0':part=integral(word)
        else:part=linear([(1,{(0,'1'+word):sp.S.One}),(-1,integral(word))])
        out=linear([(1,out),(c,part)])
    return out

out={}
for word,c in source['function']['minus_E3'].items():
    if word.count('2')!=1:continue
    prefix,suffix=word.split('2')
    term=integral(suffix)
    for letter in reversed(prefix):term=prepend(letter,term)
    out=linear([(1,out),(sp.sympify(c),term)])
record={'claim':'x*[y](-E3(1-x,1-y,1)) = sum (constant_w + x*linear_w) H_w(x)','constant':{w:str(c) for (p,w),c in out.items() if p==0},'linear':{w:str(c) for (p,w),c in out.items() if p==1}}
(HERE/'strip.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
