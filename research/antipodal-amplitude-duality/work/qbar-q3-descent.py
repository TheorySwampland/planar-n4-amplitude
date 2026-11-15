# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Descend the Q3 endpoint symbol from its quadratic cover to simplex letters."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import sys

import sympy as sp
from qbar_linear_integration import u, v, r, delta, logarithm, shuffle_words


def transform(tensor, images):
    result = defaultdict(Fraction)
    for word, coefficient in tensor.items():
        for factors in product(*(images[letter].items() for letter in word)):
            new_word = tuple(letter for letter, _ in factors)
            value = coefficient
            for _, exponent in factors:
                value *= exponent
            result[new_word] += value
    return {word:value for word,value in result.items() if value}


def main():
    directory = Path(__file__).resolve().parent
    component = 2 if "--even2" in sys.argv else 3 if "--even3" in sys.argv else None
    input_name = f"qbar-linear-even{component}-cover.json" if component else "qbar-linear-triangle-q3.json"
    output_name = f"qbar-even{component}-descent.json" if component else "qbar-q3-descent.json"
    data = json.loads((directory/input_name).read_text())
    names = {str(symbol):symbol for symbol in (u,v,r,delta)}
    tensor = {
        tuple(sp.sympify(letter,locals=names) for letter in term["word"]):Fraction(term["coefficient"])
        for term in data["endpoint_symbol"]
    }
    physical_names = ["u","v","w","1-u","1-v","1-w","delta"]
    vr = sp.sympify(data["physical_v"],locals=names) if component else u*(1-u)/(u-r*r)
    wr = sp.sympify(data["physical_w"],locals=names) if component else -r*r*(1-u)/(u-r*r)
    physical_values = [u,vr,wr,1-u,1-vr,1-wr,delta]
    forward = {name:logarithm(value) for name,value in zip(physical_names,physical_values)}
    cover_basis = sorted(set().union(*(image for image in forward.values())),key=str)
    if not {letter for word in tensor for letter in word} <= set(cover_basis):
        raise ValueError("Unexpected cover letter outside the simplex image support")
    matrix = sp.Matrix([[forward[name].get(letter,0) for name in physical_names]
                        for letter in cover_basis])
    pivots = matrix.T.rref()[1]
    if len(pivots) != len(physical_names):
        raise ValueError("Physical alphabet map is not injective")
    selection = sp.zeros(len(pivots),len(cover_basis))
    for row,column in enumerate(pivots):
        selection[row,column] = 1
    inverse = matrix[list(pivots),:].inv()*selection
    backward = {
        letter:{name:Fraction(inverse[i,j]) for i,name in enumerate(physical_names) if inverse[i,j]}
        for j,letter in enumerate(cover_basis)
    }
    descended = transform(tensor,backward)
    if transform(descended,forward) != tensor:
        raise ValueError("Endpoint tensor has a genuine algebraic-cover component")
    coefficients = {}
    reconstructed = defaultdict(Fraction)
    for power in range(5):
        piece = {}
        for word,value in descended.items():
            prefix = word if power == 0 else word[:-power]
            suffix = () if power == 0 else word[-power:]
            if "delta" not in prefix and suffix == ("delta",)*power:
                piece[prefix] = value
                for target,multiplicity in shuffle_words(("delta",)*power,prefix).items():
                    reconstructed[target] += value*multiplicity
        if piece:
            coefficients[str(power)] = [[list(word),str(value)] for word,value in sorted(piece.items())]
    if {word:value for word,value in reconstructed.items() if value} != descended:
        raise ValueError("Descended cutoff polynomial fails reconstruction")
    output = {
        "scope":data["scope"]+"; descended endpoint symbol",
        "cutoff":"u*w/v+delta < x < w/v-delta","physical_alphabet":physical_names,
        "cover_alphabet":list(map(str,cover_basis)),"alphabet_rank":matrix.rank(),
        "descent_reconstruction":True,"cover_word_count":len(tensor),
        "physical_word_count":len(descended),
        "endpoint_symbol":[[list(word),str(value)] for word,value in sorted(descended.items())],
        "cutoff_log_coefficient":coefficients,
    }
    (directory/output_name).write_text(json.dumps(output,indent=2)+"\n")
    print({"cover_words":len(tensor),"physical_words":len(descended),
           "cutoff_log_counts":{k:len(value) for k,value in coefficients.items()}})


if __name__ == "__main__":
    main()
