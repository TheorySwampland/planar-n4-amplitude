"""Exact forward and backward state reduction, with reconstruction checks."""

import hashlib
from seed import kernel, OPS, FACE
from state import L
from pathlib import Path
import json
from gmpy2 import mpq as R

HERE = Path(__file__).resolve().parent


def loadseed():
    g, _ = kernel()
    content = (HERE / "cols.json").read_bytes()
    assert (
        hashlib.sha256(content).hexdigest()
        == "cc37a6585a71a73076b55bdc7089badba1d02a954d0bf6a451ba6fe1fa2260e3"
    )
    m = [
        {
            i: {tuple(x.split()): R(v) for x, v in y.items()}
            for i, y in ((int(j), z) for j, z in u.items())
        }
        for u in json.loads(content)
    ]
    return [[q.get(i, {}) for i in range(len(g["boundary"]))] for q in m]


def accum(d, source, a):
    if a:
        for k, q in source.items():
            v = d.get(k, 0) + q * a
            if v:
                d[k] = v
            else:
                d.pop(k, None)


def rref(a):
    rows = [v.copy() for v in a if v]
    piv = {}
    while rows:
        # Largest absolute rational pivot, with deterministic first tie.
        i, j = max(
            ((i, max(v, key=lambda k: abs(v[k]))) for i, v in enumerate(rows)),
            key=lambda ij: abs(rows[ij[0]][ij[1]]),
        )
        r = rows.pop(i)
        q = 1 / R(r[j])
        v = {k: x * q for k, x in r.items()}
        for x in rows:
            if j in x:
                accum(x, v, -x[j])
        for x in piv.values():
            if j in x:
                accum(x, v, -x[j])
        piv[j] = v
        rows = [x for x in rows if x]
    return piv


def decompose(v, piv, check=False):
    out = {j: v[k] for j, k in enumerate(piv) if v.get(k)}
    if check:
        t = v.copy()
        for j, k in enumerate(piv):
            if j in out:
                accum(t, piv[k], -out[j])
        assert not t
    return out


def matrices(cut, n=5, check=False):
    g, m = kernel()
    d = len(cut)
    top = 2 * n
    # Remove one unit of weight per discontinuity.
    shift = 3 if d == 9 else 2
    D = top - shift
    rr = [None] * (D + 1)
    mat = [{} for _ in range(D + 1)]
    rr[D] = [{i: R(q) * (-1) ** n for i, q in g["amplitude"][str(n)]}]
    for h in range(D, 0, -1):
        raw = []
        for a in rr[h]:
            b = {l: {} for l in L}
            for l in L:
                for i, q in a.items():
                    for j, x in m[l][i].items():
                        x = R(x.numerator, x.denominator)
                        b[l][j] = b[l].get(j, 0) + q * x
            for op in cut.values():
                row = {}
                for l, z in op.items():
                    accum(row, b[l], z)
                raw.append(row)
        piv = rref(raw)
        rr[h - 1] = list(piv.values())
        for k, a in enumerate(raw):
            for j, v in decompose(a, piv, check).items():
                mat[h][k // d, k % d, j] = v
        print("pull", h, len(rr[h]), len(mat[h]), flush=True)
    Vs = loadseed()[3 if d == 9 else 2]
    trans = [None] * (D + 1)
    width = [0] * (D + 1)
    reduced = []
    seeds = []
    for h in range(D + 1):
        a = [{} for _ in rr[h]]
        for i, r in enumerate(rr[h]):
            for j, x in r.items():
                accum(a[i], Vs[j], x)
        for (i, l, j), x in mat[h].items():
            for k, q in trans[h - 1][j].items():
                t = (l, k)
                y = a[i].get(t, 0) + q * x
                if y:
                    a[i][t] = y
                else:
                    a[i].pop(t, None)
        if h == D:
            rows = a
        else:
            piv = rref(a)
            rows = list(piv.values())
            trans[h] = [decompose(v, piv, check) for v in a]
        z = {}
        di = {}
        for i, r in enumerate(rows):
            for k, x in r.items():
                if k and isinstance(k[0], int):
                    di[i, *k] = x
                else:
                    z[i, k] = x
        print(
            "push",
            h,
            len(rows),
            len(di),
            len(set((i, j) for i, l, j in di)),
            "origin",
            len(z),
            set(q for i, q in z),
            "bits",
            max(
                [0]
                + [
                    max(int(abs(q.numerator)).bit_length(), int(q.denominator).bit_length())
                    for q in di.values()
                ]
            ),
            flush=True,
        )
        width[h] = len(rows)
        reduced.append(di)
        seeds.append(z)
    return width, reduced, seeds


def export(A, name):
    w, mat, z = A
    data = {
        "width": w,
        "edges": [[[i, l, j, str(q)] for (i, l, j), q in sorted(d.items())] for d in mat],
        "seeds": [[[i, v, str(q)] for (i, v), q in sorted(d.items())] for d in z],
    }
    content = json.dumps(data).encode("ascii")
    path = HERE / (name + ".json")
    digest = {
        "bulk": "ac7f58c45ee9941f41da705257c20734081ad3629b8dee747363b4e8dab0df83",
        "face": "16840b3eb5a7dbd8cdffdcf57082594455493fd1356b04dcbacb463c15fee5b9",
    }
    assert hashlib.sha256(content).hexdigest() == digest[name]
    if path.exists():
        assert path.read_bytes() == content
    else:
        path.write_bytes(content)
    print(path.name, digest[name], flush=True)


def load(name):
    d = json.loads((HERE / (name + ".json")).read_text())
    return (
        d["width"],
        [{(i, l, j): R(q) for i, l, j, q in t} for t in d["edges"]],
        [{(i, tuple(v)): R(q) for i, v, q in t} for t in d["seeds"]],
    )


if __name__ == "__main__":
    export(matrices(OPS, 5, True), "bulk")
    export(matrices(FACE, 5, True), "face")
