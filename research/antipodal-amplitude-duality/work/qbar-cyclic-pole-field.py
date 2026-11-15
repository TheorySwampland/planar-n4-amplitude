# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Joint square-class field of the three cyclic quadratic-pole alphabets."""
from collections import defaultdict
from pathlib import Path
import json
import sympy as sp

HERE=Path(__file__).resolve().parent
u,v,x,r=sp.symbols('u v x r')
w=1-u-v
q=u*w/v
metadata=json.loads((HERE/'qbar-fiber-metadata.json').read_text())
polynomial={int(i):sp.sympify(a['monic_polynomial']) for i,a in metadata['polynomial'].items()}
discriminant={int(i):sp.sympify(a['discriminant']['expression']) for i,a in metadata['polynomial'].items()}
substitution=({u:u,v:v},{u:v,v:w},{u:w,v:u})


def square_class(value):
    numerator,denominator=sp.fraction(sp.cancel(value))
    result=set()
    for part in (numerator,denominator):
        for factor,power in sp.factor_list(part,u,v)[1]:
            if power%2:
                result.symmetric_difference_update([str(sp.Poly(factor,u,v).monic().as_expr())])
    return frozenset(result)


classes={f'{cycle}:{index}':square_class(value.subs(change,simultaneous=True))
         for cycle,change in enumerate(substitution) for index,value in discriminant.items()}
columns=sorted(set().union(*classes.values()))
row={}
dependence=[]
for key,factors in classes.items():
    bits=sum(1<<columns.index(factor) for factor in factors)
    combination={key}
    while bits:
        pivot=bits.bit_length()-1
        if pivot not in row:
            row[pivot]=(bits,combination)
            break
        old,labels=row[pivot]
        bits^=old
        combination^=labels
    if not bits:
        dependence.append(sorted(combination))
group=defaultdict(list)
for key,factors in classes.items():
    group[factors].append(key)
assert len(row)==13
assert len(group)==13

base_indices=(12,13,14,15,16,17)
spans=[]
for cycle in range(3):
    span={}
    for mask in range(64):
        factors=frozenset()
        label=[]
        for bit,index in enumerate(base_indices):
            if mask>>bit&1:
                factors=factors^classes[f'{cycle}:{index}']
                label.append(index)
        assert factors not in span
        span[factors]=label
    spans.append(span)
witness_factor=str(u*v-4*u-v)
witness_column=columns.index(witness_factor)
witness_action={key:int(witness_factor in factors) for key,factors in classes.items()}
assert {key for key,value in witness_action.items() if value}=={'0:13'}

intersection=set(spans[0])&set(spans[1])&set(spans[2])
assert intersection=={frozenset(),classes['0:12']}

C=v*(x+u)/(w-v*x)
transformed=polynomial[16].subs(substitution[1],simultaneous=True).subs(x,C)
quotient=sp.factor(sp.cancel(transformed/polynomial[15]))
assert not sp.cancel(quotient*(w-v*x)**2).has(x)
gram=sp.cancel(C.subs(x,r)-v*r/w)
assert sp.rem(sp.fraction(gram)[0],r*r+q,r)==0

output={
    'scope':'Exact square classes of cyclic longitudinal-pole fields; no tensor cancellation asserted',
    'class_convention':'Nonzero algebraic constants are quotiented from square classes',
    'factor':columns,
    'row':{key:[int(factor in factors) for factor in columns] for key,factors in classes.items()},
    'joint_rank':len(row),
    'fiber13_character_witness':{
        'irreducible_factor':witness_factor,
        'valuation_parity_on_discriminant':witness_action,
        'automorphism':'Flip original fiber13 roots and fix all other original and cyclic quadratic roots',
        'consequence':'The original fiber13 character is absent from the joint compositum of cyclic edges1 and2'},
    'joint_extension_degree':2**len(row),
    'equal_class_group':list(group.values()),
    'dependence':dependence,
    'original_span_membership':{key:spans[0].get(factors) for key,factors in classes.items()},
    'triple_intersection_class':[sorted(factors) for factors in sorted(intersection,key=lambda a:len(a))],
    'triple_intersection':'The Gram quadratic field alone',
    'shared_fiber_map':{'identity':'p16(v,w;C(x))=ratio*p15(u,v;x)',
                        'C':str(C),'ratio':str(quotient)},
    'Gram_root_map':'r(v,w)=v*r(u,v)/w, compatible with C(r)',
}
(HERE/'qbar-cyclic-pole-field.json').write_text(json.dumps(output,indent=2)+'\n')
print({'rank':len(row),'degree':2**len(row),'equal_class_group':list(group.values()),'shared_ratio':str(quotient)})
