"""Extract exact noncosmic E4 coproduct data from the retained source export."""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path


BASE = Path(__file__).resolve().parent
SOURCE = BASE.parent / "four-loop-scan/system-exact.json"
ORIGINAL = BASE.parent / "three-loop/hexagon_coproducts_5loops.m"


def main():
    data = json.loads(SOURCE.read_text())
    dimensions, offsets = data["dimension"], data["offset"]
    decode = {}
    for weight, (offset, count) in enumerate(zip(offsets, dimensions)):
        decode.update({offset + i: (weight, i + 1) for i in range(count)})
    coproduct = defaultdict(lambda: defaultdict(dict))
    for letter, entries in data["matrix"].items():
        for row, col, coefficient in entries:
            coproduct[decode[row]][letter][decode[col]] = Fraction(coefficient)

    parity = {(0, 1): 0}
    for weight in range(1, 9):
        for index in range(1, dimensions[weight] + 1):
            inferred = {
                parity[lower] ^ int(letter in ("yu", "yv", "yw"))
                for letter, entries in coproduct[weight, index].items()
                for lower in entries
            }
            assert len(inferred) <= 1, (weight, index, inferred)
            parity[weight, index] = next(iter(inferred), 0)

    amplitude = {decode[index]: Fraction(coefficient)
                 for index, coefficient in data["amplitude"]["4"]}
    first = {}
    for letter in data["matrix"]:
        values = defaultdict(Fraction)
        for function, coefficient in amplitude.items():
            for lower, entry in coproduct[function][letter].items():
                values[lower] += coefficient * entry
        first[letter] = {function: value for function, value in values.items() if value}
    for coordinate in "uvw":
        assert first[coordinate] == {
            key: -value for key, value in first["1-" + coordinate].items()
        }

    def encode(vector):
        return [{"weight": w, "index": n, "coefficient": str(value)}
                for (w, n), value in sorted(vector.items())]

    result = {
        "convention": "E4=euvw[4]/16; a=2g^2; no cosmic normalization",
        "source": str(SOURCE.relative_to(BASE.parent)),
        "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
        "original": str(ORIGINAL.relative_to(BASE.parent)),
        "original_sha256": sha256(ORIGINAL.read_bytes()).hexdigest(),
        "dimensions": dimensions,
        "odd_basis": {str(weight): [index for index in range(1, dimensions[weight] + 1)
                                     if parity[weight, index]]
                      for weight in range(9)},
        "amplitude": encode(amplitude),
        "first_coproduct": {letter: encode(vector) for letter, vector in first.items()},
        "final_entry_identity": "C_(1-u) E4=-C_u E4, and cyclic; exact",
    }
    (BASE / "first-coproduct.json").write_text(json.dumps(result, indent=2) + "\n")
    print("Odd basis counts:", {w: len(v) for w, v in result["odd_basis"].items()})
    print("First-coproduct support:", {letter: len(v) for letter, v in first.items()})
    for letter in ("yu", "yv", "yw"):
        print(letter, [(n, str(c)) for (w, n), c in sorted(first[letter].items())])


if __name__ == "__main__":
    main()
