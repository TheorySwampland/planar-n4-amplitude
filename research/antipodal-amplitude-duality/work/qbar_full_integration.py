# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Full algebraic endpoint recursion with compact dyadically scaled words.

The pole presentation is sound but not asserted multiplicatively complete.
A zero algebraic remainder certifies descent; nonzero can be unresolved relations.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import lcm
from pathlib import Path
import json
import resource
import sys
import time

import sympy as sp

from qbar_norm_integration import TailModule

DIRECTORY = Path(__file__).resolve().parent
BITS = 7
MASK = (1 << BITS)-1


class FullIntegrator:
    def __init__(self, module):
        self.module = module
        self.data = json.loads((DIRECTORY/'qbar-pole-difference.json').read_text())
        self.labels = sorted(self.data['factor_registry'])+sorted(self.data['generator'])+['delta']
        assert len(self.labels) < (1 << BITS)
        self.index = {label:i for i,label in enumerate(self.labels)}
        self.points = self.data['point_order']
        self.diff = {}
        for pair, vector in self.data['difference_reduction'].items():
            self.diff[tuple(pair.split(','))] = self.encode_letter(vector)
        self.constant = {}
        self.roots = {}
        for key, record in self.data['input_letter_linearization'].items():
            i = int(key)
            if 1 <= i <=18:
                self.constant[i] = self.encode_letter(record['constant_log'])
                self.roots[i] = {point:int(value) for point,value in record['root_linear_log'].items()}
        self.endpoint = {}
        for side,point in enumerate(('p3','p4')):
            for i in self.constant:
                result = defaultdict(int,self.constant[i])
                for root,scale in self.roots[i].items():
                    for letter,value in self.difference(point,root).items():
                        result[letter] += scale*value
                result = {key:value for key,value in result.items() if value}
                assert all(self.labels[j].startswith('k') or self.labels[j]=='delta' for j in result)
                self.endpoint[side,i] = result
        self.integral_cache = {}
        self.cache_words = defaultdict(int)

    def encode_letter(self, vector):
        result = {}
        for label,value in vector.items():
            scaled = 2*Fraction(value)
            assert scaled.denominator == 1, (label,value)
            result[self.index[label]] = int(scaled)
        return result

    def difference(self, first, second):
        if first == second:
            return {self.index['delta']:2}
        return self.diff[tuple(sorted((first,second)))]

    @staticmethod
    def append(result, tensor, letter, scale=1):
        for word,value in tensor.items():
            prefix = word << BITS
            coefficient = value*scale
            for index,exponent in letter.items():
                result[prefix | index] += coefficient*exponent

    @cache
    def boundary(self, state, side):
        if not state:
            return {0:1}
        result = defaultdict(int)
        for letter,(child,scale) in self.module.children[state].items():
            self.append(result,self.boundary(child,side),self.endpoint[side,letter],scale)
        return {word:value for word,value in result.items() if value}

    def integrate(self, kernel, state):
        key = kernel,state
        if key in self.integral_cache:
            return self.integral_cache[key]
        result = defaultdict(int)
        for side,endpoint,sign in ((1,'p4',1),(0,'p3',-1)):
            self.append(result,self.boundary(state,side),self.difference(kernel,endpoint),sign)
        if state:
            for letter,(child,scale) in self.module.children[state].items():
                own = self.integrate(kernel,child)
                self.append(result,own,self.constant[letter],scale)
                for root,exponent in self.roots[letter].items():
                    if root == kernel:
                        continue
                    difference = self.difference(kernel,root)
                    self.append(result,own,difference,scale*exponent)
                    self.append(result,self.integrate(root,child),difference,-scale*exponent)
        result = {word:value for word,value in result.items() if value}
        self.integral_cache[key] = result
        self.cache_words[self.module.weight[state]] += len(result)
        if sum(self.cache_words.values()) > 35000000:
            raise MemoryError('Full recursion cache exceeded 35 million sparse words; preserve bounded resources')
        return result

    def decode(self,word,weight):
        result = []
        for _ in range(weight):
            result.append(word & MASK)
            word >>= BITS
        assert not word
        return result[::-1]

    def clear_top_cache(self):
        self.integral_cache = {key:value for key,value in self.integral_cache.items() if self.module.weight[key[1]]<3}
        self.cache_words = defaultdict(int)
        for (_,state),tensor in self.integral_cache.items():
            self.cache_words[self.module.weight[state]] += len(tensor)


def main():
    source = json.loads((DIRECTORY/'qbar-source-assembly.json').read_text())
    cyclic = json.loads((DIRECTORY/'qbar-cyclic-relation.json').read_text())
    power = '1' if '--benchmark' in sys.argv else '0'
    components = {}
    for name,key in (('E1','even1'),('E2','even2'),('E4','even4'),('T2','triangle2')):
        components[name] = {tuple(word):Fraction(value,source['common_denominator'])
                            for word,value in source['component_log_coefficient'][key][power]}
    components['E3'] = {tuple(word):Fraction(value) for word,value in cyclic['component'][power]['symbol']}
    if '--benchmark' in sys.argv:
        components = {'E1':components['E1']}
    common = lcm(*(value.denominator for tensor in components.values() for value in tensor.values()))
    module = TailModule()
    state = {name:module.intern({word:int(value*common) for word,value in tensor.items()}) for name,tensor in components.items()}
    full = FullIntegrator(module)
    kernels = {
        'E1':((13,2),(8,-1),(9,-1),(10,-1),(11,-1)),
        'E4':((14,2),(8,-1),(9,-1),(10,-1),(11,-1)),
        'E2':((11,1),(8,1),(10,-1),(9,-1)),
        'E3':((11,1),(8,1),(10,-1),(9,-1)),
        'T2':((8,1),(9,1),(11,-1),(10,-1)),
    }
    print('module',{weight:module.weight.count(weight) for weight in set(module.weight)},flush=True)
    started = time.monotonic()
    integrated = {}
    weight = 4-int(power)+1
    denominator = common*2**weight
    for name in components:
        result = defaultdict(int)
        root,scale = state[name]
        for kernel,coefficient in kernels[name]:
            for pole,power in full.roots[kernel].items():
                for word,value in full.integrate(pole,root).items():
                    result[word] += coefficient*scale*power*value
            print(name,kernel,'words',sum(bool(value) for value in result.values()),
                  'cache',dict(full.cache_words),'seconds',round(time.monotonic()-started,2),flush=True)
        integrated[name] = {word:value for word,value in result.items() if value}
        full.clear_top_cache()
    output = {'scope':'Full endpoint tensor in the sound finite pole-log presentation',
              'caution':'Nonzero algebraic remainder can reflect incomplete multiplicative relations',
              'label':full.labels,'weight':weight,'denominator':denominator,'component':{},'seconds':time.monotonic()-started}
    for name,tensor in integrated.items():
        output['component'][name] = {'words':len(tensor),'symbol':[[full.decode(word,weight),str(Fraction(value,denominator))] for word,value in sorted(tensor.items())]}
    if len(integrated)>1:
        output['sector'] = {}
        for name,terms in (('A',((1,'E1'),(-1,'E2'),(1,'T2'))),('B',((1,'E4'),(1,'E3'),(1,'T2')))):
            result = defaultdict(int)
            for scale,component in terms:
                for word,value in integrated[component].items():
                    result[word] += scale*value
            result = {word:value for word,value in result.items() if value}
            output['sector'][name] = {'words':len(result),'symbol':[[full.decode(word,weight),str(Fraction(value,denominator))] for word,value in sorted(result.items())]}
            print('sector',name,'words',len(result),flush=True)
    if '--benchmark' in sys.argv:
        names = {name:sp.Symbol(name) for name in ('u','v','delta')}
        expression = {label:sp.sympify(row['polynomial'],locals=names)
                      for label,row in full.data['factor_registry'].items()}
        expression['delta'] = names['delta']
        actual = {tuple(expression[full.labels[i]] for i in word):Fraction(c)
                  for word,c in output['component']['E1']['symbol']}
        saved = json.loads((DIRECTORY/'qbar-linear-single-even-x-cutoff.json').read_text())['component']['even1']['endpoint_symbol']
        expected = {tuple(sp.sympify(letter,locals=names) for letter in row['word']):Fraction(row['coefficient'])
                    for row in saved}
        assert actual == expected
        output['exact_previous_endpoint_match'] = True
    filename = 'qbar-full-benchmark.json' if '--benchmark' in sys.argv else 'qbar-full-finite.json'
    (DIRECTORY/filename).write_text(json.dumps(output,separators=(',',':'))+'\n')
    print('saved',filename,'seconds',round(time.monotonic()-started,2),flush=True)


if __name__=='__main__':
    main()
