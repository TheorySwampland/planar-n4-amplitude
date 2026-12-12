#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Compile the exact face differential into a streamed ball-recurrence input.

No amplitude coefficient grid is evaluated here. One new coefficient (3,3)
is extracted exactly from the existing radial words for implementation QA.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import lcm
from pathlib import Path
import hashlib
import json
import re

import sympy as sp

BASE = Path(__file__).resolve().parent
FACE = BASE.parent
WORK = FACE.parent
prepared_path = WORK/"four-loop-scan"/"system.json"
exact_path = WORK/"four-loop-scan"/"system-exact.json"
radial_path = FACE/"radial.json"
prepared = json.loads(prepared_path.read_text())
exact = json.loads(exact_path.read_text())
top = prepared["offset"][8]
assert prepared["amplitude"]["4"] == [[top, "1"]]

matrices = []
for factors in ({"1-u": 1, "1-v": 1, "yu": 1, "yv": -1},
                {"u": -1, "yu": 1}, {"v": -1, "yv": -1}):
    entries = defaultdict(Fraction)
    for letter, factor in factors.items():
        for row, column, coefficient in prepared["matrix"][letter]:
            entries[row, column] += factor*Fraction(coefficient)
    matrices.append({key: value for key, value in entries.items() if value})

dependencies = defaultdict(set)
for matrix in matrices:
    for row, column in matrix:
        dependencies[row].add(column)
keep = {top}
while True:
    enlarged = keep | set().union(*(dependencies[row] for row in keep))
    if enlarged == keep:
        break
    keep = enlarged
original_index = sorted(keep)
index = {old: new for new, old in enumerate(original_index)}
size = len(original_index)
rows = [[[] for _ in range(3)] for _ in range(size)]
denominators = [1]*size
for mode, matrix in enumerate(matrices):
    for (row, column), coefficient in matrix.items():
        if row in keep:
            r, c = index[row], index[column]
            assert c < r
            rows[r][mode].append((c, coefficient))
            denominators[r] = lcm(denominators[r], coefficient.denominator)

symbols = sp.symbols("z2 z3 z5 z7")
def parse(expression):
    expression = re.sub(r"Z\[(\d+)\]", r"z\1", expression).replace("^", "**")
    if "Z[" in expression:
        raise ValueError("A multiple zeta value unexpectedly entered a lower-weight boundary.")
    value = sp.expand(sp.sympify(expression).subs({
        sp.Symbol("z4"): sp.Rational(2, 5)*symbols[0]**2,
        sp.Symbol("z6"): sp.Rational(8, 35)*symbols[0]**3,
    }))
    return value

def monomials(expression):
    return [(int(coefficient.p), int(coefficient.q), tuple(powers))
            for powers, coefficient in sp.Poly(expression, *symbols).terms() if coefficient]

boundary = []
for old in original_index:
    # The highest-weight additive constant cannot affect any nonconstant
    # coefficient and is never a parent in the strictly graded differential.
    boundary.append(sp.S.Zero if old == top else parse(exact["boundary"][old]["exact"]))

radial = json.loads(radial_path.read_text())["function"]["E4"]
@cache
def word_coefficient(word, i, j):
    if not word:
        return Fraction(int(i == j == 0))
    if i+j == 0:
        return Fraction(0)
    if word[0] == "0":
        return word_coefficient(word[1:], i, j)/(i+j)
    if word[0] == "1":
        return sum((word_coefficient(word[1:], a, j) for a in range(i)), Fraction(0))/(i+j)
    return sum((word_coefficient(word[1:], i, b) for b in range(j)), Fraction(0))/(i+j)

reference = sp.expand(sum(sp.Rational(word_coefficient(word, 3, 3))*parse(coefficient)
                          for word, coefficient in radial.items() if word))
lines = [f"{size} {size-1}"]
terms = 0
for r in range(size):
    denominator = denominators[r]
    entries = [(mode, column, coefficient.numerator*(denominator//coefficient.denominator))
               for mode in range(3) for column, coefficient in rows[r][mode]]
    lines.append(f"{denominator} {len(entries)}")
    for mode, column, numerator in entries:
        assert abs(numerator) < 2**63 and denominator < 2**63
        lines.append(f"{mode} {column} {numerator}")
    terms += len(entries)
boundary_terms = [(r, *term) for r, expression in enumerate(boundary) for term in monomials(expression)]
lines.append(str(len(boundary_terms)))
for row, numerator, denominator, powers in boundary_terms:
    lines.append(" ".join(map(str, (row, numerator, denominator, *powers))))
reference_terms = monomials(reference)
lines.append(str(len(reference_terms)))
for numerator, denominator, powers in reference_terms:
    lines.append(" ".join(map(str, (numerator, denominator, *powers))))
data = "\n".join(lines)+"\n"
(BASE/"data.txt").write_text(data)
suffixes = {word[k:] for word in radial for k in range(len(word)+1)}
manifest = {
    "claim_scope": "Data for rigorous face-coefficient recurrence; no finite core has been run by this preparation",
    "state_count": size, "prefix_state_count": size-1, "sparse_term_count": terms,
    "largest_row_denominator": max(denominators),
    "source_sha256": {str(path.relative_to(WORK)): hashlib.sha256(path.read_bytes()).hexdigest()
                      for path in (prepared_path, exact_path, radial_path)},
    "data_sha256": hashlib.sha256(data.encode()).hexdigest(),
    "original_flat_index": original_index,
    "face_matrices": ["1-u + 1-v + yu - yv", "-u + yu", "-v - yv"],
    "boundary": "Exact zeta polynomials through weight seven; unused physical weight-eight constant omitted",
    "constant_omission_scope": "Valid only for nonconstant coefficients; no function-value claim at (1,1)",
    "reference_index": [3, 3], "reference_exact": str(reference),
    "radial_word_count": len(radial), "radial_suffix_state_count": len(suffixes),
    "word_method_note": "Suffix streaming is also memory-bounded; word-grid estimates apply only to unstreamed storage"
}
(BASE/"manifest.json").write_text(json.dumps(manifest, indent=2)+"\n")
print(json.dumps({key: value for key, value in manifest.items() if key != "original_flat_index"}, indent=2))
