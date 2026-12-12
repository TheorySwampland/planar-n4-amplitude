"""Exact logarithmic residue projections on the ordered chambers."""

from reduce import load, R, accum
from functools import lru_cache
from itertools import combinations, permutations

P = [[0, 2, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1]]
U = [[2 - k for k in l] for l in P]
W = [[2 - a - b for a, b in zip(P[(i + 1) % 3], P[(i + 2) % 3])] for i in range(3)]


def resid(ids):
    def v(l):
        return int(not any(l[j] for j in ids))

    d = min(v(W[2]) + v(U[2]), v(P[0]) + v(P[1]))
    o = [v(P[i]) - v(U[i]) for i in range(3)]
    o += [d - v(U[(i + 1) % 3]) - v(U[(i + 2) % 3]) for i in range(3)]
    o += [v(U[i]) + v(W[i]) - d for i in range(3)]
    return tuple(o)


def face(ids):
    # 0=1-U, 1=U-V, 2=V. s=U/(1-U)>=t=V/(1-V).
    def v(*x):
        return int(not any(j in ids for j in x))

    return v(0) - v(1, 2), v(0, 1) - v(2), v(0), v(0, 1), v(0) + v(0, 1) - v(1)


class Log:
    def __init__(self, name):
        self.w, self.m, self.z = load(name)
        self.D = len(self.w) - 1
        self.form = face if name == "face" else resid
        self.n = 2 if name == "face" else 3

    @lru_cache(None)
    def Z(self, d, l):
        o = [{} for i in range(self.w[d])]
        for (i, k, j), x in self.m[d].items():
            if l[k]:
                o[i][j] = o[i].get(j, 0) + x * l[k]
        return [{k: x for k, x in r.items() if x} for r in o]

    def act(self, v, d, l):
        a = self.Z(d, l)
        out = {}
        for i, q in v.items():
            accum(out, a[i], q)
        return out

    def rows(self, order):
        z = [self.form(order[:i]) for i in range(1, len(order))]
        out = {}

        def rec(k, v, deg, p):
            out[p] = v
            if not deg:
                return
            for j in range(k, len(z)):
                r = self.act(v, deg, z[j])
                if r:
                    xp = list(p)
                    xp[j] += 1
                    rec(j, {i: x / xp[j] for i, x in r.items()}, deg - 1, tuple(xp))

        rec(0, {0: R(1)}, self.D, (0,) * len(z))
        return out

    def verify(self):
        assert self.z[0] == {(0, ()): R(1)} and not self.z[1]
        assert len(self.m[1]) == self.w[1]
        assert all(c == 1 and j == 0 for (i, l, j), c in self.m[1].items())
        pairs = set()
        for order in permutations(range(self.n + 1)):
            terms = [self.form(order[:i]) for i in range(1, len(order))]
            pairs.update(combinations(terms, 2))
        for x, y in sorted(pairs):
            for k in range(2, self.D + 1):
                x1, y1 = self.Z(k - 1, x), self.Z(k - 1, y)
                for u, v in zip(self.Z(k, x), self.Z(k, y)):
                    p = {}
                    for i, r in u.items():
                        accum(p, y1[i], r)
                    for i, r in v.items():
                        accum(p, x1[i], -r)
                    assert not p
        print("commuting residue pairs", len(pairs), flush=True)
