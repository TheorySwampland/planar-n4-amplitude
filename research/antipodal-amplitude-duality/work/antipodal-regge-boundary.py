# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Boundary first-entry cut selected by the antipodal first-power jet."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path
import hashlib
import json

import sympy as sp


@cache
def shuffle_word(a,b):
    if not a: return {b:1}
    if not b: return {a:1}
    result = defaultdict(int)
    for word,value in shuffle_word(a[1:],b).items(): result[a[:1]+word] += value
    for word,value in shuffle_word(a,b[1:]).items(): result[b[:1]+word] += value
    return dict(result)


def shuffle(a,b):
    result = defaultdict(Fraction)
    for left,x in a.items():
        for right,y in b.items():
            for word,m in shuffle_word(left,right).items(): result[word] += x*y*m
    return {word:value for word,value in result.items() if value}


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items(): result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def main():
    directory = Path(__file__).resolve().parent
    path = directory/"physical-connection.json"
    source = json.loads(path.read_text())
    matrices = []
    for letter in "abcdef":
        matrix = defaultdict(list)
        for row,column,value in source["amplitude_residue_matrix_sparse"][letter]:
            matrix[column].append((row,Fraction(value)))
        matrices.append(matrix)
    amplitude = {}
    for word in product(range(6),repeat=4):
        state = {0:Fraction(1)}
        for letter in word:
            next_state = defaultdict(Fraction)
            for column,value in state.items():
                for row,c in matrices[letter][column]: next_state[row] += c*value
            state = dict(next_state)
        if state.get(13): amplitude[word] = state[13]
    one_loop = {(i+3,j):Fraction(-1) for i in range(3) for j in range(3) if i!=j}
    remainder = add((1,amplitude),(-Fraction(1,2),shuffle(one_loop,one_loop)))
    images = ({0:1,1:-1,2:-1},{0:-1,1:1,2:-1},{0:-1,1:-1,2:1},
              {0:-1,3:1},{1:-1,4:1},{2:-1,5:1})
    primitive = defaultdict(Fraction)
    for word,value in remainder.items():
        for choices in product(*(images[i].items() for i in word)):
            coefficient = value
            for _,exponent in choices: coefficient *= exponent
            primitive[tuple(i for i,_ in choices)] += coefficient
    primitive = {word:value for word,value in primitive.items() if value}
    first = [{word[1:]:value for word,value in primitive.items() if word[0]==i} for i in range(6)]
    # primitive u=Dv+Dw, v=Du+Dw, w=Du+Dv.
    cuts = {"hat_u":add((-Fraction(1,2),first[0]),(Fraction(1,2),first[1]),(Fraction(1,2),first[2])),
            "hat_v":add((Fraction(1,2),first[0]),(-Fraction(1,2),first[1]),(Fraction(1,2),first[2])),
            "hat_w":add((Fraction(1,2),first[0]),(Fraction(1,2),first[1]),(-Fraction(1,2),first[2]))}
    reconstructed = defaultdict(Fraction)
    first_map = {"hat_u":{1:1,2:1,4:-1,5:-1},
                 "hat_v":{0:1,2:1,3:-1,5:-1},
                 "hat_w":{0:1,1:1,3:-1,4:-1}}
    for name,tensor in cuts.items():
        for letter,c in first_map[name].items():
            for tail,value in tensor.items(): reconstructed[(letter,)+tail] += c*value
    assert {word:value for word,value in reconstructed.items() if value} == primitive
    normal = {0:0,1:2,2:1,3:1,5:0}
    def leading(tensor):
        result = defaultdict(Fraction)
        for word,value in tensor.items():
            if all(i in normal for i in word): result[tuple(normal[i] for i in word)] += value
        return {word:value for word,value in result.items() if value}
    boundary = {name:leading(tensor) for name,tensor in cuts.items()}
    assert not leading(primitive)
    assert not boundary["hat_u"] and not boundary["hat_w"]

    u,v = sp.symbols("u v",positive=True)
    b,w = 1-u,1-u-v
    jet = json.loads((directory/"physical-collinear-symbol-jet.json").read_text())
    expected_jet = {tuple(word):sp.sympify(value,locals={"u":u})
                    for word,value in jet["first_v_length_three_symbol"]["form_factor"]}
    cut_jet = {word[::-1]:-sp.Rational(value.numerator,value.denominator)/(u*b)
               for word,value in boundary["hat_v"].items()}
    assert set(cut_jet) == set(expected_jet)
    assert all(sp.cancel(value-expected_jet[word])==0 for word,value in cut_jet.items())
    log_u,log_b,log_v = ({(i,):Fraction(1)} for i in range(3))
    y = add((1,log_v),(-1,log_u),(-1,log_b))
    representative = add((-8,{(1,0,0):Fraction(-1)}),(-8,{(0,1,1):Fraction(-1)}),
                         (8,shuffle(log_u,{(1,0):Fraction(-1)})),
                         (8,shuffle(log_b,{(0,1):Fraction(-1)})),
                         (-4,shuffle(shuffle(log_u,log_b),y)))
    assert representative == boundary["hat_v"]
    hat_u,hat_v,hat_w = v*w/((1-v)*(1-w)),u*w/((1-u)*(1-w)),u*v/((1-u)*(1-v))
    assert sp.cancel((1-hat_v)-v/(b*(u+v))) == 0
    assert sp.cancel(sp.limit(hat_u/(1-hat_v),v,0)-b*b) == 0
    assert sp.cancel(sp.limit(hat_w/(1-hat_v),v,0)-u*u) == 0
    record = {
        "scope":"Algebraic first-entry boundary test from independently constructed amplitude data; physical discontinuity requires a continuation prescription",
        "input_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
        "boundary_alphabet":["u","1-u","v"],
        "first_entry_boundary":{"hat_u":"log(v)+log((1-u)/u)","hat_v":"0","hat_w":"log(v)-log((1-u)/u)"},
        "boundary_cut_word_count":{name:len(tensor) for name,tensor in boundary.items()},
        "boundary_cut_symbol":{name:[[list(word),str(value)] for word,value in sorted(tensor.items())] for name,tensor in boundary.items()},
        "highest_jet_identity":"S_(n-1)(FF first v power)=-rev(Phi D_hat_v)/[u(1-u)]",
        "two_loop_independent_jet_match":True,
        "cut_representative":"8[-Li3(u)-Li3(1-u)+log(u)Li2(u)+log(1-u)Li2(1-u)]-4log(u)log(1-u)Y",
        "Y":"log(v)-log(u)-log(1-u)=Lead log(1-hat_v)",
        "MRK_reduced_ratio":{"hat_u/(1-hat_v)":"(1-u)^2","hat_w/(1-hat_v)":"u^2"},
        "real_Regge_coordinate":"z=(1-u)/u; reduced ratios=z^2/(1+z)^2,1/(1+z)^2",
        "clockwise_cut_convention":"If cut/pullback/limit commute, Disc_hat_v=-2*pi*i*D_hat_v at highest iterated length",
        "caution":"No all-loop physical equation, MPL theorem, or general commutation of discontinuity and restriction is assumed",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key!="boundary_cut_symbol"})


if __name__ == "__main__":
    main()
