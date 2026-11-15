"""Prepare the fixed cyclic degree-seven primitive functionals."""

import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


BASE = Path(__file__).resolve().parent
SYSTEM_PATH = BASE.parent / "four-loop-scan" / "system-exact.json"
FIRST_PATH = BASE.parent / "four-loop-kernel" / "first-coproduct.json"
WORD = ("u", "1-u", "1-v", "1-u", "v", "v", "yw")
CYCLE = {
    "u": "v", "v": "w", "w": "u",
    "1-u": "1-v", "1-v": "1-w", "1-w": "1-u",
    "yu": "yv", "yv": "yw", "yw": "yu",
}


def lie_terms(word):
    if len(word) == 1:
        return {word: 1}
    result = defaultdict(int)
    for tail, coefficient in lie_terms(word[1:]).items():
        result[tail + (word[0],)] += coefficient
        result[(word[0],) + tail] -= coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def main():
    system = json.loads(SYSTEM_PATH.read_text())
    first = json.loads(FIRST_PATH.read_text())
    offset = system["offset"][7]
    indices = list(range(196, 226))
    columns = {letter: defaultdict(list) for letter in system["matrix"]}
    for letter, entries in system["matrix"].items():
        for row, column, coefficient in entries:
            columns[letter][column].append((row, Fraction(coefficient)))

    @lru_cache(None)
    def functional(word):
        if not word:
            return {0: Fraction(1)}
        result = defaultdict(Fraction)
        for column, coefficient in functional(word[1:]).items():
            for row, value in columns[word[0]][column]:
                result[row] += coefficient * value
        return {row: coefficient for row, coefficient in result.items() if coefficient}

    word = WORD
    words, rows = [], []
    for _ in range(3):
        result = defaultdict(Fraction)
        for associative, coefficient in lie_terms(word).items():
            for row, value in functional(associative).items():
                result[row] += coefficient * value
        words.append(list(word))
        rows.append([result[offset + index - 1] for index in indices])
        word = tuple(CYCLE[letter] for letter in word)
    targets = [
        {entry["index"]: Fraction(entry["coefficient"])
         for entry in first["first_coproduct"][letter]}
        for letter in ("yu", "yv", "yw")
    ]
    target_values = [
        [sum((value * target.get(index, Fraction(0))
              for index, value in zip(indices, row)), Fraction(0)) for target in targets]
        for row in rows
    ]
    expected = [[Fraction(value, 256) for value in row]
                for row in ((-1, 1, 0), (0, -1, 1), (1, 0, -1))]
    assert target_values == expected
    result = {
        "odd_indices": indices,
        "right_nested_commutators": words,
        "functional_rows": [[str(value) for value in row] for row in rows],
        "target_order": ["Fu", "Fv", "Fw"],
        "target_values": [[str(value) for value in row] for row in target_values],
        "source_sha256": {
            str(path.relative_to(BASE.parent)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (SYSTEM_PATH, FIRST_PATH)
        },
    }
    (BASE / "quartic-functional.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"target_values": result["target_values"]}, indent=2))


if __name__ == "__main__":
    main()
