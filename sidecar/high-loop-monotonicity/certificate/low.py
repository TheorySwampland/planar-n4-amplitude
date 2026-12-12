"""Compare the small face table in Section 6 to the coloured radial words.

No Arb calls. This does not establish the infinite-strip or the finite-core
ball inclusions. Only i <= 8 and j <= 2 are tested.
"""
from collections import defaultdict
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import json
from physical import polynomial
from simplex import hpl

WORK = Path(__file__).resolve().parent / "work"
FACE = WORK / "four-loop-face"


def read(path):
    return json.loads(path.read_bytes())


@cache
def radial(w, i, j):
    if not w:
        return Q(i == j == 0)
    if not i+j or w.count("1") > i or w.count("2") > j:
        return Q(0)
    if w[0] == "0":
        return radial(w[1:], i, j) / (i+j)
    if w[0] == "1":
        return sum((radial(w[1:], h, j) for h in range(i)), Q(0))/(i+j)
    assert w[0] == "2"
    return sum((radial(w[1:], i, h) for h in range(j)), Q(0))/(i+j)


def combine(rows):
    result = defaultdict(Q)
    for expr, scalar in rows:
        if scalar:
            for key, q in polynomial(expr).items():
                result[key] += q * scalar
    return {key: value for key, value in result.items() if value}


def main():
    words = read(FACE/"radial.json")["function"]["E4"]
    assert len(words) == 3527
    assert sum("1" in w and "2" in w for w in words) == 3184
    assert all(not w or w[-1] in "12" for w in words)
    flip = str.maketrans("12", "21")
    assert all(polynomial(words[w.translate(flip)]) == polynomial(c) for w,c in words.items())
    pure = read(WORK/"four-loop-line/certificate.json")["exact_low_degree"]
    normal1 = read(FACE/"first-normal-coefficient.json")["result"]
    normal2 = read(FACE/"normal-family.json")["normal"]["2"]
    for i in range(1,9):
        expected = [
            polynomial(pure[str(i)]),
            polynomial(normal1[i]["coefficient"]),
            combine((c,hpl(w,i+2-int(p))) for p,d in normal2.items() for w,c in d.items()),
        ]
        assert normal1[i]["n"] == i
        for j in range(3):
            actual = combine((c,radial(w,i,j)) for w,c in words.items())
            assert actual == expected[j], (i,j)
    print("3527 radial words, exchange symmetry, 24 exact low-degree face identities")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    main()
