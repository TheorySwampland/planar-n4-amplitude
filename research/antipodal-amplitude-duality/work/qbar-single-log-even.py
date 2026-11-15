"""Reduce the even single-regulator-log symbols to longitudinal letters."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def substitute(symbol, images):
    result = defaultdict(Fraction)
    for word, coefficient in symbol.items():
        for term in product(*(images[index].items() for index in word)):
            value = coefficient
            for _, exponent in term:
                value *= exponent
            result[tuple(letter for letter, _ in term)] += value
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def main():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory / "qbar-source-assembly.json").read_text())
    images = {index: {f"factor{index}": 1} for index in range(21)}
    for index, name in enumerate(["epsilon", "u", "v", "1-u", "1-v", "1-w", "w"]):
        images[index] = {name: 1}
    images[7] = {"1+tau": 1, "1-u": -2, "x+u": 1, "vx-w": 1}
    images[8] = {"tau": 1, "vx-uw": -1, "vx-w": 1, "x+u": 1}
    images[9] = {"x+u": 1}
    images[10] = {"vx-w": 1}
    images[11] = {"vx-uw": 1}
    images[13] = {"tau+u": 1, "1-u": -1, "x+u": 1, "vx-w": 1}
    images[14] = {"1+u*tau": 1, "1-u": -1, "x+u": 1, "vx-w": 1}
    conic = {"x+u", "vx-w", "vx-uw"}
    result = {
        "scope": "Weight-three coefficient F_1 in F=sum log(epsilon)^k/k! F_k",
        "convention": "w=1-u-v; letters are multiplicative classes modulo constants",
        "substitution": {str(index): expression for index, expression in images.items()},
        "component": {},
    }
    for name in ("even1", "even2", "even4"):
        tensor = {
            tuple(word): Fraction(value, source["common_denominator"])
            for word, value in source["component_log_coefficient"][name]["1"]
        }
        reduced = substitute(tensor, images)
        residual = {word: coefficient for word, coefficient in reduced.items() if conic.intersection(word)}
        result["component"][name] = {
            "input_word_count": len(tensor),
            "word_count": len(reduced),
            "conic_word_count": len(residual),
            "alphabet": sorted({letter for word in reduced for letter in word}),
            "word": [[list(word), str(coefficient)] for word, coefficient in sorted(reduced.items())],
        }
    (directory / "qbar-single-log-even.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({name: {key: value for key, value in item.items() if key != "word"}
        for name, item in result["component"].items()}, indent=2))


if __name__ == "__main__":
    main()
