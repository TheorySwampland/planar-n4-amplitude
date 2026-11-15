"""Fixed exact primitive certificate for the cubic Horn candidate."""

import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


BASE = Path(__file__).resolve().parent
SYSTEM_PATH = BASE.parent / "four-loop-scan" / "system-exact.json"
LADDER_PATH = BASE / "cubic-ladder.json"
TERMS = (
    (1, ("u", "v", "yu", "1-u", "u", "w")),
    (1, ("w", "u", "yu", "v", "w", "1-w")),
    (2, ("u", "1-v", "1-u", "v", "v", "yw")),
    (1, ("u", "1-u", "1-v", "1-u", "v", "yw")),
    (-1, ("w", "yw", "yw", "1-u", "yu", "v")),
)


def rational(value):
    return Fraction(str(value).replace("\\/", "/"))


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
    ladder = json.loads(LADDER_PATH.read_text())
    offset = system["offset"][6]
    columns = {letter: defaultdict(list) for letter in system["matrix"]}
    for letter, entries in system["matrix"].items():
        for row, column, coefficient in entries:
            columns[letter][column].append((row, rational(coefficient)))

    @lru_cache(None)
    def functional(word):
        if not word:
            return {0: Fraction(1)}
        result = defaultdict(Fraction)
        for column, coefficient in functional(word[1:]).items():
            for row, value in columns[word[0]][column]:
                result[row] += coefficient * value
        return {row: coefficient for row, coefficient in result.items() if coefficient}

    values = defaultdict(Fraction)
    for factor, commutator in TERMS:
        for word, coefficient in lie_terms(commutator).items():
            for row, value in functional(word).items():
                values[row] += factor * coefficient * value
    odd_indices = ladder["odd_indices"]
    row = [values[offset + index - 1] for index in odd_indices]

    def evaluate(vector):
        return sum((a * rational(b) for a, b in zip(row, vector)), Fraction(0))

    ladder_values = [evaluate(vector) for vector in ladder["ladder_vectors"]]
    candidate_values = [evaluate(vector) for vector in ladder["candidate_vectors"]]
    assert row == list(map(Fraction, (4, 4, 4, 4, 4, 4, 10, 12, 18, 10, 12, 18, 20)))
    assert all(value == 0 for value in ladder_values)
    assert candidate_values == [Fraction(0), Fraction(-5, 8)]
    result = {
        "source_sha256": {
            str(path.relative_to(BASE.parent)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (SYSTEM_PATH, LADDER_PATH)
        },
        "commutator_convention": "Right nested; [A,B]=AB-BA; operators act from the right",
        "commutators": [{"coefficient": factor, "word": list(word)} for factor, word in TERMS],
        "odd_indices": odd_indices,
        "functional": [str(value) for value in row],
        "ladder_values": [str(value) for value in ladder_values],
        "candidate_order": ladder["candidate_order"],
        "candidate_values": [str(value) for value in candidate_values],
        "value_on_G6112": "20",
        "scope": "Pure Horn candidates; physical joint-integral identification is separate",
    }
    (BASE / "cubic-primitive.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"ladder_values": result["ladder_values"],
                      "candidate_values": result["candidate_values"],
                      "value_on_G6112": "20"}, indent=2))


if __name__ == "__main__":
    main()
