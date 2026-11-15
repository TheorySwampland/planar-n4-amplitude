"""Forced finite initial certificate completing the second normal family."""
from functools import lru_cache
import hashlib,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval
SOURCE=HERE/'normal-family.json'
tail=json.loads((HERE/'normal-family-tail.json').read_text())
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==tail['source_sha256']
assert tail['success'] is not None
N=tail['success']['N'];H0=sp.Rational(tail['success']['H0'])
simple={5:sp.Rational(3,512),4:sp.Rational(6,25),3:sp.Rational(363,100),2:sp.Rational(2493,100),1:sp.Rational(334,5),0:sp.Rational(15,4)}
for row in tail['success']['shifted']:
    lo=interval(sp.sympify(row['coefficient']))[0]
    assert lo>=simple[row['power']]

assert sp.harmonic(N-1)>H0
source=json.loads(SOURCE.read_text())['normal']['2']
SCALE=10**70;MAX=N+1

def ceildiv(a,b):return-((-a)//b)

@lru_cache(None)
def hpl(word):
    lo=[0]*(MAX+1);hi=[0]*(MAX+1)
    if not word:lo[0]=hi[0]=SCALE;return lo,hi
    pl,pu=hpl(word[1:])
    if word[0]=='0':
        assert pl[0]==pu[0]==0
        for n in range(1,MAX+1):lo[n]=pl[n]//n;hi[n]=ceildiv(pu[n],n)
    else:
        a=b=0
        for n in range(1,MAX+1):
            a+=pl[n-1];b+=pu[n-1]
            lo[n]=a//n;hi[n]=ceildiv(b,n)
    return lo,hi

lower=[0]*N;upper=[0]*N
for power,terms in source.items():
    p=int(power)
    for word,c in terms.items():
        if not word:continue
        cl,cu=interval(sp.sympify(c))
        cl=cl.numerator*SCALE//cl.denominator
        cu=ceildiv(cu.numerator*SCALE,cu.denominator)
        assert cl>=0 or cu<=0
        hl,hu=hpl(word)
        for n in range(1,N):
            m=n+2-p
            if cl>=0:
                lower[n]+=cl*hl[m]//SCALE;upper[n]+=ceildiv(cu*hu[m],SCALE)
            else:
                lower[n]+=cl*hu[m]//SCALE;upper[n]+=ceildiv(cu*hl[m],SCALE)
assert all(c>0 for c in lower[1:])
minimum=min(range(1,N),key=lambda n:lower[n])
record={'source_sha256':tail['source_sha256'],'claim':'All nonconstant coefficients of [y^2]E4(1-x,1-y,1) are strictly positive; constant excluded','tail_reference':'normal-family-tail.json: all n>=1536','simple_shifted_polynomial_lower':{str(k):str(v)for k,v in simple.items()},'scale':str(SCALE),'finite_region':[1,N-1],'enclosure':[[n,str(lower[n]),str(upper[n])]for n in range(1,N)],'minimum_lower_at':minimum,'minimum_lower_scaled':str(lower[minimum])}
(HERE/'normal-family-certificate.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'certified':True,'normal_order':2,'finite_count':N-1,'tail':'alln>=1536','minimum_lower_at':minimum,'minimum_lower_decimal':lower[minimum]/SCALE},indent=2))
