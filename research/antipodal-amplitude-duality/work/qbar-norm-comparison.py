# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Compare the norm-projected finite source with the independent differential."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp

from qbar_norm_integration import u, v, w, delta, Ledger


def main():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory/"qbar-norm-finite.json").read_text())
    target = json.loads((directory/"three-loop-target.json").read_text())
    ledger = Ledger()
    physical = (u, v, w, 1-u, 1-v, 1-w)
    primitive_to_id = [next(iter(ledger.letter(letter))) for letter in physical]
    names = {"u":u, "v":v, "delta":delta}
    source_to_id = [next(iter(ledger.letter(sp.sympify(letter, locals=names))))
                    for letter in source["factor_basis"]]
    # No coordinate change of the cutoff is needed: both sectors have no
    # surviving cutoff letter before cyclic transport.
    tensors = []
    for cycle in range(3):
        permutation = {primitive_to_id[index]:primitive_to_id[3*(index//3)+(index+cycle)%3]
                       for index in range(6)}
        for name in ("A", "B"):
            tensors.append({tuple(permutation[source_to_id[i]] for i in word):Fraction(value)
                            for word,value in source["sector"][name]["symbol"]})
    for name in "def":
        tensors.append({tuple(primitive_to_id[i] for i in word):Fraction(value)
                        for word,value in target["d_e_f_tail_primitive"][name]})

    # Tensor order: A0, B0, A1, B1, A2, B2, Gd, Ge, Gf.
    s = 1-u
    prefactors = (
        (1/s, v/(s*w), -1/w, -1/u, v/(u*(1-w)), 1/(1-w),
         1/(u*s), 0, -1/(w*(1-w))),
        (w/(s*v), 1/s, 1/(1-v), w/(u*(1-v)), -1/u, -1/v,
         -1/(u*s), 1/(v*(1-v)), 0),
    )
    denominator = u*v*w*(1-u)*(1-v)*(1-w)
    matrix = []
    row_labels = []
    for component, row in enumerate(prefactors):
        polynomials = [sp.Poly(sp.cancel(denominator*value),u,v) for value in row]
        monomials = sorted(set(monomial for polynomial in polynomials for monomial in polynomial.monoms()))
        for monomial in monomials:
            matrix.append([Fraction(polynomial.coeff_monomial(monomial)) for polynomial in polynomials])
            row_labels.append((component,monomial))
    vectors = defaultdict(lambda:[Fraction(0)]*9)
    for index,tensor in enumerate(tensors):
        for word,value in tensor.items():
            vectors[word][index] = value
    residual = [[],[]]
    scale_candidates = set()
    mismatches = 0
    for word,vector in sorted(vectors.items()):
        coefficients = [sum(a*b for a,b in zip(row,vector)) for row in matrix]
        # Determine a possible common source/target normalization independently
        # of choosing a sample kinematic point.
        for row in matrix:
            source_coefficient = sum(row[i]*vector[i] for i in range(6))
            negative_target = sum(row[i]*vector[i] for i in range(6,9))
            if negative_target:
                scale_candidates.add(str(-source_coefficient/negative_target))
            elif source_coefficient:
                mismatches += 1
        for component in range(2):
            terms = [[list(monomial),str(value)]
                     for (dot,monomial),value in zip(row_labels,coefficients)
                     if dot == component and value]
            if terms:
                residual[component].append([list(word),terms])
    record = {
        "scope":"Necessary slotwise Galois-norm projection of the finite bulk source",
        "target":target["source"],
        "factor_basis":[str(factor) for factor in ledger.factor],
        "cyclic_sector_word_count":[len(tensor) for tensor in tensors[:6]],
        "target_tail_word_count":[len(tensor) for tensor in tensors[6:]],
        "difference_denominator":str(sp.factor(denominator)),
        "difference_word_count":[len(value) for value in residual],
        "exact_match":not any(residual),
        "source_over_target_scale_candidates":sorted(scale_candidates),
        "source_without_target_coefficient_count":mismatches,
        "difference":residual,
    }
    (directory/"qbar-norm-comparison.json").write_text(json.dumps(record,separators=(",",":"))+"\n")
    print({key:value for key,value in record.items() if key not in ("difference","factor_basis")})


if __name__ == "__main__":
    main()
