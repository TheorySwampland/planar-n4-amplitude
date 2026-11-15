"""Verify the exact left certificate without rebuilding differential columns."""

from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
matrix = json.loads((HERE / "product-fit-matrix.json").read_text())
result = json.loads((HERE / "product-fit-result.json").read_text())
assert matrix["source_sha256"] == sha256((HERE / "product-fit-system.json").read_bytes()).hexdigest()
assert result["matrix_sha256"] == sha256((HERE / "product-fit-matrix.json").read_bytes()).hexdigest()
assert len(matrix["column"]) == 80
detected = [False, False]
for certificate in result["contradiction"]:
    left = defaultdict(Q)
    right = [Q(0), Q(0)]
    for row_index, coefficient in certificate["left_certificate"]:
        coefficient = Q(coefficient)
        row = matrix["row"][row_index]
        for column, value in row["A"]:
            left[column] += coefficient * Q(value)
        for case in range(2):
            right[case] += coefficient * Q(row["rhs"][case])
    assert all(value == 0 for value in left.values())
    assert [str(value) for value in right] == certificate["rhs"]
    detected = [old or bool(value) for old, value in zip(detected, right)]
    print("All 80 columns annihilated; source images:", [str(value) for value in right])
assert all(detected)
print("Both constant-coefficient ansatz systems are inconsistent.")
