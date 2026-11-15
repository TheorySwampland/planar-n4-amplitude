# /// script
# dependencies = ["sympy"]
# ///
"""Assemble five projected kernels and extract regulator logarithms exactly."""

from collections import Counter, defaultdict
from functools import lru_cache
from math import lcm
from pathlib import Path
import json

import sympy as sp


@lru_cache(None)
def shuffle(left, right):
    if not left:
        return {right: 1}
    if not right:
        return {left: 1}
    result = Counter()
    for word, coefficient in shuffle(left[1:], right).items():
        result[(left[0],) + word] += coefficient
    for word, coefficient in shuffle(left, right[1:]).items():
        result[(right[0],) + word] += coefficient
    return dict(result)


def main():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory / "qbar-symbol-pullback.json").read_text())
    components = {
        "even1": data["component"]["even"],
        "even2": data["cyclic_component"]["even2"],
        "even4": data["cyclic_component"]["even4"],
        "triangle1": data["component"]["triangle"],
        "triangle2": data["cyclic_component"]["triangle2"],
    }
    denominator = lcm(*(item["common_denominator"] for item in components.values()))
    vectors = defaultdict(lambda: [0] * len(components))
    logarithms = {}
    for index, (name, item) in enumerate(components.items()):
        scale = denominator // item["common_denominator"]
        original = {tuple(word): coefficient * scale for word, coefficient in item["word"]}
        for word, coefficient in original.items():
            vectors[word][index] += coefficient
        pieces = {}
        reconstructed = Counter()
        for order in range(5):
            tails = {}
            for word, coefficient in original.items():
                prefix = word if order == 0 else word[:-order]
                suffix = () if order == 0 else word[-order:]
                if 0 not in prefix and suffix == (0,) * order:
                    tails[prefix] = coefficient
                    for full_word, multiplicity in shuffle((0,) * order, prefix).items():
                        reconstructed[full_word] += coefficient * multiplicity
            if tails:
                pieces[str(order)] = [[list(word), coefficient] for word, coefficient in sorted(tails.items())]
        reconstructed = {word: coefficient for word, coefficient in reconstructed.items() if coefficient}
        if reconstructed != original:
            raise AssertionError(f"Regulator shuffle decomposition failed for {name}")
        logarithms[name] = pieces

    u, v, x = sp.symbols("u v x")
    w = 1 - u - v
    s = 1 - u
    tau = (v * x - u * w) * (x + 1) / ((w - v * x) * (x + u))
    rad = s * (v * x**2 + u * w) / ((w - v * x) * (x + u))
    jacobian = sp.diff(tau, x)
    kernels = [
        (tau - u) / (tau * s * v * (tau + u)),
        -1 / (tau * v * w),
        (tau * u - 1) / (tau * s * w * (1 + tau * u)),
        -1 / (tau * w * s),
        (tau * (1 - v) - u - v) / (tau * v * w * rad),
    ]
    kernels = [sp.factor(kernel * jacobian) for kernel in kernels]
    common_kernel_denominator = sp.lcm([sp.denom(kernel) for kernel in kernels])
    polynomial = [sp.Poly(sp.cancel(common_kernel_denominator * kernel), u, v, x) for kernel in kernels]
    monomials = sorted(set().union(*(item.monoms() for item in polynomial)))
    coefficient_matrix = sp.Matrix([[item.coeff_monomial(monomial) for item in polynomial] for monomial in monomials])
    pivots = coefficient_matrix.T.rref()[1]
    rank = len(pivots)
    if rank != len(kernels):
        raise AssertionError("Kernel independence must be handled before classifying word cancellation")
    witness = coefficient_matrix[list(pivots), :]
    nonzero = {word: vector for word, vector in vectors.items() if any(vector)}
    regulator_count = Counter(word.count(0) for word in nonzero)
    example_word = next(word for word in sorted(nonzero) if 0 in word and sum(bool(value) for value in nonzero[word]) == 1)
    example_coefficient = sp.factor(sum(coefficient * kernel for coefficient, kernel in zip(nonzero[example_word], kernels)) / denominator)
    result = {
        "scope": "Fixed-longitudinal-parameter leading source, excluding nonlinear BDS conversion and endpoint boundary layers",
        "basis": data["basis"],
        "kernel_order": list(components),
        "common_denominator": denominator,
        "kernel_x": [str(kernel) for kernel in kernels],
        "kernel_Q_rank": rank,
        "kernel_rank_witness": {
            "common_polynomial_denominator": str(common_kernel_denominator),
            "monomial_u_v_x": [list(monomials[pivot]) for pivot in pivots],
            "minor": [list(map(int, row)) for row in witness.tolist()],
            "determinant": str(witness.det()),
        },
        "word_count": len(nonzero),
        "regulator_word_count_by_multiplicity": dict(sorted(regulator_count.items())),
        "regulator_example": {
            "word": list(example_word),
            "kernel_numerator_vector": nonzero[example_word],
            "coefficient": str(example_coefficient),
        },
        "regulator_decomposition_convention": "F=sum_k log(epsilon)^k/k! * F_k; entries below are symbols of F_k",
        "component_log_coefficient": logarithms,
        "word": [[list(word), vector] for word, vector in sorted(nonzero.items())],
    }
    (directory / "qbar-source-assembly.json").write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print("Kernel rank over Q:", rank, "; exact minor determinant:", witness.det())
    print("Combined word count:", len(nonzero))
    print("Word count by regulator multiplicity:", dict(sorted(regulator_count.items())))
    print("Nonzero regulator example:", example_word, "kernel vector", nonzero[example_word], "/", denominator)
    print("Regulator coefficient counts:", {name: {k: len(words) for k, words in pieces.items()} for name, pieces in logarithms.items()})


if __name__ == "__main__":
    main()
