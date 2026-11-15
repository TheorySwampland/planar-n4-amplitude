"""Exact noncosmic E4(u,1,1) from the source coproduct system."""
from collections import defaultdict
import hashlib,json,re
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-scan/system-exact.json'
system=json.loads(SOURCE.read_text())
q=sp.Symbol('z2');Z={k:sp.Symbol('z'+str(k))for k in range(2,9)}
z53=sp.Symbol('z53')
EVEN={Z[4]:2*q*q/5,Z[6]:8*q**3/35,Z[8]:24*q**4/175}


def parse(expression):
    expression=expression.replace('Z[5, 3]','z53').replace('Z[5,3]','z53')
    expression=re.sub(r'Z\[(\d+)\]',r'z\1',expression).replace('^','**')
    return sp.expand(sp.sympify(expression).subs(EVEN))

def linear(items):
    out=defaultdict(lambda:sp.S.Zero)
    for c,terms in items:
        for w,a in terms.items():out[w]+=c*a
    return {w:c for w,v in out.items()if(c:=sp.expand(v))!=0}

size=system['offset'][8]
matrices=[]
for factors in [{'1-u':1,'yu':2,'yv':-1,'yw':-1},{'u':-1,'yu':1}]:
    matrix=[defaultdict(lambda:sp.S.Zero)for _ in range(size+1)]
    amplitude={int(row):sp.Rational(c)for row,c in system['amplitude']['4']}
    for letter,factor in factors.items():
        for row,col,value in system['matrix'][letter]:
            c=factor*sp.Rational(value)
            if row<size:matrix[row][col]+=c
            elif row in amplitude:matrix[size][col]+=amplitude[row]*c
    matrices.append(matrix)
boundary=[parse(row['exact'])for row in system['boundary'][:size]]
boundary.append(sp.expand(sum(sp.Rational(c)*parse(system['boundary'][row]['exact'])for row,c in system['amplitude']['4'])))
basis=[]
for row,const in enumerate(boundary):
    out={'':const}
    for letter,matrix in zip('01',matrices):
        lower=linear((c,basis[col])for col,c in matrix[row].items())
        if letter=='0':assert lower.get('',0)==0,(row,lower.get(''))
        out=linear([(1,out),(1,{letter+w:c for w,c in lower.items()})])
    basis.append(out)
E4=basis[-1]
expected=-sp.Rational(5477,350)*q**4-sp.Rational(3,2)*q*Z[3]**2-sp.Rational(5,2)*Z[3]*Z[5]+sp.Rational(3,2)*z53
assert sp.expand(E4.get('',0)-expected)==0
assert all(z53 not in c.free_symbols for w,c in E4.items()if w)
record={'function':'E4(u,1,1)=euvw[4]/16, no cosmic factor','variable':'x=1-u','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'boundary':str(expected),'HPL':{w:str(c)for w,c in sorted(E4.items(),key=lambda a:(len(a[0]),a[0]))}}
(HERE/'hpl.json').write_text(json.dumps(record,indent=2)+'\n')
subs={z:sp.zeta(k)for k,z in Z.items()};subs[z53]=sp.Rational(377,10000)
negative={w:str(c)for w,c in E4.items()if w and c.subs(subs).evalf()<0}
first=sp.expand(sum(c for w,c in E4.items()if w and w.count('1')==1))
print('HPL terms',len(E4),'negative nonconstant',len(negative),negative,flush=True)
print('first coefficient',first,'approx',first.subs(subs).evalf(),flush=True)
