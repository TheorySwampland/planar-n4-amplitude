"""Exact normal-cone pullback of NMHV coefficients and needed cyclic images.

This does not combine physical prefactors, cyclic images, or endpoint terms.
"""

from collections import defaultdict
from fractions import Fraction
import json
from math import lcm
from pathlib import Path


def pullback(terms, letter_images):
    coefficients = [Fraction(term["coefficient"].replace(" ", "")) for term in terms]
    denominator = lcm(*(coefficient.denominator for coefficient in coefficients))
    tensor = {
        tuple(term["word"]): int(coefficient * denominator)
        for term, coefficient in zip(terms, coefficients)
    }
    stage_counts = [len(tensor)]
    for slot in range(4):
        expanded = defaultdict(int)
        for word, coefficient in tensor.items():
            for factor, exponent in letter_images[word[slot]]:
                target = word[:slot] + (factor,) + word[slot+1:]
                expanded[target] += coefficient * exponent
        tensor = {word: coefficient for word, coefficient in expanded.items() if coefficient}
        stage_counts.append(len(tensor))
    return tensor, denominator, stage_counts


def cyclic_images(images, cycle, power):
    composed = {index: {index: Fraction(1)} for index in images}
    for _ in range(power):
        next_map = {}
        for index, expression in composed.items():
            expanded = defaultdict(Fraction)
            for letter, coefficient in expression.items():
                for target, exponent in cycle[letter]:
                    expanded[target] += coefficient * exponent
            next_map[index] = {key: value for key, value in expanded.items() if value}
        composed = next_map
    rational_images = {}
    for index, expression in composed.items():
        expanded = defaultdict(Fraction)
        for letter, coefficient in expression.items():
            for target, exponent in images[letter]:
                expanded[target] += coefficient * exponent
        rational_images[index] = {key: value for key, value in expanded.items() if value}
    denominator = lcm(*(value.denominator for row in rational_images.values() for value in row.values()))
    integer_images = {
        index: [(key, int(value * denominator)) for key, value in row.items()]
        for index, row in rational_images.items()
    }
    return integer_images, denominator


def main():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory / "qbar-source-symbol.json").read_text())
    alphabet = json.loads((directory / "qbar-longitudinal-alphabet.json").read_text())
    images = {
        index: [(i, exponent) for i, exponent in enumerate(row) if exponent]
        for index, row in zip(alphabet["letter_index"], alphabet["letter_matrix"])
    }
    output = {
        "scope": "Five uncycled weight-four coefficients and three needed cyclic images; no prefactor assembly",
        "index_convention": "Output tensor indices are zero-based positions in basis",
        "basis": alphabet["matrix_basis"],
        "component": {},
    }
    summary = {}
    for name, terms in source.items():
        tensor, denominator, stages = pullback(terms, images)
        regulator_terms = sum(0 in word for word in tensor)
        output["component"][name] = {
            "common_denominator": denominator,
            "stage_word_count": stages,
            "regulator_word_count": regulator_terms,
            "word": [[list(word), coefficient] for word, coefficient in sorted(tensor.items())],
        }
        summary[name] = {
            "stage_word_count": stages,
            "common_denominator": denominator,
            "regulator_word_count": regulator_terms,
        }
    cyclic = json.loads((directory / "qbar-cyclic-alphabet.json").read_text())
    cycle = {
        row["original_index"]: [
            (term["index"], Fraction(term["exponent"].replace(" ", "")))
            for term in row["image"]
        ]
        for row in cyclic
    }
    output["cyclic_component"] = {}
    for name, source_name, power in (
        ("even2", "even", 1), ("even4", "even", 3), ("triangle2", "triangle", 1)
    ):
        transformed_images, letter_denominator = cyclic_images(images, cycle, power)
        tensor, denominator, stages = pullback(source[source_name], transformed_images)
        denominator *= letter_denominator**4
        regulator_terms = sum(0 in word for word in tensor)
        output["cyclic_component"][name] = {
            "cyclic_power": power,
            "common_denominator": denominator,
            "stage_word_count": stages,
            "regulator_word_count": regulator_terms,
            "word": [[list(word), coefficient] for word, coefficient in sorted(tensor.items())],
        }
        summary[name] = {
            "stage_word_count": stages,
            "common_denominator": denominator,
            "regulator_word_count": regulator_terms,
        }
    (directory / "qbar-symbol-pullback.json").write_text(
        json.dumps(output, separators=(",", ":")) + "\n"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
