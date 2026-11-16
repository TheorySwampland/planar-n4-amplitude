#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact convergent binary-HPL endpoints through weight six.

Reuses the local shuffle/stuffle/duality derivation and exports all exact linear
relations, including the once-regularized zeta(1) product differences. No numeric
MZV identification or Hurwitz substitution is used. Leading-one/trailing-zero
words must be shuffle-regularized by the caller before requesting an endpoint.
"""

import argparse
import hashlib
import importlib.util
import json
from collections import defaultdict
from pathlib import Path

import sympy as sp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent.parent
SOURCE = WORK/"four-loop-face/principal_mzv.py"
_spec = importlib.util.spec_from_file_location("local_exact_mzv_endpoints", SOURCE)
source = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(source)
known, word, comp = source.known, source.word, source.comp
z2, z3, z5 = sp.symbols("z2 z3 z5")


def admissible_endpoint(binary_word):
    """Return an exact polynomial for H_word(1); accept the empty word as one."""
    if binary_word == "":
        return sp.S.One
    if (not isinstance(binary_word, str) or set(binary_word)-{"0", "1"}
            or not binary_word.startswith("0") or not binary_word.endswith("1")):
        raise ValueError("First remove leading ones and trailing zeros by shuffle regularization.")
    if len(binary_word) > 6:
        raise ValueError("This exact endpoint table is restricted to weight at most six.")
    return known[comp(binary_word)]


def relations_at_weight(weight):
    indices = [index for index in source.compositions(weight) if index[0] >= 2]
    symbols = {index: sp.Symbol("Z_"+"_".join(map(str, index))) for index in indices}
    records, equations = [], []

    def add_relation(kind, terms, rhs=0, **metadata):
        terms = {index: sp.Rational(coefficient) for index, coefficient in terms.items() if coefficient}
        assert all(index in symbols for index in terms)
        rhs = sp.expand(rhs)
        residual = sp.expand(sum(coefficient*known[index] for index, coefficient in terms.items())-rhs)
        assert residual == 0
        equation = sum(coefficient*symbols[index] for index, coefficient in terms.items())-rhs
        equations.append(equation)
        records.append({"kind": kind,
                        "lhs": [{"index": list(index), "coefficient": str(coefficient)}
                                for index, coefficient in sorted(terms.items())],
                        "rhs": str(rhs), "reduction_residual": "0", **metadata})

    for index in indices:
        binary = word(index)
        dual = comp(binary[::-1].translate(str.maketrans("01", "10")))
        terms = defaultdict(int)
        terms[index] += 1
        terms[dual] -= 1
        add_relation("duality", terms, index=list(index), dual_index=list(dual))

    for left_weight in range(2, weight-1):
        for left in source.compositions(left_weight):
            if left[0] < 2:
                continue
            for right in source.compositions(weight-left_weight):
                if right[0] < 2:
                    continue
                product = known[left]*known[right]
                add_relation("convergent_stuffle", source.stuffle(left, right), product,
                             factors=[list(left), list(right)])
                shuffled = defaultdict(int)
                for binary, multiplicity in source.shuffle(word(left), word(right)).items():
                    shuffled[comp(binary)] += multiplicity
                add_relation("convergent_shuffle", shuffled, product,
                             factors=[list(left), list(right)])

    for index in source.compositions(weight-1):
        if index[0] < 2:
            continue
        stuffled = source.stuffle((1,), index)
        shuffled = defaultdict(int)
        for binary, multiplicity in source.shuffle("1", word(index)).items():
            shuffled[comp(binary)] += multiplicity
        terms = defaultdict(int, stuffled)
        for target, multiplicity in shuffled.items():
            terms[target] -= multiplicity
        divergent = (1,)+index
        assert stuffled[divergent] == shuffled[divergent] == 1
        assert all(target[0] >= 2 or coefficient == 0 for target, coefficient in terms.items())
        add_relation("once_regularized_stuffle_minus_shuffle", terms,
                     convergent_factor=list(index),
                     cancelled_divergent_index=list(divergent),
                     divergent_multiplicity_in_each_scheme=1,
                     regularization_degree=1)

    base = {2: z2, 3: z3, 4: 2*z2**2/5, 5: z5, 6: 8*z2**3/35}[weight]
    add_relation("single_zeta_normalization", {(weight,): 1}, base)
    matrix, rhs = sp.linear_eq_to_matrix(equations, list(symbols.values()))
    assert all(entry.is_Rational is True for entry in matrix)
    rank = matrix.rank()
    assert rank == len(indices)
    return {"weight": weight, "unknown_count": len(indices),
            "rational_matrix_rank": rank, "relation_count": len(records),
            "relation": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=BASE/"mzv-reduction.json")
    args = parser.parse_args()
    stages = [relations_at_weight(weight) for weight in range(2, 7)]
    indices = sorted((index for index in known if index), key=lambda index: (sum(index), index))
    assert len(indices) == 31
    endpoint_by_word = {"": "1", **{word(index): str(known[index]) for index in indices}}
    record = {
        "success": True,
        "scope": "Every admissible binary HPL word of weight two through six, plus the empty word; no divergent endpoint values assigned.",
        "convention": "H_(0^(s1-1)1...0^(sd-1)1)(1)=zeta(s1,...,sd), sum_(n1>...>nd>=1) product n_j^(-s_j); s1>=2.",
        "coefficient_ring": "Q[z2,z3,z5] with z2=zeta(2), z3=zeta(3), z5=zeta(5)",
        "single_zeta_identity": {"zeta4": "2*z2**2/5", "zeta6": "8*z2**3/35"},
        "source_file": str(SOURCE), "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "source_method": "Existing local exact shuffle, stuffle, duality and once-regularized product derivation; all relations exposed below.",
        "admissible_endpoint_count": len(indices),
        "endpoint_by_word": endpoint_by_word,
        "endpoint_by_index": {",".join(map(str, index)): str(known[index]) for index in indices},
        "reduction": [{"index": list(index), "word": word(index), "weight": sum(index),
                       "value": str(known[index])} for index in indices],
        "linear_system": stages,
        "regularization_scope": "Only one zeta(1) factor times a convergent MZV is used. The same single leading-one divergent term cancels between products; regularization is at most linear, so shuffle and stuffle schemes agree here.",
        "sympy_version": sp.__version__,
        "numerical_evaluation_used": False,
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"success": True, "admissible_endpoint_count": len(indices),
                      "weight_rank": [{"weight": row["weight"], "rank": row["rational_matrix_rank"],
                                       "relations": row["relation_count"]} for row in stages],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
