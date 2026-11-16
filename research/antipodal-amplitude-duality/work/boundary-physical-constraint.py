# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Primary branch-cut test of the finite-jet binary ambiguity family.

The source parser exposes small C-space symbol bases for a separate jet test.
No space is rebuilt by solving generic integrability equations.
"""

from collections import defaultdict
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import json
import re

import sympy as sp


LETTER = "abcdef"
COUNTS = {1: 3, 2: 9, 3: 22, 4: 52, 5: 122, 6: 284, 7: 654, 8: 1495}
SOURCE = "https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/Cfns.txt"


def load_C_symbols(path, max_weight=4):
    """Read primary MCj_w coproduct tables and return exact sparse symbols.

    Output basis[weight][index] maps tuples in range(6) to rational values.
    Pure periods and their products automatically have zero maximal symbols.
    """
    text = Path(path).read_text()
    text = re.sub(r"#.*", "", text)
    text = re.sub(r"\\\s*\n", "", text)
    text = re.sub(r"\s+", "", text)
    symbol = sp.symbols(f"S1:{COUNTS[max_weight] + 1}")
    basis = {0: {1: {(): sp.Integer(1)}}}
    for weight in range(1, max_weight + 1):
        current = {i: defaultdict(lambda: sp.Integer(0))
                   for i in range(1, COUNTS[weight] + 1)}
        for last in range(1, 7):
            raw = re.search(rf"MC{last}_{weight}:=(.*?):", text).group(1)
            raw = re.sub(r"s\[(\d+)\]", lambda m: "S" + m[1], raw)
            raw = re.sub(r"C\((\d+),(\d+)\)", lambda m: "C" + m[2], raw)
            expression = sp.expand(sp.sympify(raw.replace("^", "**")))
            for index in current:
                coefficient = expression.coeff(symbol[index - 1])
                if weight == 1:
                    if coefficient:
                        current[index][(last - 1,)] += coefficient
                    continue
                for previous, tensor in basis[weight - 1].items():
                    c = coefficient.coeff(sp.Symbol("C" + str(previous)))
                    if c:
                        for word, value in tensor.items():
                            current[index][word + (last - 1,)] += c * value
        basis[weight] = {i: {w: c for w, c in tensor.items() if c}
                         for i, tensor in current.items()}
    return basis


def binary_symbol(patterns):
    output = defaultdict(int)
    for pattern, coefficient in patterns.items():
        for channel in range(3):
            tensor = {(): coefficient}
            complement = tuple(j + 3 for j in range(3) if j != channel)
            for letter in pattern:
                tensor = {word + (j,): value for word, value in tensor.items()
                          for j in ((channel,) if letter == "A" else complement)}
            for word, value in tensor.items():
                output[word] += value
    return {word: value for word, value in output.items() if value}


def cube(depth):
    n = 4 * depth + 4
    fixed = set(range(2, 2 * depth + 1, 2)) | {n}
    optional = tuple(range(2 * depth + 2, 4 * depth + 3, 2))
    result = {}
    for size in range(len(optional) + 1):
        for selected in combinations(optional, size):
            positions = fixed | set(selected)
            result["".join("T" if j in positions else "A"
                           for j in range(1, n + 1))] = (-1) ** size
    return result


def prefix_separator(tensor):
    """(coefficient[ae]-coefficient[ce]) on the first two entries."""
    result = defaultdict(int)
    for word, coefficient in tensor.items():
        if word[:2] == (0, 4):
            result[word[2:]] += coefficient
        elif word[:2] == (2, 4):
            result[word[2:]] -= coefficient
    return {word: value for word, value in result.items() if value}


def u_discontinuity(tensor, count):
    logarithmic_u = (1, -1, -1, -1, 0, 0)
    result = defaultdict(int)
    for word, coefficient in tensor.items():
        factor = coefficient
        for letter in word[:count]:
            factor *= logarithmic_u[letter]
        if factor:
            result[word[count:]] += factor
    return {word: value for word, value in result.items() if value}


def serialize(tensor):
    return [["".join(LETTER[j] for j in word), str(value)]
            for word, value in sorted(tensor.items())]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="/tmp/boundary-Cfns.txt")
    parser.add_argument("--basis-weight", type=int, default=4, choices=range(2, 9))
    args = parser.parse_args()
    path = Path(args.source)
    basis = load_C_symbols(path, args.basis_weight)
    assert all(not prefix_separator(tensor) for tensor in basis[2].values())
    expected = {
        1: {(0, 0): 1}, 2: {(1, 1): 1}, 3: {(2, 2): 1},
        4: {(1, 2): 1, (2, 1): 1}, 5: {(0, 2): 1, (2, 0): 1},
        6: {(0, 1): 1, (1, 0): 1}, 7: {(1, 3): 1, (2, 3): 1},
        8: {(2, 4): 1, (0, 4): 1}, 9: {(0, 5): 1, (1, 5): 1},
    }
    assert basis[2] == expected
    cube_record = {}
    for depth in range(4):
        tensor = binary_symbol(cube(depth))
        residual = prefix_separator(tensor)
        discontinuity = u_discontinuity(tensor, 2 * depth + 2)
        assert residual
        assert bool(discontinuity) == (depth == 0)
        cube_record[depth] = {
            "weight": 4 * depth + 4,
            "prefix_branchcut_violation": True,
            "separator_nonzero_words": len(residual),
            "separator_sample": serialize(dict(sorted(residual.items())[:4])),
            "loop_order_repeated_discontinuity_zero": not discontinuity,
        }
    rectangle = binary_symbol({"ATATAAAT": 1, "ATAATAAT": -1,
                               "AAATAAAT": -1, "AAAATAAT": 1})
    assert prefix_separator(rectangle) and u_discontinuity(rectangle, 4)
    record = {
        "result": "Every finite-jet cube violates a primary recursive physical branch-cut condition; these are not admissible physical bootstrap ambiguities",
        "source": {"url": SOURCE, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                   "condition": "2012.12286v2 eq.36 and 2204.11901v2 eq.31, before empirical C-space coaction pruning"},
        "separator": "lambda(T)=coefficient(a tensor e)-coefficient(c tensor e)",
        "weight_two_physical_basis": {i: serialize(tensor) for i, tensor in basis[2].items()},
        "cube": cube_record,
        "rectangle": {"prefix_branchcut_violation": True, "fourth_u_discontinuity_nonzero": True},
        "symbol_basis": {weight: {i: serialize(tensor) for i, tensor in functions.items() if tensor}
                         for weight, functions in basis.items() if weight},
        "scope": "No conclusion about a kernel or injectivity in the full physical C space; all-weight branch-cut proof is in the companion note",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"cube_branchcut_failure_depth": list(cube_record),
           "parsed_nonzero_symbol": {w: sum(bool(t) for t in f.values()) for w, f in basis.items() if w}})


if __name__ == "__main__":
    main()
