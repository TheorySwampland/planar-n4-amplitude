"""Verify the finite symbolic certificate; no LP or coefficient cutoff is used."""
from collections import Counter
from fractions import Fraction
import hashlib
import json

import sympy as sp

from common import HERE, SOURCE, dominates, interval, parse_data


def check_rule(edge):
    inputs=[(w,Fraction(c)) for w,c in edge['input']]
    target=edge['output']
    rule=edge['rule']
    if rule=='dominance':
        return len(inputs)==1 and inputs[0][1]==1 and dominates(inputs[0][0],target)
    if rule=='lift':
        if len(inputs)!=2 or any(c!=1 for w,c in inputs):
            return False
        prefix=target[:target.rfind('1',0,len(target)-1)+1]
        if not target.startswith(prefix) or set(target[len(prefix):-1])-{'0'} or not target.endswith('1'):
            return False
        m=len(inputs[0][0])-len(prefix)
        return m>=2 and {w for w,c in inputs}=={prefix+'0'*(m-1)+'1',prefix+'1'+'0'*(m-2)+'1'}
    if rule=='last-zero':
        if len(inputs)!=1:
            return False
        word,coefficient=inputs[0]
        for pos in range(len(target)):
            prefix,suffix=target[:pos],target[pos:]
            if suffix.startswith('0') and set(suffix[1:])=={'1'} and len(suffix)>2:
                d=len(suffix)-1
                if word==prefix+'1'*(d-1)+'01' and coefficient==Fraction(1,d):
                    return True
        return False
    if rule=='three-term':
        if not target.endswith('011'):
            return False
        prefix=target[:-3]
        return dict(inputs)=={prefix+'001':Fraction(5,3),prefix+'101':Fraction(1,3)}
    return False


bundle=json.loads((HERE/'certificate.json').read_text())
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==bundle['source_sha256']
original={key:value for key,value in parse_data().items() if key[0] in [4,5]}
assert {tuple(row['label']) for row in bundle['result']}==set(original)
counts=Counter()
for row in bundle['result']:
    key=tuple(row['label'])
    reconstructed={w:sp.sympify(c) for w,c in row['residual'].items()}
    for c in reconstructed.values():
        assert interval(c)[0]>=0,(key,'residual',c)
    for edge in row['certificate']:
        assert check_rule(edge),(key,edge)
        amount=sp.sympify(edge['amount'])
        assert interval(amount)[0]>=0,(key,'allocation',amount)
        for w,c in edge['input']:
            reconstructed[w]=reconstructed.get(w,sp.S.Zero)+sp.Rational(c)*amount
        w=edge['output']
        reconstructed[w]=reconstructed.get(w,sp.S.Zero)-amount
        counts[edge['rule']]+=1
    for word in set(original[key])|set(reconstructed):
        assert sp.expand(original[key].get(word,0)-reconstructed.get(word,0))==0,(key,word)
summary={'certified_function_count':len(original),'source_sha256':bundle['source_sha256'],'allocation_count':sum(counts.values()),'rule_count':dict(counts),'method':'exact symbolic identity; rational zeta enclosures; proven coefficientwise rules; no Taylor cutoff'}
(HERE/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
