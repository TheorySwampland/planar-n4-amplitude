"""Compute the weight-graded transfer rank of the supplied two-loop symbols.

Source: 2112.06243v2, equations labelled eq:amp_two_loop and eq:ff_two_loop.
Run: uv run research/antipodal-amplitude-duality/work/connection-rank.py
This computes a new module-size diagnostic; it is not a new duality check.
"""

from fractions import Fraction
import json


def rank(matrix):
    rows = [[Fraction(entry) for entry in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        candidate = next(
            (index for index in range(pivot, len(rows)) if rows[index][column]),
            None,
        )
        if candidate is None:
            continue
        rows[pivot], rows[candidate] = rows[candidate], rows[pivot]
        divisor = rows[pivot][column]
        rows[pivot] = [entry / divisor for entry in rows[pivot]]
        for index in range(pivot + 1, len(rows)):
            factor = rows[index][column]
            if factor:
                rows[index] = [
                    entry - factor * leading
                    for entry, leading in zip(rows[index], rows[pivot])
                ]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def profile(symbol):
    weight = len(next(iter(symbol)))
    answer = []
    for split in range(weight + 1):
        prefixes = sorted({word[:split] for word in symbol})
        suffixes = sorted({word[split:] for word in symbol})
        matrix = [
            [symbol.get(prefix + suffix, 0) for suffix in suffixes]
            for prefix in prefixes
        ]
        answer.append(rank(matrix))
    return answer


def two_loop(first_coefficient, second_coefficient):
    symbol = {}
    for first in range(3):
        for last in range(3, 6):
            if first != last - 3:
                symbol[(first, first, first, last)] = first_coefficient
                symbol[(first, last, last, last)] = second_coefficient
    return symbol


if __name__ == "__main__":
    amplitude = profile(two_loop(Fraction(1, 2), 1))
    form_factor = profile(two_loop(2, 4))
    print(json.dumps({
        "weight": 4,
        "amplitude_rank_by_prefix_length": amplitude,
        "form_factor_rank_by_prefix_length": form_factor,
        "minimal_graded_state_dimension": {
            "amplitude": sum(amplitude),
            "form_factor": sum(form_factor),
        },
    }, indent=2))
