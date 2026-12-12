"""Exact finite-defect line coefficient classification and curvature obstruction."""
from fractions import Fraction as Q
from functools import lru_cache
import hashlib,json
from pathlib import Path
import sys
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval,ZBOUNDS
SOURCE=HERE/'hpl.json';data=json.loads(SOURCE.read_text())
terms={w:sp.sympify(c)for w,c in data['HPL'].items()if w}
tail=json.loads((HERE/'tail.json').read_text())
assert tail['threshold']==6
H255=sum(Q(1,k)for k in range(1,256));assert H255>6
for row in tail['shifted_coefficient']:
    assert interval(sp.sympify(row['coefficient']))[0]>0
N=255;SCALE=10**60
ceildiv=lambda a,b:-((-a)//b)

@lru_cache(None)
def coeff(word):
    lo=[0]*(N+1);hi=[0]*(N+1)
    if not word:
        lo[0]=hi[0]=SCALE;return lo,hi
    a,b=coeff(word[1:])
    if word[0]=='0':
        assert a[0]==b[0]==0
        for n in range(1,N+1):lo[n]=a[n]//n;hi[n]=ceildiv(b[n],n)
    else:
        al=bl=0
        for n in range(1,N+1):
            al+=a[n-1];bl+=b[n-1]
            lo[n]=al//n;hi[n]=ceildiv(bl,n)
    return lo,hi

lower=[0]*(N+1);upper=[0]*(N+1)
for word,c in terms.items():
    wl,wh=coeff(word);cl,ch=interval(c)
    cl=cl.numerator*SCALE//cl.denominator;ch=ceildiv(ch.numerator*SCALE,ch.denominator)
    assert cl>=0 or ch<=0
    for n in range(1,N+1):
        if cl>=0:
            lower[n]+=cl*wl[n]//SCALE;upper[n]+=ceildiv(ch*wh[n],SCALE)
        else:
            lower[n]+=cl*wh[n]//SCALE;upper[n]+=ceildiv(ch*wl[n],SCALE)
negative=list(range(2,9))
assert all(upper[n]<0 if n in negative else lower[n]>0 for n in range(1,N+1))
minimum=min((n for n in range(1,N+1) if n not in negative),key=lambda n:lower[n])
# Every binary HPL ending in1 has every Taylor coefficient in[0,1].
# Therefore absolute amplitude coefficients are bounded by the sum of
# absolute HPL weights, giving an elementary uniform curvature remainder.
weight_bound=sum((max(abs(a),abs(b)) for a,b in (interval(c) for c in terms.values())),Q(0))
R=Q(1,100);start=9
remainder=R**(start-2)*(Q(start*(start-1))/(1-R)+2*start*R/(1-R)**2+2*R*R/(1-R)**3)
curvature_upper=2*Q(upper[2],SCALE)+weight_bound*remainder
assert curvature_upper<0
c2=-sp.Rational(81,40)*sp.Symbol('z2')**3+sp.Rational(33,80)*sp.Symbol('z2')**2+sp.Rational(3,8)*sp.Symbol('z2')*sp.Symbol('z3')+sp.Rational(27,32)*sp.Symbol('z2')-sp.Rational(3,8)*sp.Symbol('z3')**2-sp.Rational(15,16)*sp.Symbol('z5')+sp.Rational(3467,512)
assert interval(c2)[1]<0
@lru_cache(None)
def exact_word_coefficient(word,n):
    if not word:return Q(int(n==0))
    if not n:return Q(0)
    if word[0]=='0':return exact_word_coefficient(word[1:],n)/n
    return sum((exact_word_coefficient(word[1:],k)for k in range(n)),Q(0))/n
exact_low={n:sp.expand(sum(c*sp.Rational(exact_word_coefficient(w,n))for w,c in terms.items()))for n in range(1,9)}
assert sp.expand(exact_low[2]-c2)==0
first_derivative_lower=Q(lower[1],SCALE)+sum((n*Q(lower[n],SCALE)for n in negative),Q(0))
assert first_derivative_lower>0

result={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'claim':'positive-degree Taylor coefficients of E4(1-x,1,1) are negative exactly at degrees2..8 and positive at every other degree','negative_degree':negative,'exact_low_degree':{str(n):str(c)for n,c in exact_low.items()},'first_derivative_uniform_lower_bound':str(first_derivative_lower),'high_derivative_theorem':'Every pure order>=9 has its required sign on0<u<1 since the negative polynomial has degree8','c2_exact':str(c2),'curvature_obstruction':{'range':'0<=x<=1/100, equivalently99/100<=u<=1 withv=w=1','second_derivative_upper_bound':str(curvature_upper),'absolute_HPL_weight_bound':str(weight_bound),'geometric_tail':str(remainder)},'tail':'n>=256 by H_(n-1)>=H255>6 and positive polynomial P(6+t)','H255':str(H255),'finite_scale':str(SCALE),'finite_range':[1,255],'enclosure':[[n,str(lower[n]),str(upper[n])]for n in range(1,N+1)],'minimum_lower_index':minimum,'zeta_bounds':{str(z):[str(a),str(b)]for z,(a,b)in ZBOUNDS.items()}}
(HERE/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'finite_defect_certified':True,'negative_degree':negative,'curvature_upper_decimal':float(curvature_upper),'first_derivative_lower_decimal':float(first_derivative_lower),'finite_count':N,'minimum_lower_index':minimum,'minimum_lower_decimal':lower[minimum]/SCALE,'tail':'all n>=256'},indent=2))
