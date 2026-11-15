"""Fixed exact coproduct certificate for the new four-loop odd sector."""

import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


BASE = Path(__file__).resolve().parent
SYSTEM_PATH = BASE.parent / "four-loop-scan" / "system-exact.json"
FIRST_PATH = BASE / "first-coproduct.json"
LADDER_PATH = BASE / "ladder-span.json"
WORD = ("u", "1-u", "1-v", "1-u", "v", "v", "yw")


def add(*vectors):
    result = defaultdict(Fraction)
    for vector in vectors:
        for row, coefficient in vector.items():
            result[row] += coefficient
    return {row: coefficient for row, coefficient in result.items() if coefficient}


def scale(vector, factor):
    return {row: factor * value for row, value in vector.items() if factor * value}


def lie_terms(word):
    """Associative words are stored in application order, first applied first."""
    if len(word) == 1:
        return {word: 1}
    result = defaultdict(int)
    for tail, coefficient in lie_terms(word[1:]).items():
        result[tail + (word[0],)] += coefficient
        result[(word[0],) + tail] -= coefficient
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def main():
    system = json.loads(SYSTEM_PATH.read_text())
    first = json.loads(FIRST_PATH.read_text())
    ladder = json.loads(LADDER_PATH.read_text())
    offsets = system["offset"]
    rows = {letter: defaultdict(list) for letter in system["matrix"]}
    columns = {letter: defaultdict(list) for letter in system["matrix"]}
    for letter, entries in system["matrix"].items():
        for row, column, coefficient in entries:
            value = Fraction(coefficient)
            rows[letter][row].append((column, value))
            columns[letter][column].append((row, value))

    def coproduct(vector, letter):
        result = defaultdict(Fraction)
        for row, coefficient in vector.items():
            for column, value in rows[letter][row]:
                result[column] += coefficient * value
        return {row: coefficient for row, coefficient in result.items() if coefficient}

    @lru_cache(None)
    def word_functional(word):
        if not word:
            return {0: Fraction(1)}
        result = defaultdict(Fraction)
        for column, coefficient in word_functional(word[1:]).items():
            for row, value in columns[word[0]][column]:
                result[row] += coefficient * value
        return {row: coefficient for row, coefficient in result.items() if coefficient}

    def encode(vector, weight):
        return [
            {"weight": weight, "index": row - offsets[weight] + 1,
             "coefficient": str(coefficient)}
            for row, coefficient in sorted(vector.items())
        ]

    targets = {
        letter: {
            offsets[7] + item["index"] - 1: Fraction(item["coefficient"])
            for item in first["first_coproduct"][letter]
        }
        for letter in ("yu", "yv", "yw")
    }
    target = targets["yu"]
    sums = [add(coproduct(target, x), coproduct(target, f"1-{x}")) for x in ("u", "v", "w")]
    invariants = {
        "a": scale(add(sums[1], sums[2]), Fraction(-1, 2)),
        "b": scale(add(sums[0], sums[2]), Fraction(-1, 2)),
        "c": scale(add(sums[0], sums[1]), Fraction(-1, 2)),
        "mu+mv+mw": add(*(coproduct(target, f"1-{x}") for x in ("u", "v", "w"))),
    }
    repeated = target
    depth = {}
    for length in range(1, 7):
        repeated = coproduct(repeated, "yu")
        if length in (2, 4, 5, 6):
            depth[str(length)] = encode(repeated, 7 - length)

    functional = add(*(
        scale(word_functional(word), Fraction(coefficient))
        for word, coefficient in lie_terms(WORD).items()
    ))
    odd_indices = ladder["odd_indices"]
    odd_functional = {
        offsets[7] + index - 1: functional.get(offsets[7] + index - 1, Fraction(0))
        for index in odd_indices
    }
    odd_functional = {row: value for row, value in odd_functional.items() if value}
    target_values = {
        letter: sum((functional.get(row, Fraction(0)) * value for row, value in vector.items()), Fraction(0))
        for letter, vector in targets.items()
    }
    ladder_values = [
        sum((functional.get(offsets[7] + index - 1, Fraction(0)) * value
             for index, value in zip(odd_indices, vector)), Fraction(0))
        for block in ladder["pair_orientation"] for vector in block
    ]
    assert target_values == {"yu": Fraction(-1, 256), "yv": Fraction(1, 256), "yw": Fraction(0)}
    assert all(value == 0 for value in ladder_values)
    assert invariants["a"] == {} and invariants["mu+mv+mw"] == {}
    assert invariants["b"][offsets[6] + 99] == Fraction(-1, 512)
    result = {
        "convention": first["convention"],
        "source_sha256": {str(path.relative_to(BASE.parent)): hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in (SYSTEM_PATH, FIRST_PATH, LADDER_PATH)},
        "alphabet": {"a": "u/(v*w)", "b": "v/(u*w)", "c": "w/(u*v)", "m_u": "(1-u)/u"},
        "invariant_coproducts": {name: encode(vector, 6) for name, vector in invariants.items()},
        "repeated_yu_on_Fu": depth,
        "right_nested_commutator": list(WORD),
        "commutator_convention": "[A,B]=AB-BA; operators act on the target from the right",
        "odd_functional": encode(odd_functional, 7),
        "functional_on_first_coproduct": {letter: str(value) for letter, value in target_values.items()},
        "functional_on_ladder_generators": [str(value) for value in ladder_values],
        "cyclic_quotient_rank_lower_bound": 2,
    }
    (BASE / "odd-structure.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"functional_on_first_coproduct": result["functional_on_first_coproduct"],
                      "ladder_generator_values": result["functional_on_ladder_generators"]}, indent=2))


if __name__ == "__main__":
    main()
