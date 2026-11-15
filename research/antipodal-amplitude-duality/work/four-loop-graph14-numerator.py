# /// script
# dependencies = ["sympy==1.14.0", "networkx==3.4.2"]
# ///
"""Reduce the actual graph-14 numerator on its dimension-independent cut.

The ancillary Wolfram expressions are parsed as restricted polynomial data.
No four-dimensional Gram relation or scalar numerator is substituted here.
"""

from functools import cache
from pathlib import Path
import hashlib
import json
import re
import time

import sympy as sp
import networkx as nx
from sympy.polys.rings import ring

DIRECTORY = Path(__file__).resolve().parent
SOURCE = DIRECTORY/'source/arxiv-2112.09123v2/2_FormFactor_MasterNumerators_Simplified.m'
MOMENTUM = ('p1','p2','p3','la','lb','lc','ld')


def read_master():
    text = re.sub(r'\(\*.*?\*\)', '', SOURCE.read_text(), flags=re.S)
    body = text.split('masterNumerators = {',1)[1].rsplit('}',1)[0]
    expressions = body.split(',\n')
    assert len(expressions) == 4
    pair = sorted(set(re.findall(r'Lc\[(\w+),\s*(\w+)\]',body)))
    scalar = {item:sp.Symbol('dot_'+item[0]+'_'+item[1]) for item in pair}
    locals_ = {str(value):value for value in scalar.values()}
    result = []
    for expression in expressions:
        expression = re.sub(r'Lc\[(\w+),\s*(\w+)\]',lambda match:str(scalar[match.group(1),match.group(2)]),expression)
        expression = expression.replace('^','**').strip()
        assert not re.search(r'[^\s\w+*/().-]',expression)
        polynomial = sp.Poly(sp.sympify(expression,locals=locals_),*scalar.values(),domain=sp.QQ)
        result.append(polynomial)
    return scalar,result


def main():
    started = time.monotonic()
    inventory = json.loads((DIRECTORY/'four-loop-ff-cut-inventory.json').read_text())
    graph = inventory['graph']['14']
    scalar,masters = read_master()
    names = ('a1','a2','b1','b2','c2','c3','d1','d3','bc','s12','s13','s23')
    algebra,*generators = ring(','.join(names),sp.QQ)
    a1,a2,b1,b2,c2,c3,d1,d3,bc,s12,s13,s23 = generators
    a3 = (s12+s13+s23)/2-a1-a2-b1-b2
    gram = [
        [0,s12/2,s13/2,a1,b1,0,d1],
        [s12/2,0,s23/2,a2,b2,c2,0],
        [s13/2,s23/2,0,a3,0,c3,d3],
        [a1,a2,a3,0,0,0,d1-a1],
        [b1,b2,0,0,0,bc,b2+d3-s23/2],
        [0,c2,c3,0,bc,0,d1],
        [d1,0,d3,d1-a1,b2+d3-s23/2,d1,0],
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
    # Check all thirteen propagator constraints before reducing any numerator.
    propagators = graph['propagator_momenta_wolfram'].strip('{}').split(',')
    assert len(propagators) == 13
    for expression in propagators:
        p = vector(expression)
        assert not dot(p,p), expression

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
            term = algebra.domain.convert(coefficient)
            term = algebra(term)
            for index,exponent in enumerate(exponents):
                if exponent:
                    term *= power(index,exponent)
            reduced += term
        total += sign*reduced
        component.append({'master':master_index+1,'sign':sign,'cut_monomial_count':len(reduced)})
        print('component',len(component),'terms',len(reduced),'total',len(total),flush=True)
    factored = sp.factor(total.as_expr())
    # All numerator monomials contain a1 or d1. This is a numerator-ideal
    # certificate, not a vanishing residue claim at singular cut components.
    assert all(exponents[0] or exponents[6] for exponents in total)
    sym = dict(zip(names,sp.symbols(' '.join(names))))
    B,C,z,d,a = sp.symbols('B C z d a')
    branch_substitution = [
        {sym['a1']:0,sym['d1']:0,sym['a2']:sp.Rational(1,2),sym['b1']:B*z/2,
         sym['b2']:B/2,sym['d3']:-B*d/2,sym['s12']:1,sym['s13']:C,sym['s23']:B},
        {sym['a1']:0,sym['d1']:0,sym['a2']:a/2,sym['b1']:(1+C)/2,
         sym['b2']:B/2,sym['d3']:-B*d/2,sym['s12']:1,sym['s13']:C,sym['s23']:B},
    ]
    branch = []
    for substitution in branch_substitution:
        assert sp.factor(factored.subs(substitution)) == 0
        branch.append({'substitution':{str(key):str(value) for key,value in substitution.items()},
                       'numerator_zero':True,
                       'normal_derivative':{name:str(sp.factor(sp.diff(factored,sym[name]).subs(substitution)))
                                            for name in ('a1','d1')}})
    m,x,y,D = sp.symbols('m x y D')
    chiral_substitution = {sym['a1']:0,sym['a2']:m/2,sym['b1']:y/2,sym['b2']:x/2,
                          sym['d1']:D/2,sym['s12']:1,sym['s13']:C,sym['s23']:B}
    y_expression = x*(1+B+C-m*(1+C)-x)/(x-m*B)
    chiral_numerator = sp.factor(factored.subs(chiral_substitution).subs(y,y_expression))
    chiral_expected = -D*(-B+C*m-C+m+x-1)*(-B**2-B*C+B*m+B*x-B+C*x)
    assert sp.cancel(chiral_numerator-chiral_expected) == 0
    L,M = sp.symbols('L M')
    regular_substitution = {m:(1+B+M)/(1+L+M),x:L*(1+B+M)/(1+L+M),
                            D:(M-C)*(1+M)/(M*(1+L+M))}
    regular_numerator = sp.factor(chiral_numerator.subs(regular_substitution))
    regular_expected = -(B-L)**2*(C-M)**2*(M+1)*(B*M+C*M+C)/(M*(L+M+1)**3)
    assert sp.cancel(regular_numerator-regular_expected) == 0
    def marked_graph(record):
        graph = nx.Graph()
        graph.add_edges_from(record['edge'])
        for vertex in graph:
            graph.nodes[vertex]['kind'] = 'q' if vertex == 'vqi' else 'external' if vertex.startswith('a') else 'internal'
        return graph
    target = marked_graph(graph)
    support = []
    for index,record in inventory['graph'].items():
        matcher = nx.algorithms.isomorphism.GraphMatcher(marked_graph(record),target,
            node_match=lambda first,second:first['kind']==second['kind'])
        maps = list(matcher.isomorphisms_iter())
        if maps:
            support.append({'graph':int(index),'isomorphism_count':len(maps),
                            'external_image':[[mapping['a'+str(i)] for i in (1,2,3)] for mapping in maps]})
    assert support == [{'graph':14,'isomorphism_count':1,'external_image':[['a1','a2','a3']]}]
    result = {
        'source':str(SOURCE.relative_to(DIRECTORY)),
        'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'graph':14,
        'scope':'Actual fixed-generalized-gauge numerator modulo all 13 propagator equations, before four-dimensional Gram constraints',
        'variable':names,
        'variable_definition':{'a1':'la.p1','a2':'la.p2','b1':'lb.p1','b2':'lb.p2','c2':'lc.p2','c3':'lc.p3','d1':'ld.p1','d3':'ld.p3','bc':'lb.lc',
                               's12':'2*p1.p2','s13':'2*p1.p3','s23':'2*p2.p3'},
        'cut_gram':[[str(value.as_expr()) for value in row] for row in gram],
        'gram_momentum_order':MOMENTUM,
        'all_propagator_equations_zero':True,
        'master_monomial_count':[len(master.terms()) for master in masters],
        'component':component,
        'cut_monomial_count':len(total),
        'cut_numerator':str(factored),
        'cut_polynomial':[[list(exponents),str(coefficient)] for exponents,coefficient in sorted(total.items())],
        'cut_numerator_in_ideal':['a1','d1'],
        'degenerate_branch':branch,
        'partial_chiral_pullback':{
            'external_momentum':'p1=((1,0),(0,0)), p2=((0,0),(0,1)), p3=((B,C),(B,C))',
            'loop_momentum':'la=((m,n),(0,0)), lb=((x,y),(x,y)), ld22=D',
            'constraint':'n=m*y/x from det(la+lb)=0; y=x*(1+B+C-m*(1+C)-x)/(x-m*B) from det(q-la-lb)=0',
            'numerator':str(chiral_numerator),
            'caution':'Partial chirality pullback; remaining cut equations still required to establish a full branch'},
        'regular_branch_pullback':{
            'geometry_source':'four-loop-graph14-cut.md',
            'coordinates':['L','M','r'],
            'external_ratios':{'B':'s23/s12','C':'s13/s12'},
            'normalization':'s12=1; restore an overall s12^5 for the homogeneous degree-five numerator',
            'numerator':str(regular_numerator),
            'independent_of_r':True,
            'generically_nonzero':True},
        'graph_labelled_full_cut_support':support,
        'support_caution':'Graph isomorphism excludes other identical labelled denominator supports, not composite branch coincidences or relative-cohomology cancellations',
        'seconds':time.monotonic()-started,
    }
    (DIRECTORY/'four-loop-graph14-numerator.json').write_text(json.dumps(result,indent=2)+'\n')
    print('cut numerator',factored,flush=True)
    print('seconds',result['seconds'],flush=True)


if __name__ == '__main__':
    main()
