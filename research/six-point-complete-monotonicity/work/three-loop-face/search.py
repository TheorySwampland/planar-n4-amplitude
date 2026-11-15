"""Explore colored-word coefficient domination for the face mixed series."""
import json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
namespace={'__file__':str(HERE.parent/'hpl-certificate/search.py')}
rules=(HERE.parent/'hpl-certificate/search.py').read_text().split('records=[]')[0]
exec(compile(rules,'<original search definitions>','exec'),namespace)

def composition(w):
    weights=[];colors=[];run=1
    for a in w:
        if a=='0':run+=1
        else:weights.append(run);colors.append(a);run=1
    assert run==1
    return tuple(weights),tuple(colors)

def dominates(a,b):
    if not a or not b:return False
    sa,ca=composition(a);sb,cb=composition(b)
    if ca!=cb:return False
    aa=bb=0
    for x,y in zip(sa,sb):
        aa+=x;bb+=y
        if aa>bb:return False
    return True
namespace['dominates']=dominates
rules=rules[rules.index('def solve('):]
rules=rules.replace("prefix = word[:word.rfind('1', 0, len(word)-1)+1]", "last=word[-1]\n            prefix=word[:max(word.rfind('1',0,len(word)-1),word.rfind('2',0,len(word)-1))+1]")
rules=rules.replace("a = prefix + '0'*(m-1)+'1'", "a=prefix+'0'*(m-1)+last")
rules=rules.replace("b = prefix + '1'+'0'*(m-2)+'1'", "b=prefix+last+'0'*(m-2)+last")
rules=rules.replace("if suffix.startswith('0') and set(suffix[1:]) == {'1'} and len(suffix)>2:", "last=target[-1]\n            if suffix.startswith('0') and set(suffix[1:])=={last} and len(suffix)>2:")
rules=rules.replace("a=prefix+'1'*(d-1)+'01'", "a=prefix+last*(d-1)+'0'+last")
rules=rules.replace("if suffix == '011':", "if suffix=='0'+last+last:")
rules=rules.replace("a,b=prefix+'001',prefix+'101'", "a,b=prefix+'00'+last,prefix+last+'0'+last")
exec(compile(rules,'<colored search>','exec'),namespace)
q=sp.Symbol('z2')
data=json.loads((HERE/'radial.json').read_text())
results={}
for name in ['E2','minus_E3']:
    terms={w:namespace['mp'].mpf(str(sp.sympify(c).subs(q,sp.zeta(2)).evalf(80))) for w,c in data['function'][name].items() if '1' in w and '2' in w}
    result=namespace['solve'](terms,True)
    print(name,{k:v for k,v in result.items() if k not in ['certificate','residual']},flush=True)
    results[name]=result
(HERE/'search.json').write_text(json.dumps(results,indent=2)+'\n')
