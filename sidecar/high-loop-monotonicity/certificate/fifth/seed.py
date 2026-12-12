"""Exact power-zero, logarithm-zero columns of the double and triple cuts."""

import hashlib
from endpoint import endpoint, apply, combine, FACE
from state import kernel, Q, add, clean
from pathlib import Path
import math
import json


def sine(v, op, degree):
    r = [{} for _ in range(degree)]
    # A direct sum of graded columns. Add 2 to the period weight at each step.
    y = v
    s = 0
    while any(y):
        if len(y) < degree:
            y = y + [{} for _ in range(degree - len(y))]
        y = apply(y, op, degree)
        if s % 2 == 0:
            q = Q((-6) ** (s // 2), math.factorial(s + 1))
            for i, t in enumerate(y):
                if t:
                    add(r[i], {("z2",) * (s // 2) + a: z for a, z in t.items()}, q)
        s += 1
    return [clean(x) for x in r]


OPS = {
    "ell_u": {"u": -1, "yu": -1},
    "ell_v": {"v": -1, "yv": -1},
    "ell_w": {"w": -1, "yw": -1},
}
for x in "uvw":
    OPS["A_" + x] = {z: 1 for z in "uvw" if z != x} | {"1-" + x: 1}
for x in "uvw":
    OPS["E_" + x] = {p + z: 1 for z in "uvw" if z != x for p in ("", "1-")}


def both():
    g, _ = kernel()
    n = len(g["boundary"])
    D, C = endpoint()
    V = C
    for j, z in enumerate(("ell_u", "ell_v", "ell_w")):
        V = sine(V, OPS[z], g["offset"][9 + j] if j < 2 else n)
    F = D
    for j, z in enumerate(("logv", "logw")):
        F = sine(F, {k: -a for k, a in FACE[z].items()}, g["offset"][10] if j == 0 else n)
    return D, C, F, V


def verify(F, V):
    g, _ = kernel()
    for U in (F, V):
        for k in (2, 3, 4, 5):
            out = {}
            for i, q in g["amplitude"][str(k)]:
                add(out, U[i], Q(q) * (-1) ** k)
            assert not clean(out)
    # Compare the four-loop weight-seven projections with the four-loop cut construction.
    for l in "uvw":
        for slot, x in [(l, Q(101, 160)), ("1-" + l, Q(-101, 160)), ("y" + l, Q(-31, 32))]:
            out = {}
            for i, q in g["amplitude"]["4"]:
                add(out, combine(V, i, {slot: 1}), Q(q))
            assert clean(out) == {("z2", "z2"): x}
    for z, op in FACE.items():
        assert not combine(F, 537, op)
    for z, op in OPS.items():
        x = combine(V, 537, op)
        if z.startswith("ell"):
            assert x == {("z2",) * 3: Q(-644096, 7), ("z3",) * 2: 4096}
        if z.startswith("A"):
            assert x == {("z2",) * 3: Q(-2919424, 105), ("z3",) * 2: -40960}
        if z.startswith("E"):
            assert not x


if __name__ == "__main__":
    D, C, F, V = both()
    verify(F, V)
    data = [
        {i: {" ".join(k): str(p) for k, p in v.items()} for i, v in enumerate(u) if v}
        for u in [D, C, F, V]
    ]
    content = json.dumps(data, separators=(",", ":")).encode("ascii") + b"\n"
    assert (
        hashlib.sha256(content).hexdigest()
        == "cc37a6585a71a73076b55bdc7089badba1d02a954d0bf6a451ba6fe1fa2260e3"
    )
    path = Path(__file__).with_name("cols.json")
    if path.exists():
        assert path.read_bytes() == content
    else:
        path.write_bytes(content)
    print("nonzero entries", list(map(len, data)))
    print("cols.json", hashlib.sha256(content).hexdigest())
