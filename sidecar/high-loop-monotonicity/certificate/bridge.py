"""Check exactly which four-loop cut projections are used in bulk/basis.py.

Requires physical.py --extract and the pinned cols.json. For the derivation of
these columns run fifth/seed.py first. No floating arithmetic or chart replay.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import hashlib
import json
from physical import local
from bulk.cut import alphabet, cutseed, tensor2, top, dot


def check():
    g4, g5 = local(4), local(5)
    assert g4["dimension"] == g5["dimension"][:9]
    assert g4["offset"] == g5["offset"][:9]
    assert g4["amplitude"]["4"] == g5["amplitude"]["4"]
    assert g4["boundary"] == g5["boundary"][:513]
    for key, rows in g4["matrix"].items():
        assert rows == [r for r in g5["matrix"][key] if r[0] < 513]
    raw = (Path(__file__).parent / "fifth" / "cols.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "cc37a6585a71a73076b55bdc7089badba1d02a954d0bf6a451ba6fe1fa2260e3"
    cols = json.loads(raw)
    assert list(map(len, cols)) == [231, 301, 151, 207]
    v = cols[3]
    for d in range(3, 9):
        offset = g5["offset"][d]
        terms = defaultdict(dict)
        for i in range(g5["dimension"][d]):
            for period, value in v.get(str(offset + i), {}).items():
                terms[period][i+1] = Fraction(value)
        if d in (3, 5):
            assert dict(terms) == {("" if d == 3 else "z2"): cutseed(d)}
        elif d == 4:
            assert not terms
        elif d == 6:
            assert all(not tensor2(4, 6, col, alphabet("old")) for col in terms.values())
        elif d == 7:
            ref = tensor2(4, 7, cutseed(7), alphabet("old"))
            assert len(ref) == 9 and "z2 z2" in terms
            for period, col in terms.items():
                assert tensor2(4, 7, col, alphabet("old")) == (ref if period == "z2 z2" else {})
        else:
            assert all(dot(top[4], col) == 0 for col in terms.values())
        print("weight", d, "matched", sum(map(len, terms.values())), "input monomials")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    check()
