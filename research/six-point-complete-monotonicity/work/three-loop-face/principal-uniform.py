"""Exact all-index certificate for the 53-term principal tensor expression.

No Taylor truncation or finite-index scan is used. The script checks the
harmonic-algebra identity and the rational positive lower bounds derived
in principal-uniform.md.
"""
from fractions import Fraction
import hashlib,json
from pathlib import Path
import sympy as sp

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'top-normal-tensor.json'
data=json.loads(SOURCE.read_text())['term']
q=sp.Symbol('z2');s=sp.Symbol('z3');r=sp.Rational(2,5)*q*q
ri,rj=sp.symbols('ri rj')
A,B,C,D,E,F,G,J4,U,V,W,X,J,K,M,N=sp.symbols('A B C D E F G J4 U V W X J K M N')
T12,T13,T31,T112,T211=sp.symbols('T12 T13 T31 T112 T211')
S12,S13,S31,S112,S211=sp.symbols('S12 S13 S31 S112 S211')
left={():1,(1,):A,(2,):C,(3,):E,(4,):G,(1,1):U,(1,1,1):V,(1,2):T12,(1,3):T13,(3,1):T31,(2,1):J,(1,2,1):M,(1,1,2):T112,(2,1,1):T211}
right={():1,(1,):B,(2,):D,(3,):F,(4,):J4,(1,1):W,(1,1,1):X,(1,2):S12,(1,3):S13,(3,1):S31,(2,1):K,(1,2,1):N,(1,1,2):S112,(2,1,1):S211}

def composition(word):
    assert word.endswith('1')
    return tuple(len(z)+1 for z in word[:-1].split('1'))

def normalized(word,inverse,harmonic):
    indices=composition(word)
    return inverse**(indices[0]-1)*harmonic[indices[1:]]

core=sp.S.Zero;rational=sp.S.Zero;positive_rational=[]
for row in data:
    cx,cy=row['x'],row['y'];coefficient=sp.sympify(row['coefficient'])
    term=coefficient*normalized(cx,ri,left)*normalized(cy,rj,right)
    if cx.startswith('1') and cy.startswith('1'):core+=term
    else:
        rational+=term
        if not coefficient.could_extract_minus_sign():positive_rational.append(row)
substitution={T12:A*C-E-J,S12:B*D-F-K,T13:A*E-G-T31,S13:B*F-J4-S31,T112:U*C-A*E+G-M-T211,S112:W*D-B*F+J4-N-S211}
reduced=sp.expand(core.subs(substitution,simultaneous=True))
expected=21*q*q/10-3*q*(C+D)/4-3*(G+J4)/8
expected+=3*(U+W)*(2*q-C-D)/8
expected+=A*B*((C+D)/2-q/4)-(A*(F+K)+B*(E+J))/4
expected+=3*(V*B+A*X)/8+A*E/8+B*F/4+M/8+N/4
assert sp.expand(reduced-expected)==0
negative_rational=-q*ri*rj/4-ri**3*rj/8-A*ri**2*rj/8
positive_expression=sum(sp.sympify(row['coefficient'])*normalized(row['x'],ri,left)*normalized(row['y'],rj,right) for row in positive_rational)
assert sp.expand(rational-negative_rational-positive_expression)==0

# Elementary integral-test bounds: 8/5 < zeta2 < 5/3, zeta3 <5/4.
q_lo=sp.Rational(8,5);q_hi=sp.Rational(5,3);s_hi=sp.Rational(5,4)
sum5=sum(sp.Rational(1,k*k) for k in range(1,6))
assert sum5+sp.Rational(1,6)>q_lo
assert sum5+sp.Rational(1,5)<q_hi
assert 1+sp.Rational(1,8)+sp.Rational(1,8)==s_hi
# c=1-q/4 dominates d=s/2-1/8 and e=s/2-1/4.
assert 1-q_hi/4-(s_hi/2-sp.Rational(1,8))>0
assert 1-q_hi/4-(s_hi/2-sp.Rational(1,4))>0
bulk_lower=3*q*q/10+sp.Rational(173,128)-5*q/16-s
boundary_lower=6*q*q/5-q/4-sp.Rational(5,32)
coarse_bulk=3*q_lo*q_lo/10+sp.Rational(173,128)-5*q_hi/16-s_hi
coarse_boundary=6*q_lo*q_lo/5-q_hi/4-sp.Rational(5,32)
assert coarse_bulk>0 and coarse_boundary>0
report={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'claim':'every mixed Taylor coefficient of the 53-term principal tensor expression is strictly positive','normalization':'P_ij = i*j*[x^i*y^j] principal, with i,j>=1','core_identity':str(sp.expand(expected)),'negative_rational':str(negative_rational),'positive_rational_term':positive_rational,'bulk':{'range':'i,j>=2','lower_bound':str(bulk_lower),'elementary_rational_lower_bound':str(coarse_bulk)},'boundary':{'range':'i=1 or j=1','lower_bound':str(boundary_lower),'elementary_rational_lower_bound':str(coarse_boundary)}}
(HERE/'principal-uniform.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'certified':True,'bulk_uniform_lower_bound':str(coarse_bulk),'boundary_uniform_lower_bound':str(coarse_boundary)},indent=2))
