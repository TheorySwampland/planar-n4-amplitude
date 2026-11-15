# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Classify generic graph-14 chirality patches with d.p1 nonzero.

Only exact cut equations and the physical fixed-gauge numerator are used.
Singular linear-elimination pivots and patch boundary components are excluded.
"""

from pathlib import Path
import json
import sys
import time

import sympy as sp

DIRECTORY = Path(__file__).resolve().parent
B,C,r,s,t,z,x,y = sp.symbols('B C r s t z x y')
PARAMETER = (r,s,t,z)


def det(matrix):
    return sp.expand(matrix[0,0]*matrix[1,1]-matrix[0,1]*matrix[1,0])


def dot(first,second):
    return sp.expand((det(first+second)-det(first)-det(second))/2)


def clean(expression):
    return sp.factor(sp.cancel(sp.together(expression)))


def main():
    started = time.monotonic()
    p1,p2,p3 = sp.Matrix([[1,0],[0,0]]),sp.Matrix([[0,0],[0,1]]),sp.Matrix([[B,C],[B,C]])
    q = p1+p2+p3
    parity_left,parity_right = sp.diag(1,B/C),sp.diag(1,C/B)
    for external in (p1,p2,p3):
        assert parity_left*external.T*parity_right == external
    raw = sp.symbols('a00 a01 a10 a11 b00 b01 b10 b11 c00 c01 c10 c11 d00 d01 d10 d11')
    qa,qb,qc,qd = [sp.Matrix(2,2,raw[i:i+4]) for i in range(0,16,4)]
    parity_qa = parity_left*qa.T*parity_right
    assert all(clean(value)==0 for value in parity_left*parity_qa.T*parity_right-qa)
    assert clean(det(parity_qa)-det(qa)) == 0
    raw_propagators = (qa,qb,qa-qc,qc,qa-qd-p1,-qc+qd+p1,-qb-qd+p2+p3,
                      -qc+p1,qd,qb-p3,-qd+p2,qa+qb,q-qa-qb)
    jacobian = sp.Matrix([det(matrix) for matrix in raw_propagators]).jacobian(raw)
    c_first = sp.Matrix([[r,s],[0,0]])
    d_first = sp.Matrix([[0,0],[t,-s*t/(1-r)]])
    lc_first,tc_first = sp.Matrix([1,0]),sp.Matrix([[r,s]])
    le_first,te_first = sp.Matrix([1-r,t]),sp.Matrix([[1,-s/(1-r)]])
    c_second = sp.Matrix([[1,s],[0,0]])
    d_second = sp.Matrix([[0,t],[0,r]])
    lc_second,tc_second = sp.Matrix([1,0]),sp.Matrix([[1,s]])
    le_second,te_second = sp.Matrix([t-s,r]),sp.Matrix([[0,1]])
    b_forms = {'lambda3':sp.Matrix([[x,y],[x,y]]),'tilde3':sp.Matrix([[B*x,C*x],[B*y,C*y]])}
    source = json.loads((DIRECTORY/'four-loop-graph14-numerator.json').read_text())
    numerator = sp.sympify(source['cut_numerator'])
    output = {'scope':'Generic chirality patches with d.p1 nonzero and nonzero b-elimination pivot; no complete primary decomposition',
              'normalization':'s12=1, s23=B, s13=C',
              'parity':'X -> diag(1,B/C)*transpose(X)*diag(1,C/B), preserving the external frame',
              'parity_preserves_external_frame_det_and_is_involution':True,
              'case':{}}
    checkpoint = DIRECTORY/'four-loop-graph14-branch-scan.json'
    if '--resume' in sys.argv and checkpoint.exists():
        output['case'] = json.loads(checkpoint.read_text())['case']
    for base,c,d,lc,tc,le,te,base_open in (
        ('I',c_first,d_first,lc_first,tc_first,le_first,te_first,[1-r,s,t]),
        ('II',c_second,d_second,lc_second,tc_second,le_second,te_second,[r]),
    ):
        assert clean(det(c)) == clean(det(d)) == clean(det(d+p1-c)) == 0
        assert c == lc*tc and all(clean(value)==0 for value in d+p1-c-le*te)
        for choice,k in (('ce',lc*te),('ec',le*tc)):
            a = c+z*k
            assert clean(det(a)) == clean(det(a-c)) == clean(det(a-d-p1)) == 0
            for b_name,b in b_forms.items():
                name = base+'_'+choice+'_'+b_name
                if name in output['case']:
                    print(name,'reuse completed exact case',flush=True)
                    continue
                G = clean(det(p2+p3-b-d))
                I = clean(det(q)-2*dot(q,a+b))
                gx,gy,g0 = (sp.diff(G,x),sp.diff(G,y),G.subs({x:0,y:0}))
                ix,iy,i0 = (sp.diff(I,x),sp.diff(I,y),I.subs({x:0,y:0}))
                pivot = clean(gx*iy-gy*ix)
                if pivot == 0:
                    output['case'][name] = {'singular_linear_system':True}
                    print(name,'singular pivot',flush=True)
                    continue
                xv,yv = clean((gy*i0-iy*g0)/pivot),clean((ix*g0-gx*i0)/pivot)
                b = b.subs({x:xv,y:yv})
                assert clean(G.subs({x:xv,y:yv})) == clean(I.subs({x:xv,y:yv})) == 0
                H = clean(det(a+b))
                numerator_H,denominator_H = sp.fraction(H)
                factors = sp.factor_list(numerator_H)[1]
                record = {
                    'a':[[str(value) for value in row] for row in a.tolist()],
                    'c':[[str(value) for value in row] for row in c.tolist()],
                    'd':[[str(value) for value in row] for row in d.tolist()],
                    'b':[[str(clean(value)) for value in row] for row in b.tolist()],
                    'pivot':str(pivot),'remaining_equation':str(H),
                    'branch':[],
                }
                print(name,'H',H,flush=True)
                if numerator_H == 0:
                    scalar_substitution = {
                        'a1':dot(a,p1),'a2':dot(a,p2),'b1':dot(b,p1),'b2':dot(b,p2),
                        'c2':dot(c,p2),'c3':dot(c,p3),'d1':dot(d,p1),'d3':dot(d,p3),
                        'bc':dot(b,c),'s12':1,'s13':C,'s23':B,
                    }
                    ncut = clean(numerator.subs({sp.Symbol(key):value for key,value in scalar_substitution.items()}))
                    point = {B:sp.Rational(2),C:sp.Rational(3),r:sp.Rational(2,3),s:sp.Rational(3,5),
                             t:sp.Rational(5,7),z:sp.Rational(7,11)}
                    raw_point = dict(zip(raw,[clean(value.subs(point)) for matrix in (a,b,c,d) for value in matrix]))
                    raw_point.update({B:point[B],C:point[C]})
                    rank = jacobian.subs(raw_point).rank()
                    record['branch'] = [{'status':'excess rational cut component','dimension':4,
                                         'all_propagator_equations_zero':True,'numerator':str(ncut),
                                         'numerator_zero':ncut==0,'cut_jacobian_rank_at_point':rank,
                                         'rank_point':{str(key):str(value) for key,value in point.items()}}]
                    output['case'][name] = record
                    checkpoint.write_text(json.dumps(output,indent=2)+'\n')
                    print(name,'excess component','numerator',ncut,'rank',rank,flush=True)
                    continue
                for factor,multiplicity in factors:
                    linear = [variable for variable in PARAMETER if sp.degree(factor,variable)==1]
                    branch = {'factor':str(factor),'multiplicity':multiplicity,
                              'linear_variable':[str(variable) for variable in linear]}
                    if not factor.free_symbols.intersection(PARAMETER):
                        branch['status'] = 'external factor, excluded at generic external kinematics'
                        record['branch'].append(branch)
                        continue
                    if not linear:
                        branch['status'] = 'no linear elimination in displayed coordinates'
                        record['branch'].append(branch)
                        continue
                    candidates = []
                    for variable in linear:
                        value = clean(-factor.subs(variable,0)/sp.diff(factor,variable))
                        candidates.append((sp.count_ops(value),str(variable),variable,value))
                    _,_,variable,value = min(candidates)
                    substitution = {variable:value}
                    open_expressions = base_open+[sp.fraction(pivot)[0],denominator_H]
                    if any(clean(expression.subs(substitution))==0 for expression in open_expressions):
                        branch['status'] = 'outside generic patch after elimination'
                        branch['solved_variable'] = str(variable)
                        branch['solution'] = str(value)
                        record['branch'].append(branch)
                        continue
                    aa,bb,cc,dd = [matrix.subs(substitution).applyfunc(clean) for matrix in (a,b,c,d)]
                    propagators = (aa,bb,aa-cc,cc,aa-dd-p1,-cc+dd+p1,-bb-dd+p2+p3,
                                   -cc+p1,dd,bb-p3,-dd+p2,aa+bb,q-aa-bb)
                    assert all(clean(det(matrix))==0 for matrix in propagators),name
                    scalar_substitution = {
                        'a1':dot(aa,p1),'a2':dot(aa,p2),'b1':dot(bb,p1),'b2':dot(bb,p2),
                        'c2':dot(cc,p2),'c3':dot(cc,p3),'d1':dot(dd,p1),'d3':dot(dd,p3),
                        'bc':dot(bb,cc),'s12':1,'s13':C,'s23':B,
                    }
                    witness = None
                    # A single exact nonzero evaluation proves generic
                    # nonvanishing, without expanding a large rational form.
                    for shift in range(5):
                        point = {B:sp.Rational(2+shift),C:sp.Rational(3+2*shift),
                                 r:sp.Rational(2+shift,3),s:sp.Rational(3+shift,5),
                                 t:sp.Rational(5+shift,7),z:sp.Rational(7+shift,11)}
                        point.pop(variable)
                        if any(clean(expression.subs(substitution).subs(point)) in (0,sp.zoo,sp.nan)
                               for expression in open_expressions):
                            continue
                        scalar_point = {sp.Symbol(key):clean(value.subs(point)) if hasattr(value,'subs') else value
                                        for key,value in scalar_substitution.items()}
                        value_at_point = sp.cancel(numerator.subs(scalar_point))
                        if value_at_point in (sp.zoo,sp.nan) or not value_at_point.is_Rational:
                            continue
                        if value_at_point:
                            matrices_at_point = [matrix.subs(point) for matrix in (aa,bb,cc,dd)]
                            raw_point = dict(zip(raw,[value for matrix in matrices_at_point for value in matrix]))
                            raw_point.update({B:point[B],C:point[C]})
                            rank = jacobian.subs(raw_point).rank()
                            witness = {'point':{str(key):str(value) for key,value in point.items()},
                                       'numerator':str(value_at_point),'cut_jacobian_rank':rank}
                            break
                    if witness is None:
                        ncut = clean(numerator.subs({sp.Symbol(key):value for key,value in scalar_substitution.items()}))
                        assert ncut == 0, (name,'nonzero numerator needs exact witness')
                    else:
                        ncut = None
                    branch.update({'status':'rational cut branch','solved_variable':str(variable),'solution':str(value),
                                   'parameter_count':3,'all_propagator_equations_zero':True,
                                   'numerator_zero':ncut==0,'numerator_zero_proved_symbolically':ncut==0,
                                   'nonzero_witness':witness})
                    record['branch'].append(branch)
                output['case'][name] = record
                print('branches',[(branch['status'],branch.get('numerator_zero')) for branch in record['branch']],flush=True)
                (DIRECTORY/'four-loop-graph14-branch-scan.json').write_text(json.dumps(output,indent=2)+'\n')
    valid = [branch for case in output['case'].values() for branch in case.get('branch',[]) if branch['status']=='rational cut branch']
    excess = [branch for case in output['case'].values() for branch in case.get('branch',[]) if branch['status']=='excess rational cut component']
    output['summary'] = {'chirality_case_count':len(output['case']),
                         'rational_branch_record_count':len(valid),
                         'nonzero_numerator_branch_count':sum(not branch['numerator_zero'] for branch in valid),
                         'zero_numerator_branch_count':sum(branch['numerator_zero'] for branch in valid),
                         'excess_rational_component_count':len(excess),
                         'excess_zero_numerator_count':sum(branch['numerator_zero'] for branch in excess),
                         'seconds':time.monotonic()-started}
    (DIRECTORY/'four-loop-graph14-branch-scan.json').write_text(json.dumps(output,indent=2)+'\n')
    print(output['summary'],flush=True)


if __name__=='__main__':
    main()
