# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Highest-length first collinear jets from the stored physical scalar modules.

This does not recompute the two-loop pairing. It applies a new jet operation
to the independently constructed physical symbols encoded by those modules.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product, permutations
from pathlib import Path
import hashlib
import json

import sympy as sp


@cache
def shuffles(left,right):
    if not left:
        return {right:1}
    if not right:
        return {left:1}
    result = defaultdict(int)
    for word,value in shuffles(left[1:],right).items():
        result[(left[0],)+word] += value
    for word,value in shuffles(left,right[1:]).items():
        result[(right[0],)+word] += value
    return dict(result)


def shuffle(first,second):
    result = defaultdict(Fraction)
    for left,a in first.items():
        for right,b in second.items():
            for word,value in shuffles(left,right).items():
                result[word] += a*b*value
    return {word:value for word,value in result.items() if value}


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items():
            result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def main():
    directory = Path(__file__).resolve().parent
    source_path = directory/"physical-connection.json"
    source = json.loads(source_path.read_text())
    def reconstruct(key):
        matrices = []
        for letter in "abcdef":
            rows = defaultdict(list)
            for row,column,value in source[key][letter]:
                rows[column].append((row,Fraction(value)))
            matrices.append(rows)
        result = {}
        for word in product(range(6),repeat=4):
            state = {0:Fraction(1)}
            for letter in word:
                next_state = defaultdict(Fraction)
                for column,value in state.items():
                    for row,coefficient in matrices[letter][column]:
                        next_state[row] += value*coefficient
                state = dict(next_state)
            if state.get(13):
                result[word] = state[13]
        return result
    amplitude = reconstruct("amplitude_residue_matrix_sparse")
    form_factor = reconstruct("form_factor_residue_matrix_sparse")
    qa = {(i+3,j):Fraction(-1) for i in range(3) for j in range(3) if i!=j}
    qf = {(j,i+3):Fraction(-1) for i in range(3) for j in range(3) if i!=j}
    remainders = {
        "amplitude":add((1,amplitude),(-Fraction(1,2),shuffle(qa,qa))),
        "form_factor":add((1,form_factor),(-Fraction(1,2),shuffle(qf,qf))),
    }
    # a,b,c,d,e,f expressed in u,v,w,1-u,1-v,1-w.
    images = ({0:1,1:-1,2:-1},{0:-1,1:1,2:-1},{0:-1,1:-1,2:1},
              {0:-1,3:1},{1:-1,4:1},{2:-1,5:1})
    def primitive(tensor):
        result = defaultdict(Fraction)
        for word,value in tensor.items():
            for terms in product(*(images[letter].items() for letter in word)):
                coefficient = value
                for _,exponent in terms:
                    coefficient *= exponent
                result[tuple(index for index,_ in terms)] += coefficient
        return {word:value for word,value in result.items() if value}
    # The normal cone retains log(v): u,1-w -> U; w,1-u -> V; v -> L.
    normal = {0:0,1:2,2:1,3:1,5:0}
    u = sp.symbols("u")
    regular_kernel = {2:-1/(1-u),4:-1,5:1/u}
    results = {}
    for name,tensor in remainders.items():
        primitive_tensor = primitive(tensor)
        leading = defaultdict(Fraction)
        jet = defaultdict(lambda:sp.Integer(0))
        for word,value in primitive_tensor.items():
            if all(index in normal for index in word):
                leading[tuple(normal[index] for index in word)] += value
            if word[-1] not in regular_kernel or not all(index in normal for index in word[:-1]):
                continue
            jet[tuple(normal[index] for index in word[:-1])] += regular_kernel[word[-1]]*sp.Rational(value.numerator,value.denominator)
        leading = {word:value for word,value in leading.items() if value}
        jet = {word:sp.factor(value) for word,value in jet.items() if sp.factor(value)}
        assert not leading
        results[name] = jet
    expected = {(1,0,0):-8/(u*(1-u)),(0,1,1):-8/(u*(1-u))}
    expected.update({word:4/(u*(1-u)) for word in permutations((0,1,2))})
    assert not results["amplitude"]
    assert set(results["form_factor"]) == set(expected)
    assert all(sp.cancel(results["form_factor"][word]-value)==0 for word,value in expected.items())
    record = {
        "scope":"Maximal length-three symbols of the first v coefficient of the two-loop physical logarithmic remainders",
        "input":"physical-connection.json: independent pre-duality integrated-formula modules",
        "input_sha256":hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "subtraction":"R^(2)=BDS-like coefficient^(2)−(one-loop BDS-like coefficient)^2/2 at length four",
        "boundary":"v→0 at fixed 0<u<1; w=1-u-v; regulator log is retained",
        "jet_alphabet":["u","1-u","v"],
        "primitive_regular_kernel":{"w":"-1/(1-u)","1-v":"-1","1-w":"1/u"},
        "leading_length_four_word_count":{"amplitude":0,"form_factor":0},
        "first_v_length_three_word_count":{name:len(tensor) for name,tensor in results.items()},
        "first_v_length_three_symbol":{name:[[list(word),str(value)] for word,value in sorted(tensor.items())]
                                       for name,tensor in results.items()},
        "form_factor_function_representative":"[8 Li3(u)+8 Li3(1-u)+4 log(u)log(1-u)log(v)]/[u(1-u)]",
        "caution":"The representative fixes only the length-three symbol, not zeta terms or lower-length parts of the full first jet",
        "pairing_recomputed":False,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key!="first_v_length_three_symbol"})


if __name__ == "__main__":
    main()
