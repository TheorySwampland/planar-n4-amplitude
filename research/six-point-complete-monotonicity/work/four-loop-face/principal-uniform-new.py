"""Certify all mixed coefficients of the four-loop principal tensor.

The infinite index quadrant is covered by one bulk region, fourteen infinite
strips, and forty-nine exact corner coefficients. All arithmetic is rational.
"""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
import json,time,sys,hashlib
from pathlib import Path
import sympy as sp
from principal_mzv import known as MZV
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import ZBOUNDS,interval as zeta_interval
@lru_cache(None)
def stuffle(a,b):
 if not a:return {b:1}
 if not b:return {a:1}
 out=defaultdict(int)
 for tail,c in stuffle(a[1:],b).items():out[(a[0],)+tail]+=c
 for tail,c in stuffle(a,b[1:]).items():out[(b[0],)+tail]+=c
 for tail,c in stuffle(a[1:],b[1:]).items():out[(a[0]+b[0],)+tail]+=c
 return dict(out)

@lru_cache(None)
def regularize(indices):
 """Return dict (H1power, convergent indices)-> rational coefficient."""
 if not indices:return {(0,()):sp.S.One}
 if indices==(1,):return {(1,()):sp.S.One}
 if indices[0]>1:return {(0,indices):sp.S.One}
 out=defaultdict(lambda:sp.S.Zero)
 rest=indices[1:];product=stuffle((1,),rest);factor=product[indices]
 for (power,tail),c in regularize(rest).items():out[(power+1,tail)]+=c/factor
 for other,m in product.items():
  if other==indices:continue
  for key,c in regularize(other).items():out[key]-=sp.Rational(m,factor)*c
 return {key:c for key,v in out.items()if(c:=sp.expand(v))!=0}

def composition(word):return tuple(len(z)+1 for z in word[:-1].split('1'))

h,k,H,K,ri,rj=sp.symbols('h k H K ri rj')
source=json.loads((HERE/'normal-family-principal-tensor.json').read_text())['term']

def normalized(word,var,tag,inverse):
 comp=composition(word)
 return inverse**(comp[0]-1)*sum(c*var**p*(sp.Symbol(tag+'_'.join(map(str,t)))if t else 1)for(p,t),c in regularize(comp[1:]).items())

start=time.monotonic()
P=sp.expand(sum(sp.sympify(row['coefficient'])*normalized(row['x'],h,'a',ri)*normalized(row['y'],k,'b',rj)for row in source))
admissible={v:tuple(map(int,str(v)[1:].split('_')))for v in P.free_symbols if str(v).startswith(('a','b'))}
tail_symbol={v:sp.Symbol('t'+str(v))for v in admissible}
T=sp.expand(P.subs({v:MZV[ind]-tail_symbol[v]for v,ind in admissible.items()},simultaneous=True))
print('prepared',time.monotonic()-start,'terms',len(sp.Add.make_args(T)),flush=True)

@lru_cache(None)
def harmonic(cutoff,indices):
 if not indices:return Q(1)
 if cutoff==0:return Q(0)
 return harmonic(cutoff-1,indices)+harmonic(cutoff-1,indices[1:])/Q(cutoff)**indices[0]

MZV_BOUNDS={ind:zeta_interval(value)for ind,value in MZV.items()}

def bound_polynomial(expr,bounds):
 variables=sorted(expr.free_symbols,key=str)
 if not variables:return Q(expr),Q(expr)
 lo=hi=Q(0)
 for powers,coefficient in sp.Poly(expr,*variables).terms():
  c=Q(coefficient);a=b=Q(1)
  for variable,power in zip(variables,powers):
   if power:
    l,u=bounds[variable];assert l>=0,(variable,l)
    a*=l**power;b*=u**power
  if c>=0:lo+=c*a;hi+=c*b
  else:lo+=c*b;hi+=c*a
 return lo,hi

def bulk(lower):
 lower_h=harmonic(lower-1,(1,))
 bounds=dict(ZBOUNDS)
 bounds[ri]=bounds[rj]=(Q(0),Q(1,lower))
 for v,ind in admissible.items():
  _,upper=MZV_BOUNDS[ind]
  bounds[tail_symbol[v]]=(Q(0),upper-harmonic(lower-1,ind))
 poly=sp.Poly(sp.expand(T.subs({h:sp.Rational(lower_h)+H,k:sp.Rational(lower_h)+K})),H,K)
 result=[];coefficients=[]
 for powers,c in poly.terms():
  lo,hi=bound_polynomial(c,bounds)
  coefficients.append({'power':list(powers),'lower':str(lo),'upper':str(hi)})
  if lo<0:result.append((powers,float(lo),float(hi)))
 print('bulk',lower,'negative',result,'time',time.monotonic()-start,flush=True)
 return {'region':'bulk','lower_index':lower,'success':not result,'coefficient':coefficients}

def strip(fixed,axis,lower):
 cutoff=fixed-1
 substitutions={}
 for v,ind in admissible.items():
  if str(v).startswith(axis):substitutions[v]=sp.Rational(harmonic(cutoff,ind))
  else:substitutions[v]=MZV[ind]-tail_symbol[v]
 if axis=='a':substitutions.update({h:sp.Rational(harmonic(cutoff,(1,))),ri:sp.Rational(1,fixed),k:sp.Rational(harmonic(lower-1,(1,)))+K});variable=K;inverse=rj
 else:substitutions.update({k:sp.Rational(harmonic(cutoff,(1,))),rj:sp.Rational(1,fixed),h:sp.Rational(harmonic(lower-1,(1,)))+H});variable=H;inverse=ri
 poly=sp.Poly(sp.expand(P.subs(substitutions,simultaneous=True)),variable)
 bounds=dict(ZBOUNDS);bounds[inverse]=(Q(0),Q(1,lower))
 for v,ind in admissible.items():
  if not str(v).startswith(axis):bounds[tail_symbol[v]]=(Q(0),MZV_BOUNDS[ind][1]-harmonic(lower-1,ind))
 bad=[];coefficients=[]
 for powers,c in poly.terms():
  lo,hi=bound_polynomial(c,bounds)
  coefficients.append({'power':list(powers),'lower':str(lo),'upper':str(hi)})
  if lo<0:bad.append((powers,float(lo),float(hi)))
 print('strip',axis,fixed,'lower',lower,'negative',bad,flush=True)
 return {'region':'strip','fixed_axis':axis,'fixed_index':fixed,'lower_free_index':lower,'success':not bad,'coefficient':coefficients}

def finite(i,j):
 expr=sp.S.Zero
 for row in source:
  a=composition(row['x']);b=composition(row['y'])
  ca=Q(i)**(1-a[0])*harmonic(i-1,a[1:]);cb=Q(j)**(1-b[0])*harmonic(j-1,b[1:])
  expr+=sp.sympify(row['coefficient'])*sp.Rational(ca*cb)
 expr=sp.expand(expr);lo,hi=zeta_interval(expr)
 return {'index':[i,j],'exact_normalized_coefficient':str(expr),'lower':str(lo),'upper':str(hi),'success':lo>0}


if __name__=='__main__':
 lower=8
 regions=[bulk(lower)]
 for axis in ['a','b']:
  for fixed in range(1,lower):regions.append(strip(fixed,axis,lower))
 corner=[finite(i,j)for i in range(1,lower)for j in range(1,lower)]
 success=all(row['success']for row in regions+corner)
 print('all regions',success,'cornerbad',[row['index']for row in corner if not row['success']],flush=True)
 assert success, 'The harmonic-region certificate did not close.'
 report={'source_sha256':hashlib.sha256((HERE/'normal-family-principal-tensor.json').read_bytes()).hexdigest(),'success':success,'bulk_lower_index':lower,'region':regions,'corner':corner,'arithmetic':'exact rational polynomial and interval arithmetic; exact finite harmonic sums; rational integral-test zeta bounds'}
 if success:
  constant_bounds=[Q(row['lower'])for region in regions for row in region['coefficient']if all(p==0 for p in row['power'])]+[Q(row['lower'])for row in corner]
  minimum=min(constant_bounds);reserve=Q((1000*minimum.numerator)//minimum.denominator,1000)
  assert reserve>0
  report['normalized_reserve']=str(reserve);report['minimum_exact_lower_bound']=str(minimum)
  print('uniform reserve',reserve,flush=True)
 (HERE/'principal-uniform-new.json').write_text(json.dumps(report,indent=2)+'\n')
 bulk_rows=[]
 for row in regions[0]['coefficient']:
  lo=Q(row['lower'])
  simple=lo if lo.denominator<=10**6 else Q((10**6*lo.numerator)//lo.denominator,10**6)
  bulk_rows.append({'power':row['power'],'coefficient':str(lo),'simple_lower_coefficient':str(simple)})
 bulk_reserve={'region':'i,j>=8','normalization':'i*j*[x^i*y^j]S4 >= Q(X,Y)','X':'H_(i-1)-363/140','Y':'H_(j-1)-363/140','polynomial':bulk_rows,'source_certificate':'principal-uniform-new.json','rounding':'coefficient is the exact rational interval lower endpoint; simple_lower_coefficient preserves small-denominator endpoints or rounds downward to denominator 1000000.'}
 (HERE/'principal-bulk-reserve.json').write_text(json.dumps(bulk_reserve,indent=2)+'\n')
