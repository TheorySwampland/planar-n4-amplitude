"""Exact minimal alphabet support of the published one-loop form-factor symbol."""

from fractions import Fraction
import json


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        candidate = next(
            (row for row in range(pivot, len(rows)) if rows[row][column]), None
        )
        if candidate is None:
            continue
        rows[pivot], rows[candidate] = rows[candidate], rows[pivot]
        divisor = rows[pivot][column]
        rows[pivot] = [value / divisor for value in rows[pivot]]
        for row in range(len(rows)):
            if row != pivot:
                factor = rows[row][column]
                rows[row] = [
                    value - factor * base
                    for value, base in zip(rows[row], rows[pivot])
                ]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def main():
    # Exponent vectors in u, v, w, 1-u, 1-v, 1-w, with w=1-u-v.
    letters = {
        "a": (1, -1, -1, 0, 0, 0),
        "b": (-1, 1, -1, 0, 0, 0),
        "c": (-1, -1, 1, 0, 0, 0),
        "d": (-1, 0, 0, 1, 0, 0),
        "e": (0, -1, 0, 0, 1, 0),
        "f": (0, 0, -1, 0, 0, 1),
    }
    # arXiv:2204.11901v2 equation (57), each coefficient equals -1.
    words = ("ae", "af", "bf", "bd", "cd", "ce")
    matrix = [[0] * 6 for _ in range(6)]
    for first, last in words:
        for i, left in enumerate(letters[first]):
            for j, right in enumerate(letters[last]):
                matrix[i][j] -= left * right
    transpose = [list(row) for row in zip(*matrix)]
    support = [left + right for left, right in zip(matrix, transpose)]
    print(json.dumps({
        "basis": ["u", "v", "w", "1-u", "1-v", "1-w"],
        "coefficient_matrix": matrix,
        "tensor_rank": rank(matrix),
        "joint_slot_support_rank": rank(support),
        "single_fishnet_alphabet_rank_bound": 4,
    }, indent=2))


if __name__ == "__main__":
    main()
