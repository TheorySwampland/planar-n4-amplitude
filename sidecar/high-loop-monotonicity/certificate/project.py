"""Project the weight-eight block for the old face and c_(n,1,1) recursions.

The derivative programs read only offset, dimension, matrix and amplitude in this
file. They read lower-weight constants separately from system-exact.json.
"""
from fractions import Fraction
import hashlib
import json
from physical import INPUT, local


def projected():
    g = local(4)
    top = g["offset"][8]
    assert top == 441
    amp = {i: Fraction(q) for i, q in g["amplitude"]["4"]}
    for letter, entries in g["matrix"].items():
        lower, last = [], {}
        for i, j, q in entries:
            assert j < top
            if i < top:
                lower.append([i, j, q])
            elif i in amp:
                last[j] = last.get(j, Fraction(0)) + amp[i] * Fraction(q)
        g["matrix"][letter] = lower + [[top, j, str(c)] for j, c in last.items() if c]
    g["dimension"][8] = 1
    g["amplitude"]["4"] = [[top, "1"]]
    return {k: g[k] for k in ("offset", "dimension", "matrix", "amplitude")}


if __name__ == "__main__":
    path = INPUT / "four-loop-scan" / "system.json"
    payload = (json.dumps(projected(), separators=(",", ":")) + "\n").encode()
    if path.exists():
        assert path.read_bytes() == payload
    else:
        with path.open("xb") as file:
            file.write(payload)
    print("projected weight-eight matrix", hashlib.sha256(payload).hexdigest())
