# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Supplementary same-field multiplicative identities for finite descent."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json
import sympy as s
P=Path(__file__).resolve().parent
D=json.loads((P/'qbar-pole-difference.json').read_text())
T=json.loads((P/'qbar-full-finite.json').read_text())
M=json.loads((P/'qbar-fiber-metadata.json').read_text())
u,v,a=s.symbols('u v a');q=u*(1-u-v)/v
expr=lambda z:s.sympify(z,locals={'u':u,'v':v})
shared=json.loads((P/'qbar-shared-fiber-relation.json').read_text())
assert set(shared['relation'])=={'R1','R4','R5'}
assert all(row['exact_remainder_zero'] for row in shared['relation'].values())
proof={}
for i,numerator,denominator in ((15,(a+1)**2*(a+u),a*a),(16,(a+1)*(a+u)**2,a)):
 S=expr(M['polynomial'][str(i)]['S']['expression'])
 modulus=s.Poly(a*a-S*a-q,a,domain=s.QQ.frac_field(u,v))
 num=s.Poly(numerator,a,domain=modulus.domain)
 den=s.Poly(denominator,a,domain=modulus.domain)
 result=(num*s.invert(den,modulus)).rem(modulus)
 assert result.degree()==0,result
 H=s.factor(result.as_expr())
 proof[str(i)]={'identity':str(numerator)+' = ('+str(H)+')*('+str(denominator)+')',
                'rational_value':str(H),'exact_remainder_zero':True}
 print(i,H)
relations=[
 {'A17':F(-1,6),'A18':F(-1,2),'B17':F(1,3),'B18':F(1)},
 {'A15':F(-2),'B15':F(2),'C15':F(1)},
 {'A16':F(-1,2),'B16':F(1,2),'C16':F(1)},
 {'A17':F(-2,3),'B17':F(1,3),'C17':F(1)},
 {'A17':F(1,2),'A18':F(-1,2),'B17':F(-1),'C18':F(1)},
]
mean={k:{a:F(b) for a,b in row.items()} for k,row in D['generator_projection'].items()}
reduction={}
for row in relations:
 solved=next(reversed(row));assert row[solved]==1
 result=defaultdict(F)
 for label,value in row.items():
  for k,c in mean[label].items():result[k]+=value*c
  if label!=solved:result[label]-=value
 reduction[solved]={k:c for k,c in result.items() if c}
index={label:i for i,label in enumerate(T['label'])}
images={i:{index[k]:v for k,v in reduction.get(label,{label:F(1)}).items()} for i,label in enumerate(T['label'])}
output={'scope':'Full source descent after five same-field log relations',
        'proof_15_16':proof,'shared_proof':'qbar-shared-fiber-relation.json','all_five_identities_proved':True,'relation':[{k:str(c) for k,c in row.items()} for row in relations],
        'reduction':{label:{k:str(c) for k,c in row.items()} for label,row in reduction.items()},
        'sector':{}}
for name,info in T['sector'].items():
 result=defaultdict(F)
 for word,c in info['symbol']:
  for terms in product(*(images[i].items() for i in word)):
   target=tuple(k for k,c in terms);value=F(c)
   for _,z in terms:value*=z
   result[target]+=value
 result={word:c for word,c in result.items() if c}
 non=sum(any(not T['label'][i].startswith('k') and T['label'][i]!='delta' for i in word) for word in result)
 print('sector',name,'words',len(result),'algebraic words',non)
 output['sector'][name]={'words':len(result),'algebraic_words':non,
                         'symbol':[[[T['label'][i] for i in word],str(c)] for word,c in sorted(result.items())]}
norm=json.loads((P/'qbar-norm-finite.json').read_text())
variables=s.symbols('u v delta')
def canonical(text):
 return str(s.Poly(s.sympify(text,locals=dict(zip(('u','v','delta'),variables))),*variables).monic().as_expr())
factor={k:canonical(row['polynomial']) for k,row in D['factor_registry'].items()}
factor['delta']='delta'
norm_basis=[canonical(text) for text in norm['factor_basis']]
for name in ('A','B'):
 actual={tuple(factor[i] for i in word):F(c) for word,c in output['sector'][name]['symbol']}
 expected={tuple(norm_basis[i] for i in word):F(c) for word,c in norm['sector'][name]['symbol']}
 assert actual==expected
 output['sector'][name]['exact_norm_match']=True
 output['sector'][name]['support']=sorted({i for word,c in output['sector'][name]['symbol'] for i in word})
(P/'qbar-additional-pole-relation.json').write_text(json.dumps(output,indent=2)+'\n')
