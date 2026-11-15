"""Exact positive decomposition for the first normal face coefficient."""
from collections import defaultdict
import hashlib,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
q=sp.Symbol('z2');s=sp.Symbol('z3');r=2*q*q/5
source=HERE/'strip.json';data=json.loads(source.read_text())
C={w:sp.sympify(c) for w,c in data['constant'].items()}
B={w:sp.sympify(c) for w,c in data['linear'].items()}

C_positive={'1':q/4-3*r/32,'101':q/4-sp.Rational(1,8),'11001':sp.Rational(1,8),'11011':sp.Rational(1,8),'10001':sp.Rational(1,8),'10011':sp.Rational(1,8)}
C_gap=[(sp.Rational(1,8),{'1':3*r/4,'10101':-1},'convergent-tail')]
B_positive={'':q*q+q/4+sp.Rational(3,2),'1':43*q*q/40-q/4,'11':(q-s)/2+sp.Rational(1,8),'111':3*q/8,'1111':sp.Rational(3,8),'0101':sp.Rational(1,8),'1101':sp.Rational(1,8)}
B_gap=[
(q/4,{'1':1,'01':-1},'prefix-sum'),
(3*q/4,{'1':q,'101':-1},'convergent-tail'),
(sp.Rational(1,8),{'001':1,'0001':-1},'prefix-sum'),
(sp.Rational(1,8),{'011':1,'0011':-1},'prefix-sum'),
(sp.Rational(1,4),{'1':r,'10001':-1},'convergent-tail'),
(sp.Rational(1,4),{'1':r/4,'10011':-1},'convergent-tail'),
(sp.Rational(1,4),{'11':s,'11001':-1},'prefixed-convergent-tail'),
(sp.Rational(1,4),{'11':s,'11011':-1},'prefixed-convergent-tail'),
(sp.Rational(3,8),{'1':r,'10111':-1},'convergent-tail'),
(sp.Rational(3,8),{'111':q,'11101':-1},'prefixed-convergent-tail'),
]
output={}
for name,original,positive,gaps in [('C',C,C_positive,C_gap),('B',B,B_positive,B_gap)]:
    rebuilt=defaultdict(lambda:sp.S.Zero)
    for w,c in positive.items():
        assert interval(c)[0]>0,(name,w,c)
        rebuilt[w]+=c
    for coefficient,terms,rule in gaps:
        assert interval(coefficient)[0]>0
        for w,c in terms.items():rebuilt[w]+=coefficient*c
    for word in set(original)|set(rebuilt):
        assert sp.expand(original.get(word,0)-rebuilt.get(word,0))==0,(name,word)
    output[name]={'positive':{w:str(c) for w,c in positive.items()},'gap':[{'coefficient':str(c),'term':{w:str(v) for w,v in terms.items()},'rule':rule} for c,terms,rule in gaps]}
record={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'claim':'C and B have nonnegative Taylor coefficients; C(0)=0; hence C(x)/x+B(x) is absolutely monotone on (0,1)','decomposition':output}
(HERE/'strip-certificate.json').write_text(json.dumps(record,indent=2)+'\n')
print('Exact identities and positive coefficients certified for C and B; inequality proofs are in strip-proof.md.')
