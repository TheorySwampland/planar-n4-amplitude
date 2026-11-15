"""Focused check of the last-letter bilocal chain rule at k=1,2."""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json


Q = {
    1: {"XZ": F(1), "ZX": F(1), "ZZ": F(2)},
    2: {
        "XXZ": F(1, 2), "XZX": F(1), "ZXX": F(1, 2),
        "XZZ": F(2), "ZXZ": F(2), "ZZX": F(2), "ZZZ": F(4),
    },
}


def clean(values):
    return {key: value for key, value in values.items() if value}


def differentiate_cut(tensor):
    """Key=(differentiated variable, letter, left H word, right H word)."""
    result = defaultdict(F)
    for word, value in tensor.items():
        for cut in range(len(word) + 1):
            left, right = word[:cut], word[cut:][::-1]
            if left:
                result[("p", left[-1], left[:-1], right)] += value
            if right:
                result[("q", right[-1], left, right[:-1])] += value
    return clean(result)


def marked_pair(tensor):
    result = defaultdict(F)
    for word, value in tensor.items():
        for index, letter in enumerate(word):
            for variable in ("p", "q"):
                result[(variable, letter, word[:index], word[index + 1:][::-1])] += value
    return clean(result)


def main():
    record = {
        "scope": "Only the contested bilocal chain rule, with symbol-order H words",
        "convention": "dH_(wa)=H_w dlog(a)",
        "curve": {"p": "x/(a+x)", "q": "1/(1+ax)"},
        "cancellation": "dX(p)+dX(q)=0 before evaluating the shared coefficient",
        "moment": {},
    }
    for k, tensor in Q.items():
        direct = differentiate_cut(tensor)
        marked = marked_pair(tensor)
        assert direct == marked
        coefficients = {
            letter: {
                (left, right): value
                for (variable, mark, left, right), value in direct.items()
                if variable == "p" and mark == letter
            }
            for letter in "XZ"
        }
        for (variable, letter, left, right), value in direct.items():
            if variable == "q":
                assert coefficients[letter][left, right] == value
        record["moment"][k] = {
            "direct_equals_marked": True,
            "coefficient": {
                letter: [[left, right, str(value)] for (left, right), value in sorted(values.items())]
                for letter, values in coefficients.items()
            },
        }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print("k=1,2: direct cut derivative equals marked pairing")


if __name__ == "__main__":
    main()
