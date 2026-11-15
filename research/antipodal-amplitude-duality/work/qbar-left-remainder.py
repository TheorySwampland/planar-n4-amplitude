# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Compare regional maximal symbols of R4^(2) with independent R3^(2)."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from pathlib import Path
import json

import sympy as sp

u,v,tt,eps=sp.symbols("u v tt eps")


@cache
def letter_image(expression):
    expression=sp.cancel(expression)
    result=defaultdict(int)
    for sign,polynomial in ((1,sp.numer(expression)),(-1,sp.denom(expression))):
        for factor,power in sp.factor_list(polynomial,u,v,tt)[1]:
            normalized=sp.Poly(factor,u,v,tt).monic().as_expr()
            result[normalized]+=sign*power
    return {factor:power for factor,power in result.items() if power}


def substitute(tensor,images):
    result=tensor
    stage=[len(tensor)]
    for slot in range(4):
        next_tensor=defaultdict(Fraction)
        for word,coefficient in result.items():
            for letter,power in images[word[slot]].items():
                next_tensor[word[:slot]+(letter,)+word[slot+1:]]+=coefficient*power
        result={word:coefficient for word,coefficient in next_tensor.items() if coefficient}
        stage.append(len(result))
    return result,stage


def serialize(tensor):
    return [[list(map(str,word)),str(coefficient)] for word,coefficient in
            sorted(tensor.items(),key=lambda item:tuple(map(str,item[0])))]


def main():
    directory=Path(__file__).resolve().parent
    source=json.loads((directory/"qbar-left-remainder-symbol.json").read_text())
    source={tuple(term["word"]):Fraction(term["coefficient"].replace(" ","")) for term in source}
    lower=json.loads((directory/"three-point-source.json").read_text())["primitive_symbol"]
    lower={tuple(term["word"]):Fraction(term["coefficient"]) for term in lower}
    lower_letters={"u":u,"v":v,"w":1-u-v,"1-u":1-u,"1-v":1-v,"1-w":u+v}
    lower,_=substitute(lower,{key:letter_image(value) for key,value in lower_letters.items()})
    result={"scope":"Regional leading maximal symbols only; transverse endpoint integral not evaluated",
            "region":{}}
    for region in ("soft","nested"):
        data=json.loads((directory/f"qbar-left-remainder-{region}-alphabet.json").read_text())
        images={}
        for row in data:
            expression=sp.sympify(row["leading_factor"].replace("^","**"),locals={"u":u,"v":v,"tt":tt})
            image=defaultdict(int,letter_image(expression))
            image[eps]+=row["epsilon_power"]
            images[row["original_index"]]={key:value for key,value in image.items() if value}
        pulled,stage=substitute(source,images)
        difference=defaultdict(Fraction,pulled)
        for word,coefficient in lower.items():
            difference[word]-=coefficient
        difference={word:coefficient for word,coefficient in difference.items() if coefficient}
        fields={"stage_word_count":stage,"lower_remainder_words":len(lower),
                "difference_word_count":len(difference),
                "regulator_word_count":sum(eps in word for word in pulled),
                "regional_parameter_word_count":sum(any(letter.has(tt) for letter in word) for word in pulled),
                "pulled_symbol":serialize(pulled),"difference_symbol":serialize(difference)}
        result["region"][region]=fields
        print(region,{key:value for key,value in fields.items() if not key.endswith("symbol")})
    (directory/"qbar-left-remainder.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
