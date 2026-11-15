"""Search finite HPL coefficient-domination certificates (exploratory float LP)."""
import json

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from common import HERE, Z, dominates, parse_data

mp.mp.dps = 80


def solve(terms, lift):
    terms = {w: float(c) for w,c in terms.items() if abs(c) > mp.mpf('1e-60')}
    negative = [w for w,c in terms.items() if c < 0]
    if not negative:
        return {'success': True, 'certificate': [], 'negative_terms':0}
    words = set(terms)
    hyperedges = []
    if lift:
        weights = sorted({len(w) for w in words})
        for word in negative:
            prefix = word[:word.rfind('1', 0, len(word)-1)+1]
            for weight in weights:
                m = weight-len(prefix)
                if m < 2 or weight <= len(word):
                    continue
                a = prefix + '0'*(m-1)+'1'
                b = prefix + '1'+'0'*(m-2)+'1'
                words.update([a,b])
                hyperedges.append(([(a,1),(b,1)],word,'lift'))
    words=sorted(words)
    index={w:i for i,w in enumerate(words)}
    edges=[]
    for a in words:
        for b in words:
            if a != b and dominates(a,b):
                edges.append(([(a,1)],b,'dominance'))
    edges.extend(hyperedges)
    for target in words:
        for pos in range(len(target)):
            prefix,suffix=target[:pos],target[pos:]
            if suffix.startswith('0') and set(suffix[1:]) == {'1'} and len(suffix)>2:
                d=len(suffix)-1
                a=prefix+'1'*(d-1)+'01'
                if a in index:
                    edges.append(([(a,1/d)],target,'last-zero'))
            if suffix == '011':
                a,b=prefix+'001',prefix+'101'
                if a in index and b in index:
                    edges.append(([(a,5/3),(b,1/3)],target,'three-term'))
    matrix=lil_matrix((len(words),len(edges)),dtype=float)
    for j,(inputs,out,_) in enumerate(edges):
        for w,c in inputs:
            matrix[index[w],j]+=c
        matrix[index[out],j]-=1
    rhs=np.array([terms.get(w,0) for w in words])
    result=linprog(np.ones(len(edges)),A_ub=matrix.tocsr(),b_ub=rhs,bounds=(0,None),method='highs')
    ret={'success': bool(result.success),'negative_terms':len(negative),'word_count':len(words),'edge_count':len(edges),'message':result.message}
    if result.success:
        ret['certificate']=[{'input':a,'output':b,'rule':rule,'amount':float(x)} for (a,b,rule),x in zip(edges,result.x) if x>1e-10]
        ret['residual']={w:float(r) for w,r in zip(words,rhs-matrix.tocsr()@result.x) if r>1e-9}
    return ret


records=[]
for key,expressions in parse_data().items():
    label=list(key)
    if label[0] not in [4,5]:
        continue
    terms={w:mp.mpf(str(c.evalf(80,subs={z:sp.zeta(int(str(z)[1:])) for z in Z}))) for w,c in expressions.items()}
    result=solve(terms,False)
    if not result['success']:
        result=solve(terms,True)
    row={'label':label,**result}
    records.append(row)
    print({k:v for k,v in row.items() if k not in ['certificate','residual']},flush=True)
(HERE/'search.json').write_text(json.dumps(records,indent=2)+'\n')
