# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Slotwise Galois-norm projection of endpoint symbol integration.

This computes a necessary rational-letter projection, not an assertion that
the unprojected symbol descends. Polynomial resultants replace root pairs.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import sys
import time
import resource

import sympy as sp
from qbar_linear_integration import u, v, delta, asymptotic_logarithm

x = sp.symbols("x")
w = 1-u-v


class Ledger:
    def __init__(self):
        self.factor = []
        self.index = {}

    @cache
    def letter(self, expression):
        result = {}
        for factor,value in asymptotic_logarithm(expression).items():
            if factor not in self.index:
                self.index[factor] = len(self.factor)
                self.factor.append(factor)
            result[self.index[factor]] = Fraction(value)
        return result


class TailModule:
    def __init__(self):
        self.words = [{():1}]
        self.children = [{}]
        self.weight = [0]
        self.lookup = {(((),1),):0}

    def intern(self, tensor):
        tensor = {word:value for word,value in tensor.items() if value}
        if not tensor:
            return 0,0
        divisor = 0
        for value in tensor.values():
            divisor = gcd(divisor,abs(value))
        ordered = sorted(tensor.items())
        if ordered[0][1] < 0:
            divisor = -divisor
        key = tuple((word,value//divisor) for word,value in ordered)
        if key in self.lookup:
            return self.lookup[key],divisor
        index = len(self.words)
        self.lookup[key] = index
        primitive = dict(key)
        self.words.append(primitive)
        self.children.append({})
        self.weight.append(len(key[0][0]))
        tails = defaultdict(dict)
        for word,value in primitive.items():
            tails[word[-1]][word[:-1]] = value
        for letter,tail in sorted(tails.items()):
            child,scale = self.intern(tail)
            self.children[index][letter] = (child,scale)
        return index,divisor


class NormIntegrator:
    def __init__(self, basis, module):
        self.module = module
        self.ledger = Ledger()
        self.letter = {}
        self.degree = {}
        self.leading = {}
        self.polynomial = {}
        names = {"u":u,"v":v,"x":x}
        for index,text in enumerate(basis):
            if index == 0:
                continue
            expression = sp.sympify(text,locals=names)
            polynomial = sp.Poly(expression,x)
            self.letter[index] = expression
            self.degree[index] = polynomial.degree()
            self.leading[index] = polynomial.LC()
            self.polynomial[index] = sp.cancel(expression/polynomial.LC())
        self.bound = (u*w/v+delta,w/v-delta)

    @cache
    def boundary(self, state, side):
        result = defaultdict(Fraction)
        for word,value in self.module.words[state].items():
            images = [self.ledger.letter(self.letter[letter].subs(x,self.bound[side])) for letter in word]
            for terms in product(*(image.items() for image in images)):
                target = tuple(letter for letter,_ in terms)
                coefficient = Fraction(value)
                for _,exponent in terms:
                    coefficient *= exponent
                result[target] += coefficient
        return {word:value for word,value in result.items() if value}

    @cache
    def resultant(self, first, second):
        if first > second:
            return self.resultant(second,first)
        p,q = self.polynomial[first],self.polynomial[second]
        di,dj = self.degree[first],self.degree[second]
        if di == 1:
            value = q.subs(x,-p.subs(x,0))
        elif dj == 1:
            value = p.subs(x,-q.subs(x,0))
        elif di == dj == 2:
            a,b = sp.Poly(p,x).nth(1),p.subs(x,0)
            c,d = sp.Poly(q,x).nth(1),q.subs(x,0)
            value = (b-d)**2+(a-c)*(a*d-c*b)
        else:
            value = sp.resultant(p,q,x)
        return self.ledger.letter(sp.cancel(value))

    @staticmethod
    def append_into(result, tensor, letter, scale=1):
        if not scale or not letter:
            return
        for word,coefficient in tensor.items():
            for factor,exponent in letter.items():
                result[word+(factor,)] += scale*coefficient*exponent

    @cache
    def integrate(self, kernel, state):
        result = defaultdict(Fraction)
        for side,sign in ((1,1),(0,-1)):
            boundary_letter = self.ledger.letter(self.polynomial[kernel].subs(x,self.bound[side]))
            self.append_into(result,self.boundary(state,side),boundary_letter,sign)
        if state == 0:
            return {word:value for word,value in result.items() if value}
        di = self.degree[kernel]
        for letter,(child,scale) in self.module.children[state].items():
            own = self.integrate(kernel,child)
            self.append_into(result,own,self.ledger.letter(self.leading[letter]),scale)
            dj = self.degree[letter]
            if dj and letter != kernel:
                norm = self.resultant(kernel,letter)
                self.append_into(result,own,norm,Fraction(scale,di))
                other = self.integrate(letter,child)
                self.append_into(result,other,norm,-Fraction(scale,dj))
        return {word:value for word,value in result.items() if value}


def benchmark():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory/"qbar-source-assembly.json").read_text())
    tensor = {tuple(word):value for word,value in source["component_log_coefficient"]["even1"]["1"]}
    module = TailModule()
    state,scale = module.intern(tensor)
    integrator = NormIntegrator(source["basis"],module)
    started = time.monotonic()
    result = defaultdict(Fraction)
    # -dlog tau+2dlog(tau+u), in the original x polynomial basis.
    for kernel,coefficient in ((13,2),(8,-1),(9,-1),(10,-1),(11,-1)):
        for word,value in integrator.integrate(kernel,state).items():
            result[word] += Fraction(coefficient*scale,source["common_denominator"])*value
    result = {tuple(integrator.ledger.factor[i] for i in word):value
              for word,value in result.items() if value}
    saved = json.loads((directory/"qbar-linear-single-even-x-cutoff.json").read_text())["component"]["even1"]["endpoint_symbol"]
    names = {"u":u,"v":v,"delta":delta}
    expected = {tuple(sp.sympify(letter,locals=names) for letter in term["word"]):Fraction(term["coefficient"])
                for term in saved}
    if result != expected:
        difference = defaultdict(Fraction,result)
        for word,value in expected.items():
            difference[word] -= value
        mismatch = {word:value for word,value in difference.items() if value}
        raise ValueError(f"Norm recursion benchmark differs in {len(mismatch)} words")
    record = {"scope":"New projected-resultant algorithm benchmark, not another physical loop check",
              "module_states":len(module.words),"endpoint_words":len(result),
              "rational_factor_count":len(integrator.ledger.factor),"exact_match":True,
              "seconds":time.monotonic()-started}
    (directory/"qbar-norm-benchmark.json").write_text(json.dumps(record,indent=2)+"\n")
    print(record)


def finite_source():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory/"qbar-source-assembly.json").read_text())
    cyclic = json.loads((directory/"qbar-cyclic-relation.json").read_text())
    components = {}
    for name,key in (("E1","even1"),("E2","even2"),("E4","even4"),("T2","triangle2")):
        components[name] = {tuple(word):Fraction(value,source["common_denominator"])
                            for word,value in source["component_log_coefficient"][key]["0"]}
    components["E3"] = {tuple(word):Fraction(value)
                        for word,value in cyclic["component"]["0"]["symbol"]}
    common = lcm(*(value.denominator for tensor in components.values() for value in tensor.values()))
    module = TailModule()
    state = {}
    for name in ("E1","E2","E3","E4","T2"):
        state[name] = module.intern({word:int(value*common) for word,value in components[name].items()})
    integrator = NormIntegrator(source["basis"],module)
    print("module",{weight:module.weight.count(weight) for weight in sorted(set(module.weight))},flush=True)
    kernels = {
        "E1":((13,2),(8,-1),(9,-1),(10,-1),(11,-1)),
        "E4":((14,2),(8,-1),(9,-1),(10,-1),(11,-1)),
        "E2":((11,1),(8,1),(10,-1),(9,-1)),
        "E3":((11,1),(8,1),(10,-1),(9,-1)),
        "T2":((8,1),(9,1),(11,-1),(10,-1)),
    }
    started = time.monotonic()
    integrated = {}
    for name in ("E1","E2","E3","E4","T2"):
        result = defaultdict(Fraction)
        root,scale = state[name]
        for kernel,coefficient in kernels[name]:
            for word,value in integrator.integrate(kernel,root).items():
                result[word] += Fraction(coefficient*scale,common)*value
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            if sys.platform != "darwin":
                rss *= 1024
            print(name,"kernel",kernel,"words",sum(bool(value) for value in result.values()),
                  "max_GiB",round(rss/2**30,3),"seconds",round(time.monotonic()-started,2),flush=True)
        integrated[name] = {word:value for word,value in result.items() if value}
    def combine(*terms):
        result = defaultdict(Fraction)
        for scale,name in terms:
            for word,value in integrated[name].items():
                result[word] += scale*value
        return {word:value for word,value in result.items() if value}
    first = combine((1,"E1"),(-1,"E2"),(1,"T2"))
    second = combine((1,"E4"),(1,"E3"),(1,"T2"))
    result = {
        "scope":"Slotwise Galois-norm projection of the finite bulk weight5 source only",
        "caution":"Agreement is necessary, not sufficient; non-rational tensor components are not computed",
        "cutoff":"u*w/v+delta < x < w/v-delta",
        "seed_source":"A/[(1-u)*v]+B/[(1-u)*w]",
        "factor_basis":[str(factor) for factor in integrator.ledger.factor],
        "module_weight_count":{weight:module.weight.count(weight) for weight in sorted(set(module.weight))},
        "integral_word_count":{name:len(tensor) for name,tensor in integrated.items()},
        "sector":{},"seconds":time.monotonic()-started,
    }
    for name,tensor in (("A",first),("B",second)):
        result["sector"][name] = {"word_count":len(tensor),
            "symbol":[[list(word),str(value)] for word,value in sorted(tensor.items())]}
    (directory/"qbar-norm-finite.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
    print("finished",result["integral_word_count"],"sectors",len(first),len(second),flush=True)


if __name__ == "__main__":
    if "--finite-source" in sys.argv:
        finite_source()
    else:
        benchmark()
