"""Uniform mixed-coefficient proof: analytic tail plus finite directed intervals.

The only finite region checked is forced by the proved tail bound. First-index
one is covered by the already established first-normal-family theorem.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib,itertools,json
from pathlib import Path
import sys
import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'hpl-certificate'))
from common import interval,ZBOUNDS
SOURCE=HERE/'radial.json'
raw=json.loads(SOURCE.read_text())['function']['minus_E3']
terms={w:sp.sympify(c) for w,c in raw.items() if '1'in w and '2'in w}
q=sp.Symbol('z2');s=sp.Symbol('z3');r=2*q*q/5
flip=lambda w:w.translate(str.maketrans('12','21'))
assert all(sp.expand(c-terms.get(flip(w),0))==0 for w,c in terms.items())

# Replace each negative word's convergent tail by its endpoint value.
endpoint={'01':q,'001':s,'011':s,'0001':r,'0011':r/4,'0101':3*r/4,'0111':r}
reduced={w:c for w,c in terms.items() if '0'not in w}
tail_gap=[]
positive_zero=[]
for word,c in terms.items():
    if '0'not in word:continue
    lo,hi=interval(c)
    if lo>=0:
        positive_zero.append({'word':word,'coefficient':str(c)})
        continue
    assert hi<0,(word,c)
    cut=word.index('0');prefix,tail=word[:cut],word[cut:]
    assert prefix and prefix[-1]!='0' and set(tail)-{'0'}<=set(prefix)
    M=endpoint[tail.replace('2','1')]
    reduced[prefix]=sp.expand(reduced.get(prefix,0)+c*M)
    tail_gap.append({'coefficient':str(-c),'prefix':prefix,'tail':tail,'endpoint':str(M)})

# Product H_{1^p}(x)H_{1^q}(y) expands into all binary shuffles once.
LOWER={}
for (ones,twos),c in { (1,1):-11*q*q/40,(2,1):-3*s/4,(1,2):-3*s/4,
                       (2,2):-q/4,(4,2):sp.Rational(3,8),(2,4):sp.Rational(3,8)}.items():
    for letters in itertools.product('12',repeat=ones+twos):
        if letters.count('1')==ones:LOWER[''.join(letters)]=c
residual={}
for word in set(reduced)|set(LOWER):
    c=sp.expand(reduced.get(word,0)-LOWER.get(word,0))
    assert interval(c)[0]>=0,(word,c)
    if c!=0:residual[word]=str(c)

H31=sum(Q(1,k)for k in range(1,32));H255=sum(Q(1,k)for k in range(1,256))
assert H31>4 and H255>6
Kedge=sp.Rational(37,16)-5*q/8-7*s/8-11*q*q/240
Kbulk=2-5*q/8-3*s/8-11*q*q/640
assert interval(Kedge)[0]>0 and interval(Kbulk)[0]>0
print('Analytic covered-tail identity and uniform threshold constants certified.',flush=True)

IMAX,JMAX=255,31
SCALE=10**60

def ceildiv(a,b):return -((-a)//b)

def scaled_interval(c):
    lo,hi=interval(c)
    return (lo.numerator*SCALE//lo.denominator,
            ceildiv(hi.numerator*SCALE,hi.denominator))

@lru_cache(None)
def word_interval(word):
    lo=[[0]*(JMAX+1)for _ in range(IMAX+1)]
    hi=[[0]*(JMAX+1)for _ in range(IMAX+1)]
    if not word:
        lo[0][0]=hi[0][0]=SCALE
        return lo,hi
    pl,pu=word_interval(word[1:])
    if word[0]=='0':
        assert pl[0][0]==pu[0][0]==0
        for i in range(IMAX+1):
            for j in range(JMAX+1):
                if i+j:
                    lo[i][j]=pl[i][j]//(i+j)
                    hi[i][j]=ceildiv(pu[i][j],i+j)
    elif word[0]=='1':
        for j in range(JMAX+1):
            a=b=0
            for i in range(1,IMAX+1):
                a+=pl[i-1][j];b+=pu[i-1][j]
                lo[i][j]=a//(i+j);hi[i][j]=ceildiv(b,i+j)
    else:
        for i in range(IMAX+1):
            a=b=0
            for j in range(1,JMAX+1):
                a+=pl[i][j-1];b+=pu[i][j-1]
                lo[i][j]=a//(i+j);hi[i][j]=ceildiv(b,i+j)
    return lo,hi

positions=[(i,j)for j in range(2,JMAX+1)for i in range(j,IMAX+1)]
assert len(positions)==7185
lower=[0]*len(positions);upper=[0]*len(positions)
for count,(word,c)in enumerate(terms.items(),1):
    cl,cu=scaled_interval(c)
    wl,wu=word_interval(word)
    assert cl>=0 or cu<=0
    for k,(i,j)in enumerate(positions):
        if cl>=0:
            lower[k]+=cl*wl[i][j]//SCALE
            upper[k]+=ceildiv(cu*wu[i][j],SCALE)
        else:
            lower[k]+=cl*wu[i][j]//SCALE
            upper[k]+=ceildiv(cu*wl[i][j],SCALE)
    if count%50==0:print('Accumulated',count,'of',len(terms),'mixed words.',flush=True)

bad=[(i,j,lo,hi)for(i,j),lo,hi in zip(positions,lower,upper)if lo<=0]
assert not bad,bad[:10]
minimum=min(range(len(positions)),key=lambda k:lower[k])
record={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'claim':'all [x^i y^j](-E3(1-x,1-y,1)) are strictly positive for i,j>=1',
        'boundary_reference':'strip-proof.md: all coefficients with min(i,j)=1',
        'tail':{'covered_tail_gap':tail_gap,'positive_zero_word':positive_zero,'positive_binary_residual':residual,
                'edge_region':'max(i,j)>=256 and min(i,j)>=2','bulk_region':'min(i,j)>=32',
                'H31':str(H31),'H255':str(H255),'Kedge':str(Kedge),'Kedge_lower':str(interval(Kedge)[0]),
                'Kbulk':str(Kbulk),'Kbulk_lower':str(interval(Kbulk)[0])},
        'finite':{'scale':str(SCALE),'region':'2<=j<=31 and j<=i<=255; symmetry covers transposed region',
                  'count':len(positions),'enclosure':[[i,j,str(lo),str(hi)]for(i,j),lo,hi in zip(positions,lower,upper)],
                  'minimum_lower_at':list(positions[minimum]),'minimum_lower_scaled':str(lower[minimum])},
        'zeta_bounds':{str(z):[str(a),str(b)]for z,(a,b)in ZBOUNDS.items()}}
(HERE/'uniform-certificate.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'certified':True,'finite_count':len(positions),'minimum_lower_at':positions[minimum],
                  'minimum_lower_decimal':lower[minimum]/SCALE,'Kedge_lower_decimal':float(interval(Kedge)[0]),
                  'Kbulk_lower_decimal':float(interval(Kbulk)[0]),'word_cache_count':word_interval.cache_info().currsize},indent=2))
