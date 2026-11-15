# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Evaluate each symbol slot's dlog in a separate multiquadratic algebra.

Exact nonzero coefficients prove nonzero tensors despite an incomplete log
presentation. Zero is only a finite evaluation result, not a zero proof.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import lcm
from itertools import product
import json
import time
import sympy as s

P=Path(__file__).resolve().parent
u,v=s.symbols('u v')
T=json.loads((P/'qbar-full-finite.json').read_text())
D=json.loads((P/'qbar-pole-difference.json').read_text())
M=json.loads((P/'qbar-fiber-metadata.json').read_text())
labels=T['label']
active=set(i for info in T['sector'].values() for word,c in info['symbol'] for i in word)
expr=lambda z:s.sympify(z,locals={'u':u,'v':v})
S={i:expr(M['polynomial'][str(i)]['S']['expression']) for i in range(13,19)}
Delta={i:expr(M['polynomial'][str(i)]['discriminant']['expression']) for i in range(13,19)}
B=expr(M['shared_quadratic_extension']['B']['expression'])
char={i:1<<(min(i,17)-13) for i in range(13,19)}

def mul(a,b,square):
 out=defaultdict(F)
 for i,x in a.items():
  for j,y in b.items():
   c=x*y
   overlap=i&j
   while overlap:
    bit=overlap&-overlap
    c*=square[bit]
    overlap-=bit
   out[i^j]+=c
 return {k:c for k,c in out.items() if c}

def sub(a,b):
 out=defaultdict(F,a)
 for k,c in b.items():out[k]-=c
 return {k:c for k,c in out.items() if c}

def inverse(a,square):
 bits=[]
 support=0
 for k in a:support|=k
 while support:
  bit=support&-support;bits.append(bit);support-=bit
 norm=dict(a); numerator={0:F(1)}
 for signs in range(1,1<<len(bits)):
  mask=sum(bit for j,bit in enumerate(bits) if signs>>j&1)
  conj={k:c*(-1 if (k&mask).bit_count()%2 else 1) for k,c in a.items()}
  numerator=mul(numerator,conj,square)
  norm=mul(norm,conj,square)
 assert set(norm)=={0},norm
 return {k:c/norm[0] for k,c in numerator.items()}

point=[{u:s.Rational(a,b),v:s.Rational(c,d)} for a,b,c,d in ((2,9,3,11),(3,10,2,7),(1,7,3,8),(2,13,4,17),(5,19,2,11))]
images=[]
denoms=[]
for slot,pt in enumerate(point):
 def value(z):
  y=s.cancel(z.subs(pt,simultaneous=True));assert y.is_Rational
  return F(int(y.p),int(y.q))
 direction = slot+2
 def diff(z): return s.diff(z,u)+direction*s.diff(z,v)
 square={char[i]:value(Delta[i]) for i in range(13,18)}
 a={}; derivative={}
 for i in range(13,19):
  ratio=value(B) if i==18 else F(1)
  a[i]={0:value(S[i])/2,char[i]:ratio/2}
  derivative[i]={0:value(diff(S[i]))/2,char[i]:ratio*value(diff(Delta[i])/Delta[i])/4}
 image={}
 for j in active:
  label=labels[j]
  if label=='delta':z={}
  elif label.startswith('k'):
   f=expr(D['factor_registry'][label]['polynomial'])
   z={0:value(diff(f)/f)}
  elif label[0] in 'ABC' and label[1:].isdigit():
   i=int(label[1:]);arg=dict(a[i]);der=dict(derivative[i])
   if label[0]=='B':arg[0]+=1
   elif label[0]=='C':arg[0]+=value(u);der[0]+=1
   z=mul(der,inverse(arg,square),square)
  elif label.startswith('Z'):
   i,k=map(int,label[1:].split('_'))
   z=mul(sub(derivative[i],derivative[k]),inverse(sub(a[i],a[k]),square),square)
  else:raise ValueError(label)
  image[j]={k:c for k,c in z.items() if c}
 den=lcm(*(c.denominator for z in image.values() for c in z.values()))
 images.append({j:{k:int(c*den) for k,c in z.items()} for j,z in image.items()})
 denoms.append(den)
 print('slot',slot,'image support',sum(map(len,images[-1].values())),'denominator digits',len(str(den)),flush=True)

record={'scope':'Exact dlog evaluation in separate slot algebras; zero values alone do not prove zero tensors',
        'character_bit':{str(i):char[i] for i in range(13,19)},
        'point':[{str(k):str(z) for k,z in pt.items()} for pt in point],
        'operator':'partial_u+(slot+2)*partial_v in each separate slot (slot zero based)',
        'sector':{}}
algebraic=[j for j in active if not labels[j].startswith('k') and labels[j]!='delta']
characters=sorted({c for image in images for row in image.values() for c in row if c})
matrix=s.Matrix([[s.Rational(image[j].get(c,0),den) for j in algebraic]
                 for image,den in zip(images,denoms) for c in characters])
record['nontrivial_dlog_rank']=matrix.rank()
record['candidate_relation_modulo_rational_mean']=[
    {labels[j]:str(c) for j,c in zip(algebraic,vector) if c}
    for vector in matrix.nullspace()]
start=time.monotonic()
for name,info in T['sector'].items():
 common=lcm(*(F(c).denominator for word,c in info['symbol']))
 out=defaultdict(int)
 for word,c in info['symbol']:
  coefficient=int(F(c)*common)
  for terms in product(*(images[i][j].items() for i,j in enumerate(word))):
   target=0;value=coefficient
   for character,cc in terms:
    target=(target<<5)|character;value*=cc
   out[target]+=value
 out={k:c for k,c in out.items() if c}
 non={k:c for k,c in out.items() if k}
 total=common
 for z in denoms:total*=z
 def unpack(k):
  return [(k>>(5*(4-i)))&31 for i in range(5)]
 rows=[[unpack(k),str(F(c,total))] for k,c in sorted(non.items())]
 record['sector'][name]={'nontrivial_character_words':len(non),'nontrivial_symbol_evaluation':rows,
                         'rational_evaluation':str(F(out.get(0,0),total))}
 print(name,'nontrivial',len(non),'seconds',time.monotonic()-start,flush=True)
 if rows:print('first',rows[0],flush=True)
(P/'qbar-character-evaluation.json').write_text(json.dumps(record,indent=2)+'\n')
