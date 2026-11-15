# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact maximal-symbol integration with linear longitudinal letters.

The common interval is delta < tau < 1/delta. Rational external prefactors
must be held outside this pure-function operation.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path
import json
import sys

import sympy as sp

u, v, delta = sp.symbols("u v delta")
w = 1-u-v


def clean(tensor):
    return {word: value for word, value in tensor.items() if value}


def add(*terms):
    result = defaultdict(Fraction)
    for scale, tensor in terms:
        for word, coefficient in tensor.items():
            result[word] += scale*coefficient
    return clean(result)


@cache
def shuffle_words(left,right):
    if not left:
        return {right:1}
    if not right:
        return {left:1}
    result = defaultdict(int)
    for word,value in shuffle_words(left[1:],right).items():
        result[(left[0],)+word] += value
    for word,value in shuffle_words(left,right[1:]).items():
        result[(right[0],)+word] += value
    return dict(result)


@cache
def logarithm(expression):
    """Multiplicative letter, modulo rational constants, as irreducible factors."""
    expression = sp.cancel(expression)
    if expression == 0:
        raise ValueError("A singular letter needs a separate limiting prescription")
    numerator, denominator = sp.fraction(expression)
    result = defaultdict(Fraction)
    for sign, polynomial in ((1,numerator),(-1,denominator)):
        for factor, exponent in sp.factor_list(polynomial, u, v, delta)[1]:
            normalized = sp.Poly(factor,u,v,delta).monic().as_expr()
            result[normalized] += sign*exponent
    return clean(result)


def append(tensor, letter):
    result = defaultdict(Fraction)
    for word, coefficient in tensor.items():
        for factor, power in logarithm(letter).items():
            result[word+(factor,)] += coefficient*power
    return clean(result)


def substitute(tensor, images):
    result = defaultdict(Fraction)
    for word, coefficient in tensor.items():
        for term in product(*(images[letter].items() for letter in word)):
            target = tuple(letter for letter, _ in term)
            value = coefficient
            for _, exponent in term:
                value *= exponent
            result[target] += value
    return clean(result)


class LinearIntegrator:
    def __init__(self, letters, lower=delta, upper=1/delta):
        # A letter is kappa*(tau-root), or just kappa when root is None.
        self.letters = letters
        self.lower = lower
        self.upper = upper

    @cache
    def boundary_word(self, word, endpoint):
        images = {}
        for index in set(word):
            kappa, root = self.letters[index]
            value = kappa if root is None else kappa*(endpoint-root)
            images[index] = logarithm(value)
        return substitute({word: Fraction(1)},images)

    @cache
    def word_integral(self, pole, word):
        if not word:
            return {(letter,): coefficient for letter, coefficient in
                    logarithm((self.upper-pole)/(self.lower-pole)).items()}
        result = add(
            (1,append(self.boundary_word(word,self.upper),self.upper-pole)),
            (-1,append(self.boundary_word(word,self.lower),self.lower-pole)),
        )
        tail, last = word[:-1], word[-1]
        kappa, root = self.letters[last]
        result = add((1,result),(1,append(self.word_integral(pole,tail),kappa)))
        if root is not None and sp.cancel(pole-root) != 0:
            difference = add((1,self.word_integral(pole,tail)),
                             (-1,self.word_integral(root,tail)))
            result = add((1,result),(1,append(difference,pole-root)))
        return result

    def integrate(self, tensor, pole):
        result = defaultdict(Fraction)
        for word, coefficient in tensor.items():
            for output, value in self.word_integral(pole,word).items():
                result[output] += coefficient*value
        return clean(result)


@cache
def endpoint_letter(letter):
    polynomial = sp.Poly(letter,delta)
    exponent = min(monomial[0] for monomial, _ in polynomial.terms())
    coefficient = polynomial.coeff_monomial(delta**exponent)
    result = defaultdict(Fraction,logarithm(coefficient))
    result[delta] += exponent
    return clean(result)


def endpoint_limit(tensor):
    letters = {letter for word in tensor for letter in word}
    return substitute(tensor,{letter:endpoint_letter(letter) for letter in letters})


def primitive_symbol(z):
    # From the closed primitive P in qbar-leading-integral.md, using only
    # standard log-shuffle and Li_n symbol identities.
    source = {
        (0,0,1):Fraction(4),(0,1,0):Fraction(8),(1,0,0):Fraction(4),
        (0,1,1):Fraction(-16),(1,0,1):Fraction(-16),(1,1,0):Fraction(-16),
        (1,1,1):Fraction(32),
    }
    return substitute(source,{0:logarithm(z),1:logarithm(1+z)})


def serialize(tensor):
    return [
        {"word":[str(letter) for letter in word],"coefficient":str(value)}
        for word,value in sorted(tensor.items(),key=lambda item:tuple(map(str,item[0])))
    ]


def highest_log():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory/"qbar-leading-log.json").read_text())
    integrator = LinearIntegrator(((u,None),(1,sp.Integer(0)),(1,-u),(u,-1/u)))
    tensors = {
        name:{(i,j):Fraction(value) for i,row in enumerate(matrix)
              for j,value in enumerate(row) if Fraction(value)}
        for name,matrix in data["matrix"].items()
    }
    integral = integrator.integrate
    first = add((-1,integral(tensors["even1"],0)),
                (2,integral(tensors["even1"],-u)),
                (-1,integral(tensors["even2"],0)))
    second = add((-1,integral(tensors["even4"],0)),
                 (2,integral(tensors["even4"],-1/u)),
                 (-1,integral(tensors["even2"],0)),
                 (-1,integral(tensors["triangle1"],0)))
    result = {"scope":"Pure symbols multiplying 1/[(1-u)v] and 1/[(1-u)w]",
              "cutoff":"delta < tau < 1/delta","sector":{}}
    for name,tensor in (("A",first),("B",second)):
        scale = 1/u if name == "A" else u
        primitive_difference = add((1,primitive_symbol(scale/delta)),
                                   (-1,primitive_symbol(scale*delta)))
        if tensor != primitive_difference:
            raise ValueError("Finite-cutoff integration differs from the closed primitive")
        limit = endpoint_limit(tensor)
        result["sector"][name] = {
            "finite_cutoff_primitive_match":True,
            "finite_cutoff_word_count":len(tensor),
            "endpoint_word_count":len(limit),
            "finite_cutoff_symbol":serialize(tensor),
            "endpoint_symbol":serialize(limit),
        }
    (directory/"qbar-linear-highest-log.json").write_text(json.dumps(result,indent=2)+"\n")
    print({name:{key:value for key,value in item.items() if key.endswith("count")}
           for name,item in result["sector"].items()})


def single_even(use_x_cutoff=False):
    directory = Path(__file__).resolve().parent
    data = json.loads((directory/"qbar-single-log-even.json").read_text())
    letters = {"u":(u,None),"v":(v,None),"w":(w,None),
               "1-u":(1-u,None),"1-v":(1-v,None),"1-w":(1-w,None),
               "tau":(1,sp.Integer(0)),"1+tau":(1,sp.Integer(-1)),
               "tau+u":(1,-u),"1+u*tau":(u,-1/u)}
    lower,upper = delta,1/delta
    if use_x_cutoff:
        def tau_map(point):
            return sp.cancel((v*point-u*w)*(point+1)/((w-v*point)*(point+u)))
        lower,upper = tau_map(u*w/v+delta),tau_map(w/v-delta)
    integrator = LinearIntegrator(letters,lower,upper)
    result = {"scope":"Two complete pure single-log components, before external prefactors",
              "cutoff":"u*w/v+delta < x < w/v-delta" if use_x_cutoff else "delta < tau < 1/delta",
              "tau_endpoint":[str(lower),str(upper)],"component":{}}
    for name,pole in (("even1",-u),("even4",-1/u)):
        source = data["component"][name]
        tensor = {tuple(word):Fraction(coefficient) for word,coefficient in source["word"]}
        integral = add((-1,integrator.integrate(tensor,0)),
                       (2,integrator.integrate(tensor,pole)))
        limit = endpoint_limit(integral)
        logarithms = {}
        reconstructed = defaultdict(Fraction)
        for power in range(5):
            component = {}
            for word,coefficient in limit.items():
                prefix = word if power == 0 else word[:-power]
                suffix = () if power == 0 else word[-power:]
                if delta not in prefix and suffix == (delta,)*power:
                    component[prefix] = coefficient
                    for full_word,multiplicity in shuffle_words((delta,)*power,prefix).items():
                        reconstructed[full_word] += coefficient*multiplicity
            if component:
                logarithms[str(power)] = serialize(component)
        if clean(reconstructed) != limit:
            raise ValueError("Endpoint logarithm decomposition does not reconstruct integral")
        result["component"][name] = {
            "external_prefactor":"1/[(1-u)v]" if name == "even1" else "1/[(1-u)w]",
            "input_word_count":len(tensor),"finite_cutoff_word_count":len(integral),
            "endpoint_word_count":len(limit),
            "finite_cutoff_symbol":serialize(integral),"endpoint_symbol":serialize(limit),
            "cutoff_log_coefficient":logarithms,"cutoff_log_reconstruction":True,
        }
    output = "qbar-linear-single-even-x-cutoff.json" if use_x_cutoff else "qbar-linear-single-even.json"
    (directory/output).write_text(json.dumps(result,indent=2)+"\n")
    print({name:{"finite_cutoff_words":len(item["finite_cutoff_symbol"]),
                 "endpoint_words":len(item["endpoint_symbol"]),
                 "cutoff_log_counts":{k:len(value) for k,value in item["cutoff_log_coefficient"].items()}}
           for name,item in result["component"].items()})


def triangle_residual():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory/"qbar-triangle-q3.json").read_text())
    letters = {1:(u,None),2:(v,None),3:(1-u,None),4:(1-v,None),
               5:(1-w,None),6:(w,None),7:(1,sp.Integer(0)),
               8:(1,sp.Integer(-1)),9:(1,-u),10:(v,w/v),11:(v,u*w/v)}
    lower,upper = u*w/v+delta,w/v-delta
    integrator = LinearIntegrator(letters,lower,upper)
    tensor = {tuple(word):Fraction(coefficient)
              for word,coefficient in data["residual_old_alphabet"]}
    integral = add(
        (1,integrator.integrate(tensor,sp.Integer(-1))),
        (1,integrator.integrate(tensor,-u)),
        (-1,integrator.integrate(tensor,u*w/v)),
        (-1,integrator.integrate(tensor,w/v)),
    )
    limit = endpoint_limit(integral)
    logarithms = {}
    reconstructed = defaultdict(Fraction)
    for power in range(5):
        coefficient_tensor = {}
        for word,coefficient in limit.items():
            prefix = word if power == 0 else word[:-power]
            suffix = () if power == 0 else word[-power:]
            if delta not in prefix and suffix == (delta,)*power:
                coefficient_tensor[prefix] = coefficient
                for full_word,multiplicity in shuffle_words((delta,)*power,prefix).items():
                    reconstructed[full_word] += coefficient*multiplicity
        if coefficient_tensor:
            logarithms[str(power)] = serialize(coefficient_tensor)
    if clean(reconstructed) != limit:
        raise ValueError("Triangle endpoint logarithms fail reconstruction")
    result = {
        "scope":"Pure integral of triangle2 F1 minus16 Q3; external1/(vw) excluded",
        "cutoff":"u*w/v+delta < x < w/v-delta",
        "input_word_count":len(tensor),"finite_cutoff_word_count":len(integral),
        "endpoint_word_count":len(limit),"cutoff_log_reconstruction":True,
        "finite_cutoff_symbol":serialize(integral),"endpoint_symbol":serialize(limit),
        "cutoff_log_coefficient":logarithms,
    }
    (directory/"qbar-linear-triangle-residual.json").write_text(json.dumps(result,indent=2)+"\n")
    print({"input_words":len(tensor),"finite_cutoff_words":len(integral),
           "endpoint_words":len(limit),
           "cutoff_log_counts":{k:len(value) for k,value in logarithms.items()}})


if __name__ == "__main__":
    if "--triangle-residual" in sys.argv:
        triangle_residual()
    elif "--single-even-x-cutoff" in sys.argv:
        single_even(True)
    elif "--single-even" in sys.argv:
        single_even()
    else:
        highest_log()
