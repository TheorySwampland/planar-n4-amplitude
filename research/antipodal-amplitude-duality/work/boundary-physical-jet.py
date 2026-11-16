# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""Boundary ranks in the primary C space, with symmetry and final entries."""

from collections import defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import re

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("full_jet", HERE / "boundary-full-jet.py")
JET = module_from_spec(SPEC)
SPEC.loader.exec_module(JET)
ALGEBRA = JET.BOUNDARY
COUNTS = {1: 3, 2: 9, 3: 22, 4: 52, 5: 122, 6: 284, 7: 654, 8: 1495}
SYMBOL_COUNTS = {1: 3, 2: 9, 3: 21, 4: 48, 5: 108, 6: 246, 7: 555, 8: 1251}


def clean(tensor):
    return {key: value for key, value in tensor.items() if value}


def integer_tensor(tensor):
    denominator = lcm(*(Fraction(c).denominator for c in tensor.values()))
    values = {word: int(c*denominator) for word, c in tensor.items()}
    divisor = gcd(*values.values())
    return {word: c//divisor for word, c in values.items()}, Fraction(denominator, divisor)


def load_symbols(source_path, maximum):
    raw = source_path.read_bytes()
    if source_path.suffix == ".gz":
        raw = gzip.decompress(raw)
    cached_path = HERE / "boundary-physical-constraint.json"
    cached = json.loads(cached_path.read_text())
    assert cached["source"]["sha256"] == hashlib.sha256(raw).hexdigest()
    basis = {}
    for weight, data in cached["symbol_basis"].items():
        n = int(weight)
        if n > maximum:
            continue
        basis[n] = {i: {} for i in range(1, COUNTS[n]+1)}
        for index, tensor in data.items():
            basis[n][int(index)] = {
                tuple("abcdef".index(letter) for letter in word): Fraction(value)
                for word, value in tensor
            }
    start = max(basis)+1
    if start <= maximum:
        source = raw.decode()
        source = re.sub(r"#.*", "", source)
        source = re.sub(r"\\\s*\n", "", source)
        source = re.sub(r"\s+", "", source)
        for weight in range(start, maximum+1):
            current = {i: defaultdict(Fraction) for i in range(1, COUNTS[weight]+1)}
            for last in range(1, 7):
                raw = re.search(rf"MC{last}_{weight}:=(.*?):", source).group(1)
                assert set(re.findall(r"C\((\d+),", raw)) == {str(weight-1)}
                raw = re.sub(r"s\[(\d+)\]", lambda m: "S"+m[1], raw)
                raw = re.sub(r"C\((\d+),(\d+)\)", lambda m: "C"+m[2], raw)
                expression = sp.expand(sp.sympify(raw.replace("^", "**")))
                terms = expression.as_coefficients_dict()
                for monomial, coefficient in terms.items():
                    factors = sorted(str(x) for x in monomial.free_symbols)
                    assert len(factors) == 2 and factors[0].startswith("C") and factors[1].startswith("S")
                    previous, index = int(factors[0][1:]), int(factors[1][1:])
                    c = Fraction(coefficient)
                    for word, value in basis[weight-1][previous].items():
                        current[index][word+(last-1,)] += c*value
            basis[weight] = {i: clean(tensor) for i, tensor in current.items()}
            print({"parsed_weight": weight,
                   "nonzero_symbol_count": sum(bool(t) for t in basis[weight].values()),
                   "total_sparse_word_entries": sum(len(t) for t in basis[weight].values())}, flush=True)
    for weight, data in basis.items():
        assert sum(bool(t) for t in data.values()) >= SYMBOL_COUNTS[weight]
    return basis


def constraint_column(tensor):
    cycle = (1, 2, 0, 4, 5, 3)
    swap = (1, 0, 2, 4, 3, 5)
    result = defaultdict(int)
    for word, c in tensor.items():
        if word[-1] < 3:
            result["final", word] += c
        for tag, permutation in (("cycle", cycle), ("swap", swap)):
            result[tag, tuple(permutation[a] for a in word)] += c
            result[tag, word] -= c
    return clean(result)


def symbol_combination(vector, basis):
    result = defaultdict(int)
    for c, tensor in zip(vector, basis):
        if c:
            ALGEBRA.add_into(result, tensor, c)
    return clean(result)


def leading_symbol(tensor):
    tails = [defaultdict(int) for _ in range(3)]
    for word, value in tensor.items():
        assert word[-1] >= 3
        ALGEBRA.add_into(tails[word[-1]-3], ALGEBRA.normal_word(word[:-1]), value)
    return ALGEBRA.leading(tuple(clean(t) for t in tails))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=str(HERE / "source/arxiv-2204.11901v2/anc/Cfns.txt.gz"))
    parser.add_argument("--max-weight", type=int, default=6, choices=(4, 6))
    args = parser.parse_args()
    source_path = Path(args.source)
    raw_source = source_path.read_bytes()
    if source_path.suffix == ".gz":
        raw_source = gzip.decompress(raw_source)
    symbols = load_symbols(source_path, args.max_weight)
    record = {
        "scope": "Exact symbol-level intersection of the primary C space with S3 invariance and final d/e/f, followed by the period-free full first-v jet",
        "source": {
            "url": "https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/Cfns.txt",
            "sha256": hashlib.sha256(raw_source).hexdigest(),
        },
        "additional_constraints": ["S3 invariance from a cycle and a transposition", "final entries d,e,f"],
        "not_assumed": ["the physical answer", "antipodal duality", "unlisted higher-final-entry constraints"],
        "weight": {},
    }
    for weight in (2, 4, 6):
        if weight > args.max_weight:
            continue
        indices = [i for i, t in symbols[weight].items() if t]
        scaled = [integer_tensor(symbols[weight][i]) for i in indices]
        columns, scales = zip(*scaled)
        source_matrix = ALGEBRA.matrix_from_columns(columns)
        _, pivots = source_matrix.rref()
        assert len(pivots) == SYMBOL_COUNTS[weight]
        nonzero_count = len(columns)
        indices = [indices[j] for j in pivots]
        columns = [columns[j] for j in pivots]
        scales = [scales[j] for j in pivots]
        print({"weight": weight, "nonzero_source_symbols": nonzero_count,
               "independent_source_symbols": len(columns)}, flush=True)
        constraints = ALGEBRA.matrix_from_columns([constraint_column(t) for t in columns])
        vectors = ALGEBRA.primitive_rows(constraints.to_field().nullspace())
        constrained = [symbol_combination(vector, columns) for vector in vectors]
        assert all(t and not constraint_column(t) for t in constrained)
        image = [JET.symbol_jet(t) for t in constrained]
        leading = [leading_symbol(t) for t in constrained]
        ranks = {}
        for minimum in range(weight-1, -1, -1):
            filtered = [{key: value for key, value in t.items() if key[0] >= minimum}
                        for t in image]
            ranks[str(minimum)] = ALGEBRA.matrix_from_columns(filtered).rank()
        matrix = ALGEBRA.matrix_from_columns(image)
        kernel = ALGEBRA.primitive_rows(matrix.to_field().nullspace())
        if constrained:
            leading_rank = ALGEBRA.matrix_from_columns(leading).rank()
        else:
            leading_rank = 0
        coordinates = [
            [[index, str(Fraction(c)*scale)] for index, c, scale in zip(indices, vector, scales) if c]
            for vector in vectors
        ]
        record["weight"][str(weight)] = {
            "C_symbol_dimension": len(indices),
            "nonzero_source_symbol_count": nonzero_count,
            "independent_C_symbol_indices": indices,
            "constraint_matrix_rows": constraints.shape[0],
            "invariant_final_entry_dimension": len(vectors),
            "constrained_basis_C_coordinates": coordinates,
            "leading_rank": leading_rank,
            "leading_zero_dimension": len(vectors)-leading_rank,
            "first_jet_rank_by_minimum_retained_length": ranks,
            "full_first_jet_rank": matrix.rank(),
            "full_first_jet_kernel_basis_coordinates": kernel,
            "maximal_jet_kernel_dimension": len(vectors)-ranks[str(weight-1)],
        }
        print({"weight": weight, **{k: v for k, v in record["weight"][str(weight)].items()
                                   if k not in ("constrained_basis_C_coordinates",
                                                "full_first_jet_kernel_basis_coordinates")}}, flush=True)
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")


if __name__ == "__main__":
    main()
