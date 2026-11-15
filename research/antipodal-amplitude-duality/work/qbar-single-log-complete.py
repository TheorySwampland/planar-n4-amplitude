# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Combine the integrated fixed-longitudinal single-log source exactly.

All pieces use uw/v+delta < x < w/v-delta. This does not include physical
transverse endpoint regions or nonlinear BDS conversion.
"""

from collections import defaultdict, Counter
from fractions import Fraction
from pathlib import Path
import json

from qbar_linear_integration import shuffle_words


POLYNOMIAL_TO_LETTER = {
    "u":"u","v":"v","u + v - 1":"w","u - 1":"1-u",
    "v - 1":"1-v","u + v":"1-w","delta":"delta",
}


def old_tensor(data):
    return {tuple(POLYNOMIAL_TO_LETTER[letter] for letter in term["word"]):Fraction(term["coefficient"])
            for term in data["endpoint_symbol"]}


def physical_tensor(data):
    return {tuple(word):Fraction(coefficient) for word,coefficient in data["endpoint_symbol"]}


def combine(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items():
            result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def serialize(tensor):
    return [[list(word),str(value)] for word,value in sorted(tensor.items())]


def log_coefficients(tensor):
    coefficients = {}
    reconstructed = defaultdict(Fraction)
    for power in range(5):
        piece = {}
        for word,value in tensor.items():
            prefix = word if power == 0 else word[:-power]
            suffix = () if power == 0 else word[-power:]
            if "delta" not in prefix and suffix == ("delta",)*power:
                piece[prefix] = value
                for target,multiplicity in shuffle_words(("delta",)*power,prefix).items():
                    reconstructed[target] += value*multiplicity
        if piece:
            coefficients[str(power)] = serialize(piece)
    if {word:value for word,value in reconstructed.items() if value} != tensor:
        raise ValueError("Combined cutoff polynomial fails shuffle reconstruction")
    return coefficients


def main():
    directory = Path(__file__).resolve().parent
    def read(name):
        return json.loads((directory/name).read_text())
    even = read("qbar-linear-single-even-x-cutoff.json")["component"]
    e1,e4 = old_tensor(even["even1"]),old_tensor(even["even4"])
    i2 = physical_tensor(read("qbar-even2-descent.json"))
    i3 = physical_tensor(read("qbar-even3-descent.json"))
    remainder = old_tensor(read("qbar-linear-triangle-residual.json"))
    q3 = physical_tensor(read("qbar-q3-descent.json"))
    triangle = combine((1,remainder),(16,q3))
    first = combine((1,e1),(-1,i2),(1,triangle))
    second = combine((1,e4),(1,i3),(1,triangle))
    result = {
        "scope":"Integrated leading fixed-longitudinal coefficient of log epsilon, at maximalweight4",
        "excluded":"Transverse endpoint layers, nonlinear BDS term, positiveweightconstants",
        "cutoff":"u*w/v+delta < x < w/v-delta",
        "source":"A/[(1-u)*v]+B/[(1-u)*w]",
        "pure_integral_count":{"E1":len(e1),"E4":len(e4),"I2":len(i2),"I3":len(i3),
                               "triangle_remainder":len(remainder),"Q3":len(q3),"full_triangle2":len(triangle)},
        "sector":{},
    }
    for name,tensor in (("A",first),("B",second)):
        result["sector"][name] = {
            "word_count":len(tensor),"cutoff_word_count":dict(Counter(word.count("delta") for word in tensor)),
            "endpoint_symbol":serialize(tensor),"cutoff_log_coefficient":log_coefficients(tensor),
        }
    result["full_triangle2_endpoint_symbol"] = serialize(triangle)
    (directory/"qbar-single-log-complete.json").write_text(json.dumps(result,indent=2)+"\n")
    print({name:{"words":item["word_count"],"cutoff_words":item["cutoff_word_count"],
                 "log_coefficients":{key:len(value) for key,value in item["cutoff_log_coefficient"].items()}}
           for name,item in result["sector"].items()})


if __name__ == "__main__":
    main()
