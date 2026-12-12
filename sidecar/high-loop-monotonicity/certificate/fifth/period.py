"""Regularized binary iterated integrals at one through weight eight."""

from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from state import add, clean
from physical import mul


def words(n):
    return ["".join(v) for v in product("01", repeat=n)]


@lru_cache(None)
def sh(a, b):
    if not a or not b:
        return Counter([a + b])
    out = Counter({a[0] + w: n for w, n in sh(a[1:], b).items()})
    out.update({b[0] + w: n for w, n in sh(a, b[1:]).items()})
    return out


def pack(a):
    return "".join("0" * (i - 1) + "1" for i in a)


def unpack(w):
    assert w[-1] == "1"
    return tuple(len(s) + 1 for s in w[:-1].split("1"))


@lru_cache(None)
def stuff(a, b):
    if not a or not b:
        return Counter([a + b])
    out = Counter()
    for t, c in [
        ((a[0],), stuff(a[1:], b)),
        ((b[0],), stuff(a, b[1:])),
        ((a[0] + b[0],), stuff(a[1:], b[1:])),
    ]:
        out.update({t + j: n for j, n in c.items()})
    return out


def equations(n):
    z = {
        2: {("z2",): Q(1)},
        3: {("z3",): Q(1)},
        4: {("z2", "z2"): Q(2, 5)},
        5: {("z5",): Q(1)},
        6: {("z2", "z2", "z2"): Q(8, 35)},
        7: {("z7",): Q(1)},
        8: {("z2",) * 4: Q(24, 175)},
    }
    yield {"0" * (n - 1) + "1": 1}, z[n]
    if n == 8:
        yield {pack((5, 3)): 1}, {("z53",): Q(1)}
    for a in words(n):
        b = a[::-1].translate(str.maketrans("01", "10"))
        if a < b:
            yield {a: 1, b: -1}, {}
    for m in range(1, n // 2 + 1):
        for a in words(m):
            for b in words(n - m):
                if len(a) == len(b) and a > b:
                    continue
                rhs = mul(period(m)[a], period(n - m)[b])
                yield sh(a, b), rhs
                if (a == "1" or (a[0] == "0" and a[-1] == "1")) and b[0] == "0" and b[-1] == "1":
                    yield {pack(w): c for w, c in stuff(unpack(a), unpack(b)).items()}, rhs


@lru_cache(None)
def period(n):
    if n == 0:
        return {"": {(): Q(1)}}
    if n == 1:
        return {"0": {}, "1": {}}
    piv = {}
    for p, q in equations(n):
        v, u = dict(p), q.copy()
        for i, (e, f) in piv.items():
            if v.get(i):
                x = v[i]
                add(v, e, -x)
                add(u, f, -x)
        v, u = clean(v), clean(u)
        if not v:
            assert not u, u
            continue
        t = max(v, key=lambda k: abs(v[k]))
        m = Q(1) / v[t]
        v, u = {i: x * m for i, x in v.items()}, {i: x * m for i, x in u.items()}
        for a, b in piv.values():
            if a.get(t):
                x = a[t]
                add(a, v, -x)
                add(b, u, -x)
        piv[t] = v, u
    assert len(piv) == 2**n, (n, len(piv))
    for t, (a, b) in piv.items():
        assert clean(a) == {t: Q(1)}
    return {t: clean(b) for t, (a, b) in piv.items()}


if __name__ == "__main__":
    for n in range(1, 9):
        u = period(n)
        print(n, len(u), u["0" + "1" * (n - 1)])
