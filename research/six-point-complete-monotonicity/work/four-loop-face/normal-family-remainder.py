"""Separate the symmetric all-normal principal tensor from the full mixed face."""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
face={w:sp.sympify(c)for w,c in json.loads((HERE/'radial.json').read_text())['function']['E4'].items()if'1'in w and'2'in w}
tensor=json.loads((HERE/'normal-family-principal-tensor.json').read_text())['term']

@lru_cache(None)
def shuffle(a,b):
    if not a:return {b:1}
    if not b:return {a:1}
    out=defaultdict(int)
    for w,c in shuffle(a[1:],b).items():out[a[0]+w]+=c
    for w,c in shuffle(a,b[1:]).items():out[b[0]+w]+=c
    return dict(out)

principal=defaultdict(lambda:sp.S.Zero)
for row in tensor:
    c=sp.sympify(row['coefficient'])
    for word,m in shuffle(row['x'],row['y'].replace('1','2')).items():principal[word]+=c*m
principal={w:c for w,v in principal.items()if(c:=sp.expand(v))!=0}
flip=lambda w:w.translate(str.maketrans('12','21'))
remainder={}
for w in set(face)|set(principal)|{flip(w)for w in principal}:
    c=sp.expand(face.get(w,0)-(principal.get(w,0)+principal.get(flip(w),0))/2)
    if c:remainder[w]=c
out={'definition':'R=fullmixedE4-(S(x,y)+S(y,x))/2, where S is the all-normal principal tensor','term':{w:str(c)for w,c in sorted(remainder.items(),key=lambda item:(len(item[0]),item[0]))}}
(HERE/'normal-family-remainder.json').write_text(json.dumps(out,indent=2)+'\n')
nozero={w:c for w,c in remainder.items()if'0'not in w}
print('full',len(face),'principalword',len(principal),'symmetricremainder',len(remainder),'remainderwithoutzero',len(nozero))
print('nonzero layer',nozero)
