# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""All iterated lengths of the period-free first collinear jet."""

from collections import defaultdict
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path
import hashlib
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("boundary", HERE / "boundary-injectivity.py")
BOUNDARY = module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)
Q = (-1, 1, -1, 0, -1, 0)
SCALED_R = ({1: 1}, {1: 1}, {1: -1}, {}, {1: -1, 2: 1}, {0: 1})


def clean(tensor):
    return {key: value for key, value in tensor.items() if value}


def transform_word(word, normal_word, singular, regular):
    """Return u(1-u) times the jet, by length, u power, and tensor word."""
    result = defaultdict(int)
    singular_scale = 1
    for j in range(len(word)):
        letter = word[-j-1]
        if regular[letter]:
            prefix = word[:len(word)-j-1]
            for image, value in normal_word(prefix).items():
                trailing = 0
                for last in reversed(image):
                    if last != 2:
                        break
                    trailing += 1
                for p in range(trailing+1):
                    derivative = image[:len(image)-p] if p else image
                    coefficient = singular_scale*value*(-1)**p*comb(j+p, p)
                    for degree, rational in regular[letter].items():
                        result[len(derivative), degree, derivative] += coefficient*rational
        singular_scale *= singular[letter]
        if not singular_scale:
            break
    return clean(result)


@cache
def word_jet(word):
    return transform_word(word, BOUNDARY.normal_word, Q, SCALED_R)


@cache
def orbit_jet(key):
    word = tuple("abcdef".index(letter) for letter in key)
    orbit = {tuple(g[a] for a in word) for g in BOUNDARY.GROUP}
    result = defaultdict(int)
    for image in orbit:
        BOUNDARY.add_into(result, word_jet(image))
    return clean(result)


def symbol_jet(symbol):
    result = defaultdict(int)
    for word, value in symbol.items():
        BOUNDARY.add_into(result, word_jet(word), value)
    return clean(result)


def basis_jet(basis):
    result = defaultdict(int)
    for key, scale in basis.items():
        BOUNDARY.add_into(result, orbit_jet(key), scale)
    return clean(result)


def primitive_check():
    normal = ({0: 1}, {2: 1}, {1: 1}, {1: 1}, {}, {0: 1})
    singular = (0, 1, 0, 0, 0, 0)
    regular = ({}, {}, {1: -1}, {}, {1: -1, 2: 1}, {0: 1, 1: -1})

    @cache
    def image(word):
        if not word:
            return {(): 1}
        result = defaultdict(int)
        for prefix, c in image(word[:-1]).items():
            for a, value in normal[word[-1]].items():
                result[prefix+(a,)] += c*value
        return clean(result)

    def primitive_symbol_jet(symbol):
        result = defaultdict(int)
        for word, c in symbol.items():
            BOUNDARY.add_into(result, transform_word(word, image, singular, regular), c)
        return clean(result)

    unit = {(0, 1, ()): 1, (0, 2, ()): -1}
    for n in range(1, 8):
        assert primitive_symbol_jet({(4,)+(1,)*(n-1): -1}) == unit
    assert primitive_symbol_jet({(1, 4): -1}) == {
        (1, 1, (2,)): 1, (1, 2, (2,)): -1,
        (0, 1, ()): -1, (0, 2, ()): 1,
    }
    assert primitive_symbol_jet({(1, 4, 4): -1}) == {}
    # Li2(v/(u+v)) has ordinary first-v coefficient 1/u.
    dilog = {(0, 1): -1, (0, 5): 1, (5, 1): 1, (5, 5): -1}
    assert primitive_symbol_jet(dilog) == {(0, 0, ()): 1, (0, 1, ()): -1}
    return {"Li_n_v": "n=1..7, first coefficient 1",
            "Li2_1_minus_v": "log(v)-1 modulo positive periods",
            "Li3_1_minus_v": "zero modulo positive periods",
            "Li2_v_over_u_plus_v": "1/u"}


def serialize(tensor):
    return [[length, degree, list(word), value]
            for (length, degree, word), value in sorted(tensor.items())]


def family_record():
    result = {}
    for n in range(5, 11):
        patterns = BOUNDARY.patterns(n)
        symbols = [BOUNDARY.pattern_symbol(p) for p in patterns]
        base = symbol_jet(symbols[0])
        differences = []
        for symbol in symbols[1:]:
            tensor = defaultdict(int, base)
            BOUNDARY.add_into(tensor, symbol_jet(symbol), -1)
            differences.append(clean(tensor))
        matrix = BOUNDARY.matrix_from_columns(differences)
        rank = matrix.rank()
        expected_rank = n-3 if n >= 6 else 1
        assert rank == expected_rank
        result[str(n)] = {
            "source_difference_dimension": len(differences),
            "full_jet_rank": rank,
            "full_jet_kernel_dimension": len(differences)-rank,
            "expected_Fibonacci_bound": BOUNDARY.fibonacci(n-1)-n+1 if n >= 6 else 0,
        }
        print({"family_weight": n, **result[str(n)]}, flush=True)
    n = 8
    signed_patterns = {
        "ATATAAAT": 1, "ATAATAAT": -1,
        "AAATAAAT": -1, "AAAATAAT": 1,
    }
    witness = defaultdict(int)
    for pattern, c in signed_patterns.items():
        assert pattern in BOUNDARY.patterns(n)
        BOUNDARY.add_into(witness, BOUNDARY.pattern_symbol(pattern), c)
    witness = clean(witness)
    assert witness
    assert not symbol_jet(witness)
    return {
        "finite_rank_check": result,
        "all_weight_family_kernel_dimension": "Fibonacci(n-1)-n+1 for n>=6",
        "weight_eight_witness_binary_pattern": signed_patterns,
        "weight_eight_witness_orbit_coefficient": BOUNDARY.orbit_coefficients(witness),
        "weight_eight_full_jet": [],
    }


def main():
    path = HERE / "cluster-dimension.json"
    basis_data = json.loads(path.read_text())
    old = json.loads((HERE / "boundary-injectivity.json").read_text())
    output = {
        "scope": "Exact full first-v jet in the formal graded MPL quotient modulo positive-weight boundary periods; no physical space-completeness claim",
        "input": path.name,
        "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "alphabet": ["u", "1-u", "v"],
        "normal_map": BOUNDARY.NORMAL,
        "singular_coefficient_abcdef": Q,
        "regular_coefficient_abcdef": ["1/(1-u)", "1/(1-u)", "-1/(1-u)", "0", "-1", "1/(u(1-u))"],
        "scaling": "u(1-u) times the first-v coefficient",
        "operator": "sum_(j>=0) sum_(p>=0) (-1)^p binomial(j+p,p) partial_log(v)^p N(R Q^j symbol)",
        "suffix_orientation": "Remove j final primitive-v letters first, then regular letter i: suffix i v^j",
        "simple_function_check": primitive_check(),
        "weight": {},
    }
    for weight in ("2", "4", "6"):
        n = int(weight)
        bases = basis_data["weight"][weight]["basis_orbit_coefficient"]
        columns = [basis_jet(basis) for basis in bases]
        ranks = {}
        for minimum in range(n-1, -1, -1):
            filtered = [{key: c for key, c in column.items() if key[0] >= minimum}
                        for column in columns]
            matrix = BOUNDARY.matrix_from_columns(filtered)
            ranks[str(minimum)] = matrix.rank()
        assert ranks[str(n-1)] == old["weight"][weight]["first_jet_rank"]
        exact_matrix = BOUNDARY.matrix_from_columns(columns)
        kernel = BOUNDARY.primitive_rows(exact_matrix.to_field().nullspace())
        output["weight"][weight] = {
            "source_dimension": len(bases),
            "rank_by_minimum_retained_length": ranks,
            "full_jet_rank": exact_matrix.rank(),
            "full_jet_kernel_basis_coordinates": kernel,
            "minimum_length_needed_for_full_rank": max(
                (int(m) for m, r in ranks.items() if r == len(bases)), default=None),
        }
        if weight == "6":
            witnesses = old["weight"][weight]["kernel_basis_orbit_coefficient"]
            images = [basis_jet(witness) for witness in witnesses]
            assert BOUNDARY.matrix_from_columns(images).rank() == 3
            output["weight"][weight]["previous_maximal_kernel_full_jet"] = [
                serialize(tensor) for tensor in images]
        print({"weight": weight, **{k: v for k, v in output["weight"][weight].items()
                                   if k != "previous_maximal_kernel_full_jet"}}, flush=True)
    output["family"] = family_record()
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")


if __name__ == "__main__":
    main()
