# /// script
# dependencies = ["sympy==1.14.0", "networkx==3.4.2"]
# ///
"""Actual graph-94 numerator on the specified seven-cut, with generic spectators."""

from functools import cache
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import time

import sympy as sp
from sympy.polys.rings import ring

DIRECTORY = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('graph14_numerator_parser',DIRECTORY/'four-loop-graph14-numerator.py')
parser = importlib.util.module_from_spec(spec)
spec.loader.exec_module(parser)
MOMENTUM = parser.MOMENTUM


def main():
    started = time.monotonic()
    inventory = json.loads((DIRECTORY/'four-loop-ff-cut-inventory.json').read_text())
    graph = inventory['graph']['94']
    scalar,masters = parser.read_master()
    names = ('a1','a2','b1','b2','b3','c2','d1','d2','d3','bb','cc','dd','ad','bc','bd','s12','s13','s23')
    algebra,*generators = ring(','.join(names),sp.QQ)
    a1,a2,b1,b2,b3,c2,d1,d2,d3,bb,cc,dd,ad,bc,bd,s12,s13,s23 = generators
    q2 = s12+s13+s23
    a3 = q2/2-a1-a2-b1-b2-b3
    c3 = q2/2-c2
    gram = [
        [0,s12/2,s13/2,a1,b1,cc/2,d1],
        [s12/2,0,s23/2,a2,b2,c2,d2],
        [s13/2,s23/2,0,a3,b3,c3,d3],
        [a1,a2,a3,0,-bb/2,cc/2,ad],
        [b1,b2,b3,-bb/2,bb,bc,bd],
        [cc/2,c2,c3,cc/2,bc,cc,dd/2+d1],
        [d1,d2,d3,ad,bd,dd/2+d1,dd],
    ]
    gram = [[algebra(value) for value in row] for row in gram]
    momentum = sp.symbols(' '.join(MOMENTUM))
    local_momentum = dict(zip(MOMENTUM,momentum))
    def vector(expression):
        parsed = sp.Poly(sp.sympify(expression,locals=local_momentum),*momentum)
        assert parsed.total_degree() <= 1 and parsed.coeff_monomial((0,)*7) == 0
        return [int(parsed.coeff_monomial(symbol)) for symbol in momentum]
    def dot(first,second):
        return sum((gram[i][j]*first[i]*second[j] for i in range(7) for j in range(7)),algebra.zero)
    propagators = graph['propagator_momenta_wolfram'].strip('{}').split(',')
    cut_indices = [1,3,6,7,8,12,13]
    squares = {}
    for index,expression in enumerate(propagators,1):
        p = vector(expression)
        squares[index] = dot(p,p)
    assert all(not squares[index] for index in cut_indices)
    assert squares[4] == cc and squares[5] == bb-2*(b1+b2+b3)+2*bc

    source = graph['numerator_master_combination_wolfram']
    pattern = re.compile(r'([+-]?)\s*Master([1-4])\[([^\]]+)\]')
    matches = list(pattern.finditer(source))
    assert re.sub(r'\s+','',source) == re.sub(r'\s+','', ''.join(match.group(0) for match in matches))
    total = algebra.zero
    component = []
    for match in matches:
        sign = -1 if match.group(1) == '-' else 1
        master_index = int(match.group(2))-1
        arguments = [vector(expression) for expression in match.group(3).split(',')]
        assert len(arguments) == 7
        mapping = dict(zip(MOMENTUM,arguments))
        images = [dot(mapping[first],mapping[second]) for first,second in scalar]
        @cache
        def power(index,exponent):
            return images[index]**exponent
        reduced = algebra.zero
        for exponents,coefficient in masters[master_index].terms():
            term = algebra(algebra.domain.convert(coefficient))
            for index,exponent in enumerate(exponents):
                if exponent:
                    term *= power(index,exponent)
            reduced += term
        total += sign*reduced
        component.append({'master':master_index+1,'sign':sign,'cut_monomial_count':len(reduced)})
        print('component',len(component),'terms',len(reduced),'total',len(total),flush=True)
    factored = sp.factor(total.as_expr())
    active_indices = [names.index(name) for name in ('a1','a2','ad','cc','c2','bc')]
    active_component_weight = {names.index(name):weight for name,weight in
                               (('a1',1),('a2',1),('ad',1),('cc',2),('c2',1),('bc',1))}
    symbolic = dict(zip(names,sp.symbols(' '.join(names))))
    expected = symbolic['s23']*(symbolic['s12']+symbolic['s13']+symbolic['s23'])**2*(
        -2*symbolic['c2']*(symbolic['s12']+symbolic['s13'])+symbolic['cc']*(symbolic['s12']-symbolic['s13'])
        +symbolic['s12']*(symbolic['s12']+symbolic['s13']+symbolic['s23']))
    assert sp.expand(factored-expected) == 0
    z,t = sp.symbols('z t')
    jz,jt = 3*z*z-6*z-2,2*t*t-4*t+3
    point_p1,point_p2,point_p3 = sp.Matrix([[1,0],[0,0]]),sp.Matrix([[0,0],[0,1]]),sp.Matrix([[2,3],[2,3]])
    point_b,point_d = sp.Matrix([[1,2],[3,5]]),sp.Matrix([[2,1],[4,5]])
    point_a = -sp.Matrix([[3*z-2,3*z-4],[z*(3*z-2),z*(3*z-4)]])/jz
    point_c = sp.Matrix([[1+2*(2*t-1)/jt,(8*t-7)/jt],[2*t*(2*t-1)/jt,t*(8*t-7)/jt]])
    point_q = point_p1+point_p2+point_p3
    point_propagator = (point_a,point_b,point_a-point_c,point_c,point_q-point_b-point_c,
        -point_c+point_d+point_p1,point_c-point_q,-point_c+point_p1,point_d,
        point_d-point_p2-point_p3,-point_d+point_p2,point_a+point_b,point_q-point_a-point_b)
    point_square = {index:sp.factor(matrix.det()) for index,matrix in enumerate(point_propagator,1)}
    f0 = 30*t*t*z*z-44*t*t*z-16*t*t-45*t*z*z+43*t*z+20*t+24*z*z-18*z
    assert all(point_square[index] == 0 for index in cut_indices if index != 3)
    assert sp.cancel(point_square[3]-f0/(jz*jt)) == 0
    point_c2 = sp.cancel(((point_c+point_p2).det()-point_c.det())/2)
    point_n = sp.factor(factored.subs({symbolic['c2']:point_c2,symbolic['cc']:point_c.det(),
                                      symbolic['s12']:1,symbolic['s13']:3,symbolic['s23']:2}))
    assert sp.cancel(point_n+144*(6*t*t+5*t-7)/jt) == 0
    active_denominator = sp.factor(point_square[4]*point_square[5])
    passive_denominator = sp.prod(point_square[index] for index in (2,9,10,11))
    assert passive_denominator == -96
    point_ratio = sp.factor(point_n/active_denominator)
    Q = t*(8*t-7)*(t+1)*(4*t-5)
    D = sp.factor(sp.discriminant(f0,z))
    k = 68*t*t-73*t+18
    assert sp.expand(D-k*k+24*Q) == 0
    norm_dlog = sp.factor((sp.diff(D,t)*k-2*D*sp.diff(k,t))/(D-k*k))
    ratio_to_norm_dlog = sp.factor(point_ratio/norm_dlog)
    assert t in ratio_to_norm_dlog.free_symbols
    assert sp.gcd(sp.fraction(point_ratio)[0],sp.fraction(point_ratio)[1]) == 1
    pole = (sp.Rational(0),sp.Rational(7,8),sp.Rational(-1),sp.Rational(5,4))
    residues = []
    for value in pole:
        ordinate = sp.sqrt(D.subs(t,value))
        assert ordinate.is_Rational and ordinate > 0
        residue = sp.cancel(sp.limit((t-value)*point_ratio,t,value)/ordinate)
        residues.append({'t':str(value),'positive_y':str(ordinate),'residue':str(residue)})
    result = {
        'source':str(parser.SOURCE.relative_to(DIRECTORY)),
        'source_sha256':hashlib.sha256(parser.SOURCE.read_bytes()).hexdigest(),
        'graph':94,
        'scope':'Actual fixed-generalized-gauge numerator modulo exactly seven selected propagator equations; spectators lb,ld are uncut',
        'cut_propagator_index':cut_indices,
        'active_loop_momentum':['la','lc'],'spectator_loop_momentum':['lb','ld'],
        'variable':names,
        'variable_definition':{'a1':'la.p1','a2':'la.p2','b1':'lb.p1','b2':'lb.p2','b3':'lb.p3',
                               'c2':'lc.p2','d1':'ld.p1','d2':'ld.p2','d3':'ld.p3',
                               'bb':'lb^2','cc':'lc^2','dd':'ld^2','ad':'la.ld','bc':'lb.lc','bd':'lb.ld',
                               's12':'2*p1.p2','s13':'2*p1.p3','s23':'2*p2.p3'},
        'cut_gram':[[str(value.as_expr()) for value in row] for row in gram],
        'gram_momentum_order':MOMENTUM,
        'propagator_square_after_cut':{str(index):str(value.as_expr()) for index,value in squares.items()},
        'all_seven_propagator_equations_zero':True,
        'leading_color_coefficient':graph['leading_color_coefficient'],
        'component':component,
        'cut_monomial_count':len(total),
        'active_scalar_degree':max((sum(exponent[i] for i in active_indices) for exponent in total),default=0),
        'active_momentum_component_degree_bound':max((sum(exponent[i]*weight for i,weight in active_component_weight.items()) for exponent in total),default=0),
        'cut_numerator':str(factored),
        'cut_polynomial':[[list(exponents),str(coefficient)] for exponents,coefficient in sorted(total.items())],
        'rational_spectator_point':{
            'main_geometry_note':'four-loop-graph94-elliptic.md',
            'p1':[[str(value) for value in row] for row in point_p1.tolist()],
            'p2':[[str(value) for value in row] for row in point_p2.tolist()],
            'p3':[[str(value) for value in row] for row in point_p3.tolist()],
            'lb':[[str(value) for value in row] for row in point_b.tolist()],
            'ld':[[str(value) for value in row] for row in point_d.tolist()],
            'la':[[str(value) for value in row] for row in point_a.tolist()],
            'lc':[[str(value) for value in row] for row in point_c.tolist()],
            'Jz':str(jz),'Jt':str(jt),'mixed_curve_F0':str(f0),
            'propagator_square':{str(index):str(value) for index,value in point_square.items()},
            'actual_numerator':str(point_n),
            'active_uncut_denominator_product':str(active_denominator),
            'passive_uncut_denominator_product':str(passive_denominator),
            'R_numerator_over_active_denominators':str(point_ratio),
            'R_caution':'R excludes the passive denominator product, color factor, and oriented cut Jacobian; it is the coefficient used for the elliptic-divisor test',
            'quartic_D_in_t':str(D),'norm_polynomial_k':str(k),'norm_identity':'D-k^2=-24*t*(8*t-7)*(t+1)*(4*t-5)',
            'norm_dlog_coefficient':str(norm_dlog),
            'physical_R_over_norm_dlog':str(ratio_to_norm_dlog),
            'physical_R_not_constant_multiple_of_this_norm_dlog':True,
            'elliptic_one_form_residue_positive_sheet':residues,
        },
        'seconds':time.monotonic()-started,
    }
    (DIRECTORY/'four-loop-graph94-numerator.json').write_text(json.dumps(result,indent=2)+'\n')
    print('cut numerator',factored,flush=True)
    print('seconds',result['seconds'],flush=True)


if __name__ == '__main__':
    main()
