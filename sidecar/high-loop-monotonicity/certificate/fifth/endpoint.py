"""Two HPL paths and the exact compatibility checks at the degenerate face."""

from state import kernel, add, clean
from period import period
from physical import polynomial

DIAG = {"v": -1, "w": -1}
FACE = {
    "logv": {"v": 1, "yv": -1},
    "logw": {"w": 1, "yw": 1},
    "log1v": {"1-v": 1, "yw": 1, "yu": -1},
    "log1w": {"1-w": 1, "yv": -1, "yu": 1},
    "diag": {"yv": 2, "yw": -2},
}


def combine(v, i, op):
    _, a = kernel()
    r = {}
    for l, z in op.items():
        for j, k in a[l][i].items():
            if v[j]:
                add(r, v[j], z * k)
    return clean(r)


def apply(v, op, n):
    return [combine(v, i, op) for i in range(n)]


def hpl(base, zero, one):
    v = []
    for i, x in enumerate(base):
        val = {("", q): p for q, p in x.items()}
        for j, op in enumerate([zero, one]):
            for (w, d), r in combine(v, i, op).items():
                assert j or w, ("singular", i, w, d, r)
                val[str(j) + w, d] = r
        v.append(clean(val))
    return v


def constant(v):
    out = []
    for row in v:
        y = {}
        for (w, q), r in row.items():
            for s, b in period(len(w))[w].items():
                p = tuple(sorted(s + q))
                y[p] = y.get(p, 0) + b * r
        out.append(clean(y))
    return out


def endpoint():
    g, _ = kernel()
    n = len(g["boundary"])
    b = [polynomial(z["exact"]) for z in g["boundary"]]
    for slot in "uvw":
        assert not any(apply(b, {"1-" + slot: 1}, n))
    assert apply(b, {"yu": 1}, n) == apply(b, {"yv": 1}, n) == apply(b, {"yw": 1}, n)
    line = hpl(b, {"1-v": 1, "1-w": 1}, DIAG)
    for op in [{"1-u": 1}, FACE["diag"]]:
        assert not any(apply(line, op, n))
    # Only constants through weight eight enter either double or triple cuts.
    d = constant(line[: g["offset"][9]])
    q = d + [{} for _ in range(n - len(d))]
    # At a=0 the diagonal annihilation was checked on the entire HPL expression.
    # For a>=1 the source of H N_v^a (M_v+M_w)^b has weight at most 8.
    for k in range(10):
        h = q
        for _ in range(1, 10 - k):
            h = apply(h, FACE["logv"], n)
            assert not any(apply(h, FACE["diag"], n))
        if k < 8:
            for op in [{"1-u": 1}, {"yv": 1, "yw": 1}]:
                assert not any(apply(q, op, g["offset"][8]))
        q = apply(q, DIAG, n)
    edge = hpl(d[: g["offset"][8]], {"1-u": 1, "yv": -1, "yw": -1}, {"u": -1, "yu": -1})
    return d, constant(edge)


if __name__ == "__main__":
    d, c = endpoint()
    print("diagonal", len(d), "triple origin", len(c))
