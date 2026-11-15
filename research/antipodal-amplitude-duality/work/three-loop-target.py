"""Import an independent pre-duality three-loop form-factor symbol target.

The downloaded ancillary file is parsed as data; it is not executed.
"""

from collections import defaultdict, Counter
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path
import hashlib
import json
import re


def clean(tensor):
    return {word:value for word,value in tensor.items() if value}


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items():
            result[word] += scale*value
    return clean(result)


@cache
def shuffle_words(left,right):
    if not left:
        return {right:1}
    if not right:
        return {left:1}
    result = Counter()
    for word,multiplicity in shuffle_words(left[1:],right).items():
        result[(left[0],)+word] += multiplicity
    for word,multiplicity in shuffle_words(left,right[1:]).items():
        result[(right[0],)+word] += multiplicity
    return dict(result)


def shuffle(left,right):
    result = defaultdict(Fraction)
    for first,x in left.items():
        for second,y in right.items():
            for word,multiplicity in shuffle_words(first,second).items():
                result[word] += x*y*multiplicity
    return clean(result)


def parse_assignment(text,name):
    match = re.search(r"(?ms)^"+re.escape(name)+r"\s*=\s*(.*?);",text)
    if match is None:
        raise ValueError(f"Missing source assignment {name}")
    body = re.sub(r"\s+","",match.group(1))
    pattern = re.compile(r"([+-]?(?:\d+(?:/\d+)?)?)\*?SB\[([uvwxzy,]+)\]")
    matches = list(pattern.finditer(body))
    if "".join(item.group(0) for item in matches) != body:
        raise ValueError(f"Unparsed source syntax in {name}")
    alphabet = {letter:index for index,letter in enumerate("uvwxyz")}
    result = defaultdict(Fraction)
    for item in matches:
        coefficient = item.group(1)
        coefficient = "1" if coefficient in ("","+") else "-1" if coefficient == "-" else coefficient
        word = tuple(alphabet[letter] for letter in item.group(2).split(","))
        result[word] += Fraction(coefficient)
    return clean(result)


def substitute(tensor,images):
    result = defaultdict(Fraction)
    for word,coefficient in tensor.items():
        for factors in product(*(images[letter].items() for letter in word)):
            value = coefficient
            target = tuple(letter for letter,_ in factors)
            for _,exponent in factors:
                value *= exponent
            result[target] += value
    return clean(result)


def records(tensor):
    return [[list(word),str(value)] for word,value in sorted(tensor.items())]


def main():
    directory = Path(__file__).resolve().parent
    source = directory/"source/arxiv-2012.12286v2/anc/cEandRsymbols.txt"
    text = source.read_text()
    e1,e2,e3,published = (parse_assignment(text,name) for name in
                         ("cE1symb","cE2symb","cE3symb","R3symb"))
    remainder = add((1,e3),(-1,shuffle(e1,e2)),
                    (Fraction(1,3),shuffle(shuffle(e1,e1),e1)))
    if remainder != published:
        raise ValueError("Logarithmic conversion disagrees with independently supplied R3symb")
    # Inverse of a=u/(vw), b=v/(wu), c=w/(uv), d=(1-u)/u, etc.
    half = Fraction(1,2)
    images = ({1:-half,2:-half},{0:-half,2:-half},{0:-half,1:-half},
              {1:-half,2:-half,3:1},{0:-half,2:-half,4:1},{0:-half,1:-half,5:1})
    a1,a2,a3 = (substitute(tensor,images) for tensor in (e1,e2,e3))
    abc_remainder = add((1,a3),(-1,shuffle(a1,a2)),
                        (Fraction(1,3),shuffle(shuffle(a1,a1),a1)))
    tails = [defaultdict(Fraction) for _ in range(6)]
    for word,value in remainder.items():
        tails[word[-1]][word[:-1]] += value
    tails = list(map(clean,tails))
    if any(add((1,tails[i]),(1,tails[i+3])) for i in range(3)):
        raise ValueError("Remainder does not have the expected d,e,f final-letter form")
    result = {
        "source":"arXiv:2012.12286v2, anc/cEandRsymbols.txt",
        "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "scope":"Independent three-loop BDS-like coefficient and logarithmic remainder maximal symbols",
        "construction":"R3^(3)=cE3-cE1 shuffle cE2+(cE1 shuffle cE1 shuffle cE1)/3",
        "direct_remainder_match":True,
        "primitive_alphabet":["u","v","w","1-u","1-v","1-w"],
        "abc_alphabet":["a","b","c","d","e","f"],
        "ratio_primitive_word_count":[len(e1),len(e2),len(e3)],
        "ratio_abc_word_count":[len(a1),len(a2),len(a3)],
        "remainder_primitive_word_count":len(remainder),
        "remainder_abc_word_count":len(abc_remainder),
        "ratio_three_loop_abc":records(a3),
        "remainder_three_loop_primitive":records(remainder),
        "remainder_three_loop_abc":records(abc_remainder),
        "final_tail_primitive":{name:records(tails[index]) for index,name in enumerate("uvwxyz")},
        "d_e_f_tail_primitive":{name:records(tails[index+3]) for index,name in enumerate("def")},
        "ordinary_derivative":{
            "u_at_fixed_v":{"d":"-1/(u*(1-u))","f":"1/(w*(1-w))"},
            "v_at_fixed_u":{"e":"-1/(v*(1-v))","f":"1/(w*(1-w))"},
        },
    }
    (directory/"three-loop-target.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
    print({key:value for key,value in result.items() if "count" in key or key=="direct_remainder_match"})
    print("d,e,f tail counts:",{name:len(value) for name,value in result["d_e_f_tail_primitive"].items()})


if __name__ == "__main__":
    main()
