# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Compute the third cyclic even coefficient and its collinear/reflection relations."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import runpy

import sympy as sp


def combine(*terms):
    result = defaultdict(Fraction)
    for scale, tensor in terms:
        for word, coefficient in tensor.items():
            result[word] += scale * coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def logarithmic_component(tensor, power):
    result = {}
    for word, coefficient in tensor.items():
        prefix = word if power == 0 else word[:-power]
        suffix = () if power == 0 else word[-power:]
        if 0 not in prefix and suffix == (0,) * power:
            result[prefix] = coefficient
    return result


def records(tensor):
    return [[list(word), str(value)] for word, value in sorted(tensor.items())]


def reflection_images(alphabet):
    u, v, x = sp.symbols("u v x")
    w = 1-u-v
    factors = [sp.sympify(expression.replace("^", "**")) for expression in alphabet[1:]]
    def normalized(polynomial):
        return sp.Poly(polynomial, u, v, x).monic().as_expr()
    lookup = {normalized(polynomial): index+1 for index, polynomial in enumerate(factors)}
    images = {0: {0: Fraction(1), 2: Fraction(-1, 2), 6: Fraction(1, 2)}}
    for index, polynomial in enumerate(factors, 1):
        transformed = sp.cancel(polynomial.subs({v: w, x: u/x}, simultaneous=True))
        result = defaultdict(Fraction)
        for sign, part in ((1, sp.numer(transformed)), (-1, sp.denom(transformed))):
            for factor, exponent in sp.factor_list(part, u, v, x)[1]:
                result[lookup[normalized(factor)]] += sign*exponent
        images[index] = {letter: value for letter, value in result.items() if value}
    return images


def main():
    directory = Path(__file__).resolve().parent
    utilities = runpy.run_path(str(directory / "qbar-symbol-pullback.py"))
    reduction = runpy.run_path(str(directory / "qbar-single-log-even.py"))
    source = json.loads((directory / "qbar-source-symbol.json").read_text())
    alphabet = json.loads((directory / "qbar-longitudinal-alphabet.json").read_text())
    cyclic = json.loads((directory / "qbar-cyclic-alphabet.json").read_text())
    known = json.loads((directory / "qbar-symbol-pullback.json").read_text())
    reduced_known = json.loads((directory / "qbar-single-log-even.json").read_text())
    images = {
        index: [(i, exponent) for i, exponent in enumerate(row) if exponent]
        for index, row in zip(alphabet["letter_index"], alphabet["letter_matrix"])
    }
    cycle = {
        row["original_index"]: [
            (term["index"], Fraction(term["exponent"].replace(" ", "")))
            for term in row["image"]
        ]
        for row in cyclic
    }
    transformed, letter_denominator = utilities["cyclic_images"](images, cycle, 2)
    numerator, denominator, stages = utilities["pullback"](source["even"], transformed)
    denominator *= letter_denominator ** 4
    even3 = {word: Fraction(value, denominator) for word, value in numerator.items()}
    even2_data = known["cyclic_component"]["even2"]
    triangle_data = known["component"]["triangle"]
    even2 = {tuple(word): Fraction(value, even2_data["common_denominator"])
             for word, value in even2_data["word"]}
    triangle1 = {tuple(word): Fraction(value, triangle_data["common_denominator"])
                 for word, value in triangle_data["word"]}
    total = combine((1, even2), (1, even3), (1, triangle1))
    components = {}
    replacement = {int(index): expression for index, expression in reduced_known["substitution"].items()}
    for power in range(3):
        tensor = logarithmic_component(even3, power)
        relation = combine(
            (1, logarithmic_component(even2, power)),
            (1, tensor),
            (1, logarithmic_component(triangle1, power)),
        )
        reduced = reduction["substitute"](tensor, replacement)
        components[str(power)] = {
            "weight": 4-power,
            "word_count": len(tensor),
            "relation_residual_word_count": len(relation),
            "symbol": records(tensor),
            "reduced_word_count": len(reduced),
            "reduced_alphabet": sorted({letter for word in reduced for letter in word}),
            "reduced_symbol": records(reduced),
        }
    signs = {}
    for second in (-1, 1):
        for third in (-1, 1):
            candidate = combine((1, even2), (second, even3), (third, triangle1))
            if not candidate:
                signs[f"1,{second},{third}"] = True
    reflected_images = reflection_images(alphabet["matrix_basis"])
    def known_tensor(item):
        return {tuple(word): Fraction(value, item["common_denominator"]) for word, value in item["word"]}
    tensors = {
        "even1": known_tensor(known["component"]["even"]),
        "even2": even2, "even3": even3,
        "even4": known_tensor(known["cyclic_component"]["even4"]),
        "triangle1": triangle1,
        "triangle2": known_tensor(known["cyclic_component"]["triangle2"]),
    }
    covariance = {}
    for target, original in (("even3", "even2"), ("even4", "even1"),
                             ("triangle1", "triangle1"), ("triangle2", "triangle2")):
        transformed = reduction["substitute"](tensors[original], reflected_images)
        residue = combine((1, tensors[target]), (-1, transformed))
        covariance[f"R({original})={target}"] = len(residue)
        if residue:
            raise ValueError(f"Reflection covariance failed for {original}")
    result = {
        "scope": "Third cyclic even coefficient at leading fixed-longitudinal normal cone; maximal symbols only",
        "cyclic_power": 2,
        "old_alphabet": alphabet["matrix_basis"],
        "stage_word_count": stages,
        "raw_common_denominator": denominator,
        "full_symbol_word_count": len(even3),
        "full_collinear_relation_residual_word_count": len(total),
        "vanishing_sign_relation": signs,
        "reflection_variable_map": "(u,v,w,x,epsilon) -> (u,w,v,u/x,epsilon*sqrt(w/v)); tau -> 1/tau",
        "reflection_log_matrix": {str(index): {str(letter): str(value) for letter, value in image.items()}
                                  for index, image in reflected_images.items()},
        "reflection_covariance_residual_word_count": covariance,
        "logarithmic_convention": "F=sum_k log(epsilon)^k/k! F_k",
        "component": components,
    }
    (directory / "qbar-cyclic-relation.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "stage_word_count": stages,
        "full_relation_residual_words": len(total),
        "vanishing_sign_relation": signs,
        "reflection_covariance_residual_word_count": covariance,
        "component": {power:{key:value for key,value in item.items() if key not in {"symbol","reduced_symbol"}}
                      for power,item in components.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
