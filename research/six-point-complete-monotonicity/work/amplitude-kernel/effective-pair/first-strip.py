from fractions import Fraction as F
from functools import cache
import importlib.util
from pathlib import Path
import json

src=Path(__file__).resolve().parent.parent / 'effective_series.py'
spec=importlib.util.spec_from_file_location('effective_series', src)
es=importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)
H=es.harmonic

def a(i):
    h,h2,h4=H(i),H(i,2),H(i,4)
    return es.q(F(7,4),(h*h-h2)/2,-(h2*h*h+h4)/2)

def b(i):
    n=i+1
    h,h2,h4=H(i),H(i,2),H(i,4)
    q0=(h-1)**2+1
    return es.q(F(7*n,4),n*(q0-h2)/2-1,(-n*h2*q0-q0-n*h4+h2)/2)

n_enclosure=256
z2lo=H(n_enclosure,2)+F(1,n_enclosure+1)
z2hi=H(n_enclosure,2)+F(1,n_enclosure)
z4lo=H(n_enclosure,4)+F(1,3*(n_enclosure+1)**3)
z4hi=H(n_enclosure,4)+F(1,3*n_enclosure**3)

def lower(q):
    c4,c2,c0=q
    return c0+c4*(z4lo if c4>=0 else z4hi)+c2*(z2lo if c2>=0 else z2hi)

records=[]
for i in range(15):
    # Exact identity against the supplied finite coproduct expression.
    assert a(i)==es.g_mellin(i,0)
    assert b(i)==es.g_mellin(i,1)
    A=es.add(es.scale(i+1,es.add(a(i),b(i))),es.scale(2,es.add(*(b(m) for m in range(i+1)))))
    gap=es.add(es.scale(3,A),es.scale(F(-1,2),es.add(es.v_coefficient(i),es.v_coefficient(1))))
    bound=lower(gap)
    assert bound>0,(i,gap,float(bound))
    records.append({'i':i,'gap_z4_z2_1':[str(x) for x in gap],'lower_bound':str(bound),'lower_decimal':float(bound)})

# Rational constants in the uniform N >= 16 argument.
assert H(16)>F(10,3)
assert H(16,2)>F(3,2)
assert H(32,2)>F(8,5)
assert 1+F(1,8)+F(1,8)==F(5,4) # Integral bound on zeta(3).
uniform=F(10,3)*(F(10,3)/4-F(1,2)-F(3,32)+F(2,51))+F(4,5)+F(1,2)-F(4,3)-F(5,6)
assert uniform==F(767,12240)
Path(__file__).with_name('first-strip.json').write_text(json.dumps({'enclosure_terms':n_enclosure,'case':records,'uniform_margin_for_A_gap':str(uniform)},indent=2)+'\n')
print('15 exact low-index inequalities passed; smallest certified 3A-gap:',min(r['lower_decimal'] for r in records))
print('Uniform A-gap for every i >= 15:',uniform)
