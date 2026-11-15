"""Explore enlarged colored-word cone, including covered-tail zeta bounds."""
from collections import defaultdict
import itertools,json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import Z
q=sp.Symbol('z2');z3=sp.Symbol('z3');z4=2*q*q/5
value=lambda x:float(sp.sympify(x).subs({q:sp.zeta(2),z3:sp.zeta(3)}))
M={'01':q,'001':z3,'011':z3,'0001':z4,'0011':z4/4,'0101':3*z4/4,'0111':z4}
source=json.loads((HERE/'radial.json').read_text())
terms={w:sp.sympify(c) for w,c in source['function']['minus_E3'].items() if '1'in w and '2'in w}
negative=[w for w,c in terms.items() if value(c)<0]
words=set(terms);edges=[]

def edge(row,rule):
    row={w:sp.simplify(c) for w,c in row.items() if c!=0}
    words.update(row);edges.append((row,rule))

def compose(w):
    exps=[];colors=[];run=1
    for a in w:
        if a=='0':run+=1
        else:exps.append(run);colors.append(a);run=1
    return exps,colors

def dominance(a,b):
    s,cs=compose(a);t,ct=compose(b)
    if cs!=ct:return False
    ss=tt=0
    for x,y in zip(s,t):
        ss+=x;tt+=y
        if ss>tt:return False
    return True

for word in list(words):
    for cut in range(1,len(word)):
        prefix,tail=word[:cut],word[cut:]
        if '0' in prefix or tail[0]!='0' or not set(tail)-{'0'}<=set(prefix):continue
        canonical=tail.replace('2','1')
        if canonical in M:edge({prefix:M[canonical],word:-1},'covered-tail')

for target in list(words):
    last=target[-1]
    prefix=target[:max(target.rfind('1',0,len(target)-1),target.rfind('2',0,len(target)-1))+1]
    for weight in [4,6]:
        m=weight-len(prefix)
        if m<2 or weight<=len(target):continue
        a=prefix+'0'*(m-1)+last;b=prefix+last+'0'*(m-2)+last
        if a in terms and b in terms:edge({a:1,b:1,target:-1},'lift')

for a in list(words):
    for b in list(words):
        if a!=b and dominance(a,b):edge({a:1,b:-1},'dominance')

# Exact coefficient identity reduces this inequality to
# (H_i-H_j)^2+2*zeta2-H_i^(2)-H_j^(2) >=0.
for prefix in ['', '1','2','11','12','21','22']:
    row=defaultdict(lambda:sp.S.Zero)
    for w in itertools.product('12',repeat=4):
        w=''.join(w)
        row[prefix+w]+=1 if w.count('1')in[1,3] else (-1 if w.count('1')==2 else 0)
    row[prefix+'12']+=q;row[prefix+'21']+=q
    edge(dict(row),'two-color-variance')

# H111 + (zeta2+1)/2 H1 >= H11; multiply by H1 of the other variable.
for color,other in [('1','2'),('2','1')]:
    row=defaultdict(lambda:sp.S.Zero)
    for pos in range(4):row[color*pos+other+color*(3-pos)]+=1
    row[color+other]+=(q+1)/2;row[other+color]+=(q+1)/2
    for pos in range(3):row[color*pos+other+color*(2-pos)]-=1
    edge(dict(row),'one-color-variance-product')

words=sorted(words);idx={w:i for i,w in enumerate(words)}
A=lil_matrix((len(words),len(edges)))
for j,(row,rule)in enumerate(edges):
    for w,c in row.items():A[idx[w],j]=value(c)
b=np.array([value(terms.get(w,0)) for w in words])
r=linprog(np.ones(len(edges)),A_ub=A.tocsr(),b_ub=b,bounds=(0,None),method='highs')
report={'success':r.success,'message':r.message,'word_count':len(words),'edge_count':len(edges)}
if r.success:report['certificate']=[{'rule':rule,'terms':{w:str(c) for w,c in row.items()},'amount':float(x)} for (row,rule),x in zip(edges,r.x) if x>1e-10]
print({k:v for k,v in report.items() if k!='certificate'})
(HERE/'tail-search.json').write_text(json.dumps(report,indent=2)+'\n')
