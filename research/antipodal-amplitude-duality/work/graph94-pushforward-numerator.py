# /// script
# dependencies = ["sympy==1.14.0", "networkx==3.4.2"]
# ///
"""Recompute graph 94 on six cuts, retaining the fourth box propagator k^2.

This evaluates all twelve actual master substitutions afresh. The seven-cut
numerator is consulted only after the six-cut polynomial has been computed.
"""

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
    names = ('a1','a2','b1','b2','b3','c2','d1','d2','d3','bb','cc','dd','ad','bc','bd','k2','s12','s13','s23')
    algebra,*generators = ring(','.join(names),sp.QQ)
    a1,a2,b1,b2,b3,c2,d1,d2,d3,bb,cc,dd,ad,bc,bd,k2,s12,s13,s23 = generators
    q2 = s12+s13+s23
    a3 = q2/2-a1-a2-b1-b2-b3
    c3 = q2/2-c2
    gram = [
        [0,s12/2,s13/2,a1,b1,cc/2,d1],
        [s12/2,0,s23/2,a2,b2,c2,d2],
        [s13/2,s23/2,0,a3,b3,c3,d3],
        [a1,a2,a3,0,-bb/2,cc/2,ad],
        [b1,b2,b3,-bb/2,bb,bc,bd],
        [cc/2,c2,c3,cc/2,bc,cc,(dd+2*d1-k2)/2],
        [d1,d2,d3,ad,bd,(dd+2*d1-k2)/2,dd],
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
    cut_indices = [1,3,7,8,12,13]
    squares = {}
    for index,expression in enumerate(propagators,1):
        p = vector(expression)
        squares[index] = dot(p,p)
    assert all(not squares[index] for index in cut_indices)
    assert squares[6] == k2
    assert squares[9] == dd
    assert squares[10] == dd+s23-2*d2-2*d3
    assert squares[11] == dd-2*d2

    source = graph['numerator_master_combination_wolfram']
    pattern = re.compile(r'([+-]?)\s*Master([1-4])\[([^\]]+)\]')
    matches = list(pattern.finditer(source))
    assert re.sub(r'\s+','',source) == re.sub(r'\s+','', ''.join(match.group(0) for match in matches))
    assert len(matches) == 12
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
        component.append({'master':master_index+1,'sign':sign,'sixcut_monomial_count':len(reduced)})
        print('component',len(component),'terms',len(reduced),'total',len(total),flush=True)
    factored = sp.factor(total.as_expr())
    # Only now compare against the previously computed seven-cut expression.
    seven = json.loads((DIRECTORY/'four-loop-graph94-numerator.json').read_text())
    seven_expression = sp.sympify(seven['cut_numerator'])
    difference = sp.factor(factored-seven_expression)
    box_variables = ('d1','d2','d3','dd','ad','bd','k2')
    derivatives = {name:sp.diff(factored,sp.Symbol(name)) for name in box_variables}
    same = difference == 0
    independent = all(value == 0 for value in derivatives.values())
    assert same and independent
    box_corner = ('p2','p3','lc-p1-p2-p3','p1-lc')
    assert all(not dot(vector(expression),vector(expression)) for expression in box_corner)
    channel_s = dot(vector('p2+p3'),vector('p2+p3'))
    channel_t = dot(vector('lc-p1-p2'),vector('lc-p1-p2'))
    assert channel_s == s23 and channel_t == s12-2*c2
    sym = dict(zip(names,sp.symbols(' '.join(names))))
    T = sp.Symbol('T')
    numerator_in_channels = sp.factor(factored.subs(sym['c2'],(sym['s12']-T)/2))
    channel_expected = sym['s23']*(sym['s12']+sym['s13']+sym['s23'])**2*(
        (sym['s12']+sym['s13'])*T+(sym['s12']-sym['s13'])*sym['cc']+sym['s12']*sym['s23'])
    assert sp.expand(numerator_in_channels-channel_expected) == 0
    result = {
        'source':str(parser.SOURCE.relative_to(DIRECTORY)),
        'source_sha256':hashlib.sha256(parser.SOURCE.read_bytes()).hexdigest(),
        'graph':94,
        'scope':'Actual twelve-master recomputation modulo six cuts only; k^2 and the other three d-box propagators remain uncut',
        'sixcut_propagator_index':cut_indices,
        'uncut_box_propagator_index':[6,9,10,11],
        'k2_definition':'(ld+p1-lc)^2',
        'variable':names,
        'gram_momentum_order':MOMENTUM,
        'sixcut_gram':[[str(value.as_expr()) for value in row] for row in gram],
        'propagator_square_after_sixcut':{str(index):str(value.as_expr()) for index,value in squares.items()},
        'all_six_cut_equations_zero':True,
        'k2_retained_as_independent_variable':True,
        'component':component,
        'sixcut_monomial_count':len(total),
        'sixcut_numerator':str(factored),
        'sixcut_polynomial':[[list(exponents),str(coefficient)] for exponents,coefficient in sorted(total.items())],
        'comparison_to_seven_cut':{'difference':str(difference),'exactly_equal':same},
        'box_scalar_derivative':{name:str(value) for name,value in derivatives.items()},
        'independent_of_all_box_loop_scalar_products':independent,
        'uncut_box':{'ordered_corner_momentum':box_corner,'all_four_corner_squares_zero':True,
                     'channel_s':str(channel_s.as_expr()),'channel_T':str(channel_t.as_expr()),
                     'numerator_in_box_channels':str(numerator_in_channels)},
        'caution':'This identifies the numerator of the uncut scalar box subintegration on the six-cut; it does not establish the full four-loop observable or justify exchanging an arbitrary contour with that subintegration',
        'seconds':time.monotonic()-started,
    }
    (DIRECTORY/'graph94-pushforward-numerator.json').write_text(json.dumps(result,indent=2)+'\n')
    print('six-cut numerator',factored,flush=True)
    print('equal to seven-cut',same,'box independent',independent,flush=True)
    print('seconds',result['seconds'],flush=True)


if __name__ == '__main__':
    main()
