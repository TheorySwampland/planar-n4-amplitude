"""Reduce the highest regulator-log coefficients to four longitudinal letters."""

from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path


def main():
    directory = Path(__file__).resolve().parent
    source = json.loads((directory / "qbar-source-assembly.json").read_text())
    denominator = source["common_denominator"]
    # Columns express u, tau, tau+u, 1+u*tau in the factorized x alphabet.
    images = [
        {1: 1},
        {8: 1, 11: 1, 10: -1, 9: -1},
        {3: 1, 13: 1, 9: -1, 10: -1},
        {3: 1, 14: 1, 9: -1, 10: -1},
    ]
    pivots = [1, 8, 13, 14]
    result = {
        "alphabet": ["u", "tau", "tau+u", "1+u*tau"],
        "convention": "F=sum_k log(epsilon)^k/k! F_k; matrices describe S2(F_2)",
        "matrix": {},
    }
    for name, coefficients in source["component_log_coefficient"].items():
        original = {tuple(word): Fraction(value, denominator) for word, value in coefficients.get("2", [])}
        reduced = [[original.get((i, j), Fraction(0)) for j in pivots] for i in pivots]
        reconstructed = defaultdict(Fraction)
        for i in range(4):
            for j in range(4):
                for a, first in images[i].items():
                    for b, last in images[j].items():
                        reconstructed[a, b] += reduced[i][j] * first * last
        reconstructed = {word: value for word, value in reconstructed.items() if value}
        if reconstructed != original:
            raise ValueError(f"Incomplete four-letter reduction for {name}")
        result["matrix"][name] = [[str(value) for value in row] for row in reduced]
    (directory / "qbar-leading-log.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
