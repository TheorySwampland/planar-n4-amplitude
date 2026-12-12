"""Dyadic changes of basis for a certified two-norm estimate on each weight."""

from projection import Log
from reduce import R, HERE
from functools import lru_cache
from itertools import permutations
import numpy as np
import math
import hashlib
import struct
import sys

P = 224
U = 1 << P
MAX = U << 15
TINY = U >> 140


def mag(a):
    return max(abs(x) for x in a.flat)


def eye(n):
    a = np.zeros((n, n), dtype=object)
    for i in range(n):
        a[i, i] = U
    return a


def cholesky(g):
    n = len(g)
    a = np.zeros_like(g)
    for i in range(n):
        for j in range(i + 1):
            v = g[i, j] - sum(a[i, k] * a[j, k] for k in range(j))
            a[i, j] = math.isqrt(v) if i == j else v // a[j, j]
    return a


def inverse(x):
    n = len(x)
    a = np.zeros_like(x)
    for i in range(n):
        for j in range(i + 1):
            a[i, j] = ((U * U if i == j else 0) - sum(x[i, k] * a[k, j] for k in range(j, i))) // x[
                i, i
            ]
    assert mag(a @ x - eye(n) * U) <= TINY * U
    return a


@lru_cache(None)
def zeta(p):
    assert p in (2, 3, 5, 7)
    f = [R(1, i**p) for i in range(1, P + 12)]
    s = R(0)
    for i in range(1, P + 11):
        s += f[0] / (1 << i)
        f = [x - y for x, y in zip(f, f[1:])]
    return s / (1 - R(2, 2**p))


def dy(v):
    return int(v * U // 1)


def encode_scalar(x, tol):
    assert type(x) is int
    y = float(x) / U
    a, b = y.as_integer_ratio()
    assert abs(x * b - a * U) <= b * tol
    # The file stores the binary64 bit pattern as a decimal unsigned integer.
    return str(struct.unpack(">Q", struct.pack(">d", y))[0])


def emit(a, threshold=U >> 52):
    return " ".join(encode_scalar(x, threshold) for x in a.flat)


def prepare(name):
    model = Log(name)
    model.verify()
    w, d = model.w, model.D
    l = 9 if name == "bulk" else 5
    assert max(w) <= 60 and d <= 8
    out = [" ".join(map(str, [d, l, *w]))]
    xs = []
    for k in range(d + 1):
        n, m = w[k], (w[k - 1] if k else 0)
        v = np.zeros((n, 1), dtype=object)
        a = np.zeros((n, l, m), dtype=object)
        for (i, j, t), r in model.m[k].items():
            a[i, j, t] = dy(r)
        for (i, t), r in model.z[k].items():
            assert abs(r) < 2**15 and len(t) <= 4
            v[i, 0] += dy(r * math.prod(zeta(int(z[1:])) for z in t))
        assert mag(v) < MAX and len(model.z[k]) < 512
        if k:
            assert mag(a) < MAX
            a = (a @ xs[-1] // U).reshape(n, l * m)
        else:
            a = a.reshape(n, 0)
        raw = np.hstack((a, v))
        x = cholesky(raw @ raw.T)
        y = inverse(x)
        assert mag(x) < MAX and mag(y) < MAX
        xs.append(x)
        b = y @ raw // U
        assert mag(b @ b.T - eye(n) * U) < TINY * U and mag(b) <= U + 1
        out.append(emit(b[:, -1]))
        # Letter, output, input.
        if k:
            out.append(emit(b[:, :-1].reshape(n, l, m).transpose(1, 0, 2)))
    assert xs[0][0, 0] == U
    # Positive output scale, rounded up for any lower bound test.
    assert w[-1] == 1
    scale = xs[-1][0, 0]
    assert U < scale < MAX and scale // U == ({3: 5350, 2: 464}[model.n])
    out.append(str(scale // U + 1))
    print(name, "scale", scale / U, "width", w, flush=True)
    for order in permutations(range(model.n + 1)):
        z = [model.form(order[:j]) for j in range(1, model.n + 1)]
        rows = []
        for p, q in sorted(model.rows(order).items()):
            k = d - sum(p)
            mask = sum(1 << j for j, r in enumerate(p) if r)
            drop = 0
            if name == "bulk" and k == 1:
                atom = {i: t for (i, t, m), coef in model.m[1].items() if coef == 1}
                assert len(atom) == 9 and len(model.m[1]) == 9
                if all(atom[i] in {3, 4, 5} and b > 0 for i, b in q.items()):
                    drop = sum(1 << h for h, v in enumerate(z) if not model.act(q, k, v))
            if name == "face":
                if order[-1] == 1 and p[1]:
                    # The cut is regular across equal arguments.
                    continue
                if order == (1, 0, 2) and p == (0, 7):
                    # log(1+s)-log(s)-log(1+t) at t=0.
                    tr = {t: q.get(i, 0) for (i, t, j), b in model.m[1].items() if b == 1}
                    assert tr[2] > 0 and tr[0] == tr[3] == -tr[2] and tr[1] == 0
                    assert all(not model.act(q, k, v) for v in z)
                    continue
            assert max(abs(x) for x in q.values()) < 2**30
            h = [dy(q.get(i, R(0))) for i in range(w[k])]
            g = np.array(h, dtype=object) @ xs[k] // scale
            size = mag(g)
            assert size > 0
            rows.append(" ".join(map(str, [k, mask, drop, *p])) + " " + emit(g, (size >> 51) + 1))
        out.append("".join(map(str, order)) + " " + str(len(rows)))
        out.extend(rows)
    return ("\n".join(out) + "\n").encode("ascii")


if __name__ == "__main__":
    for name in sys.argv[1:] or ["face", "bulk"]:
        content = prepare(name)
        path = HERE / (name + ".dat")
        digest = {
            "bulk": "2feef74f76328e9a4732fed6f8c784f828cd290ab2586cd7e4bafe2aaf69ea54",
            "face": "d2865d620d42594b2e9b4103d9737dd1295a8619b0bbdaa97923c1cdae7b39a1",
        }
        assert hashlib.sha256(content).hexdigest() == digest[name]
        if path.exists():
            assert path.read_bytes() == content
        else:
            path.write_bytes(content)
        print(name, hashlib.sha256(content).hexdigest(), flush=True)
