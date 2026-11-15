# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact regional pullback of all downloaded two-loop NMHV coefficients."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import lcm
from pathlib import Path
import json
import sympy as sp

u, v, tt, h = sp.symbols("u v tt h")


@cache
def factor_image(expression):
    expression = sp.cancel(expression)
    result = defaultdict(int)
    for sign, polynomial in ((1, sp.numer(expression)), (-1, sp.denom(expression))):
        for factor, power in sp.factor_list(polynomial, u, v, tt)[1]:
            normalized = sp.Poly(factor, u, v, tt).monic().as_expr()
            result[normalized] += sign * power
    return {factor: power for factor, power in result.items() if power}


def compose(images, cycle, power):
    current = images
    for _ in range(power):
        following = {}
        for index in images:
            row = cycle[index]
            expanded = defaultdict(Fraction)
            for target, coefficient in row.items():
                for letter, exponent in current[target].items():
                    expanded[letter] += coefficient * exponent
            following[index] = {key: value for key, value in expanded.items() if value}
        current = following
    return current


def substitute(tensor, images):
    stages = [len(tensor)]
    for slot in range(4):
        expanded = defaultdict(Fraction)
        for word, coefficient in tensor.items():
            for letter, exponent in images[word[slot]].items():
                expanded[word[:slot] + (letter,) + word[slot + 1:]] += coefficient * exponent
        tensor = {word: coefficient for word, coefficient in expanded.items() if coefficient}
        stages.append(len(tensor))
    return tensor, stages


def linear_combination(component, weights):
    result = defaultdict(Fraction)
    for name, multiplier in weights.items():
        for word, coefficient in component[name].items():
            result[word] += multiplier * coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def encoded(tensor, basis, stages=None):
    denominator = lcm(*(value.denominator for value in tensor.values())) if tensor else 1
    result = {
        "common_denominator": denominator,
        "word_count": len(tensor),
        "regulator_word_count": sum(h in [basis[index] for index in word] for word in tensor),
        "regional_parameter_word_count": sum(any(basis[index].has(tt) for index in word) for word in tensor),
        "word": [[list(word), int(value * denominator)] for word, value in sorted(tensor.items())],
    }
    if stages is not None:
        result["stage_word_count"] = stages
    return result


def main():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory / "qbar-source-symbol.json").read_text())
    source = {name: {tuple(row["word"]): Fraction(row["coefficient"].replace(" ", "")) for row in rows}
              for name, rows in data.items()}
    cycle = {row["original_index"]: {term["index"]: Fraction(term["exponent"].replace(" ", ""))
                                     for term in row["image"]}
             for row in json.loads((directory / "qbar-cyclic-alphabet.json").read_text())}
    output = {"scope": "Leading regional weight-four symbols with oriented roots; kernels stored separately",
              "regulator": "h", "regional_variable": "tt", "region": {}}
    for region, alphabet_file, sign in (("negative_left", "qbar-nmhv-regional-soft-alphabet.json", -1),
                                       ("positive_pole", "qbar-nmhv-regional-nested-alphabet.json", 1),
                                       ("positive_spurious_pole", "qbar-nmhv-regional-spurious-alphabet.json", 1),
                                       ("negative_right", "qbar-nmhv-right-alphabet.json", 1),
                                       ("negative_right_power2", "qbar-nmhv-right-power2-alphabet.json", 1)):
        rows = json.loads((directory / alphabet_file).read_text())
        images = {}
        for row in rows:
            expression = sp.sympify(row["leading_factor"].replace("^", "**"), locals={"u": u, "v": v, "tt": tt})
            if sign == -1:
                expression = expression.subs(tt, -tt)
            image = defaultdict(Fraction, factor_image(expression))
            image[h] += Fraction(str(row["epsilon_power"]))
            images[row["original_index"]] = {key: value for key, value in image.items() if value}
        basis = sorted(set().union(*(row.keys() for row in images.values())), key=str)
        basis_index = {letter: index for index, letter in enumerate(basis)}
        images = {index: {basis_index[letter]: exponent for letter, exponent in row.items()} for index, row in images.items()}
        cyclic_images = {power: compose(images, cycle, power) for power in range(4)}
        components = {}
        component_data = {}
        for name, source_name, power in (("even1", "even", 0), ("even2", "even", 1),
                                         ("even3", "even", 2), ("even4", "even", 3),
                                         ("odd1", "odd1", 0), ("odd2", "odd2", 0), ("odd3", "odd3", 0),
                                         ("triangle1", "triangle", 0), ("triangle2", "triangle", 1)):
            tensor, stages = substitute(source[source_name], cyclic_images[power])
            components[name] = tensor
            component_data[name] = encoded(tensor, basis, stages)
            print(region, name, {key: value for key, value in component_data[name].items() if key != "word"}, flush=True)
        combinations = {
            "left_K1": {"even1": 1, "odd1": 1, "even4": -1, "triangle1": -1},
            "left_K2": {"even2": 1, "odd2": 1, "triangle2": 1, "even4": 1, "triangle1": 1},
            "physical_pole": {"even1": 1, "even2": 1, "odd1": 1, "odd2": 1, "triangle2": 1},
            "right_12": {"even1": 1, "odd1": -1, "even2": -1, "odd2": -1, "triangle2": 1},
            "right_14": {"even1": 1, "odd1": -1, "even4": -1, "triangle1": 1},
        }
        combination_data = {}
        for name, weights in combinations.items():
            tensor = linear_combination(components, weights)
            combination_data[name] = encoded(tensor, basis)
            print(region, name, {key: value for key, value in combination_data[name].items() if key != "word"}, flush=True)
        required_combinations = ["right_12", "right_14"] if region.startswith("negative_right") else ["left_K1", "left_K2"]
        output["region"][region] = {"basis": list(map(str, basis)), "component": component_data,
                                    "combination": combination_data,
                                    "source_zero_witness": required_combinations,
                                    "leading_source_zero": all(combination_data[name]["word_count"] == 0
                                                               for name in required_combinations)}
        (directory / "qbar-nmhv-regional-symbol.json").write_text(json.dumps(output, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
