"""Exact colored radial E4(u,v,1), retaining the genuine MZV constant."""
from collections import defaultdict
import hashlib,json,re,time
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'four-loop-scan/system-exact.json'
source=json.loads(SOURCE.read_text())
Z={n:sp.Symbol(f'z{n}')for n in range(2,9)}
z53=sp.Symbol('z53')
EVEN={Z[4]:sp.Rational(2,5)*Z[2]**2,Z[6]:sp.Rational(8,35)*Z[2]**3,Z[8]:sp.Rational(24,175)*Z[2]**4}


def parse(s):
    s=re.sub(r'Z\[5,\s*3\]','z53',s)
    s=re.sub(r'Z\[(\d+)\]',r'z\1',s).replace('^','**')
    return sp.expand(sp.sympify(s).subs(EVEN))


def linear(terms):
    out=defaultdict(lambda:sp.S.Zero)
    for c,d in terms:
        if not c:continue
        for w,v in d.items():out[w]+=c*v
    return {w:v for w,c in out.items() if (v:=sp.expand(c))!=0}

top=source['offset'][8]
projection={int(row):sp.Rational(c)for row,c in source['amplitude']['4']}
matrices=[]
for factors in [{'1-u':1,'1-v':1,'yu':1,'yv':-1},{'u':-1,'yu':1},{'v':-1,'yv':-1}]:
    mat=[defaultdict(lambda:sp.S.Zero)for _ in range(top+1)]
    for letter,factor in factors.items():
        for row,col,c in source['matrix'][letter]:
            if row<top:mat[row][col]+=factor*sp.Rational(c)
            elif row in projection:mat[top][col]+=factor*projection[row]*sp.Rational(c)
    matrices.append(mat)
boundary=[parse(row['exact'])for row in source['boundary'][:top]]
boundary.append(sp.expand(sum(c*parse(source['boundary'][row]['exact'])for row,c in projection.items())))
start=time.monotonic();basis=[]
for row,b in enumerate(boundary):
    out={'':b}if b else{}
    for letter,mat in zip('012',matrices):
        lower=linear((c,basis[col])for col,c in mat[row].items())
        if letter=='0':assert lower.get('',0)==0,(row,lower.get(''))
        out=linear([(1,out),(1,{letter+w:c for w,c in lower.items()})])
    basis.append(out)
    if row in [49,103,215,440,441]:print('row',row,'terms',len(out),'seconds',round(time.monotonic()-start,2),flush=True)
E4=basis[-1]
flip=lambda w:w.translate(str.maketrans('12','21'))
assert all(sp.expand(c-E4.get(flip(w),0))==0 for w,c in E4.items())
assert all(z53 not in c.free_symbols for w,c in E4.items() if w)
output={'variable':'x=1-u,y=1-v,w=1','coupling':'a=gYM^2*Nc/(8*pi^2); E4=euvw[4]/16','sheet':'sqrt(Delta)=v-u','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'highest_weight_projection':'Only physical E4 is constructed at weight8','kernel':{'0':'dt/t','1':'x*dt/(1-t*x)','2':'y*dt/(1-t*y)'},'constant':str(E4.get('',0)),'function':{'E4':{w:str(c)for w,c in sorted(E4.items(),key=lambda p:(len(p[0]),p[0]))}}}
(HERE/'radial.json').write_text(json.dumps(output,indent=2)+'\n')
mixed={w:c for w,c in E4.items()if'1'in w and'2'in w}
subs={z:sp.zeta(n)for n,z in Z.items()}
negative={w:c for w,c in mixed.items()if c.subs(subs).evalf()<0}
summary={'total_word_count':len(E4),'mixed_word_count':len(mixed),'negative_mixed_word_count':len(negative),'constant':str(E4.get('',0)),'seconds':time.monotonic()-start}
(HERE/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
