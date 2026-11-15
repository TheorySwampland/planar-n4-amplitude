"""Exact radial iterated-integral restriction of the full amplitude to w=1.

Variables x=1-u,y=1-v. Letter0 kernel dt/t, letter1 x dt/(1-t*x),
letter2 y dt/(1-t*y), on the straight radial path from (1,1,1).
Choose sqrt(Delta)=v-u (an analytic parity sheet); the even amplitude
is independent of this choice.
"""
from collections import defaultdict
import json
from pathlib import Path
import re
import sympy as sp

HERE=Path(__file__).resolve().parent
system=json.loads((HERE.parent/'three-loop-scan/system.json').read_text())
ZETA={k:sp.Symbol(f'z{k}') for k in range(2,7)}
EVEN={ZETA[4]:sp.Rational(2,5)*ZETA[2]**2,ZETA[6]:sp.Rational(8,35)*ZETA[2]**3}

def parse(s):
    return sp.expand(sp.sympify(re.sub(r'Z\[(\d+)\]',r'z\1',s).replace('^','**')).subs(EVEN))

def clean(a):
    return {w:v for w,c in a.items() if (v:=sp.expand(c))!=0}

def linear(items):
    out=defaultdict(lambda:sp.S.Zero)
    for c,a in items:
        for w,v in a.items():
            out[w]+=c*v
    return clean(out)

size=len(system['boundary'])
matrices=[]
for factors in [{'1-u':1,'1-v':1,'yu':1,'yv':-1},{'u':-1,'yu':1},{'v':-1,'yv':-1}]:
    mat=[defaultdict(lambda:sp.S.Zero) for _ in range(size)]
    for letter,c in factors.items():
        for row,col,value in system['matrix'][letter]:
            mat[row][col]+=c*sp.Rational(value)
    matrices.append(mat)
basis=[]
for row,boundary in enumerate(system['boundary']):
    out={'':parse(boundary['exact'])}
    for letter,mat in zip('012',matrices):
        lower=linear((c,basis[col]) for col,c in mat[row].items())
        if letter=='0':
            assert lower.get('',0)==0,(row,lower.get(''))
        out=linear([(1,out),(1,{letter+w:c for w,c in lower.items()})])
    basis.append(out)
amp={int(loop):linear((sp.Rational(c),basis[row]) for row,c in terms) for loop,terms in system['amplitude'].items()}
functions={'minus_E1':linear([(-1,amp[1])]),'E2':amp[2],'minus_E3':linear([(-1,amp[3])])}
output={'variable':'x=1-u,y=1-v,w=1','sheet':'sqrt(Delta)=v-u','kernel':{'0':'dt/t','1':'x*dt/(1-t*x)','2':'y*dt/(1-t*y)'},'function':{k:{w:str(c) for w,c in sorted(a.items(),key=lambda item:(len(item[0]),item[0]))} for k,a in functions.items()}}
(HERE/'radial.json').write_text(json.dumps(output,indent=2)+'\n')
for name,terms in functions.items():
    mixed={w:c for w,c in terms.items() if '1' in w and '2' in w}
    negative={w:str(c) for w,c in mixed.items() if c.subs({z:sp.zeta(k) for k,z in ZETA.items()}).evalf()<0}
    print(name,'all terms',len(terms),'mixed terms',len(mixed),'negative mixed',negative)
line=json.loads((HERE.parent/'three-loop-line/hpl.json').read_text())
for name,terms in functions.items():
    here={w:c for w,c in terms.items() if '2' not in w}
    reference={w:sp.sympify(c) for w,c in line['function'][name].items()}
    assert all(sp.expand(here.get(w,0)-reference.get(w,0))==0 for w in set(here)|set(reference)),name
print('Pure-line restriction matches exact existing expression.')
