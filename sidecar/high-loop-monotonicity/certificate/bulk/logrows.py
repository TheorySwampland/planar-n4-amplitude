"""Exact outer logarithm projections for the 24 projective charts."""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import itertools

HERE = Path(__file__).resolve().parent
DIGEST = 'b6f8962acd86420563f1d10499d2c8d80a76a7a78b78ff5eb7fbcb6f82fad10d'
P = [[0, 2, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1]]
U = [[2-k for k in l] for l in P]
R = [[2-a-b for a, b in zip(P[(i+1) % 3], P[(i+2) % 3])] for i in range(3)]


def resid(ids):
    def v(l):
        return int(not any(l[j] for j in ids))
    d = min(v(R[2]) + v(U[2]), v(P[0]) + v(P[1]))
    o = [v(P[i])-v(U[i]) for i in range(3)]
    o += [d-v(U[(i+1) % 3])-v(U[(i+2) % 3]) for i in range(3)]
    o += [v(U[i])+v(R[i])-d for i in range(3)]
    return tuple(o)


def make():
    data = list(map(int, (HERE/'system.txt').read_text().split()))
    b, idx = data[:7], 7
    assert b == [0, 1, 10, 36, 56, 62, 63]
    edges = []
    for _ in range(5):
        n = data[idx]
        idx += 1
        edges.append([data[j:j+12] for j in range(idx, idx+12*n, 12)])
        idx += 12*n
    assert idx + 2*b[-1] == len(data)
    assert data[idx:idx+20] == [1, 1] + [0, 1]*9
    assert edges[0] == [[i+1, 0, 1, *(int(i == j) for j in range(9))] for i in range(9)]
    for k, level in enumerate(edges, 1):
        assert len({(r[0], r[1]) for r in level}) == len(level)
        assert all(b[k] <= r[0] < b[k+1] and b[k-1] <= r[1] < b[k] for r in level)
        assert b[k]-b[k-1] <= 26

    def apply(v, d, l):
        r = defaultdict(Q)
        for i, j, den, *op in edges[d-1]:
            if i in v:
                r[j] += v[i]*Q(sum(x*y for x, y in zip(l, op)), den)
        return {i: c for i, c in r.items() if c}

    result = []
    for order in itertools.permutations(range(4)):
        z = [resid(order[:j]) for j in (1, 2, 3)]
        rows = []
        for p in itertools.product(range(6), repeat=3):
            if sum(p) > 5:
                continue
            v = {62: Q(1)}
            d = 5
            for n, u in zip(p, z):
                for j in range(1, n+1):
                    v = {i: w/j for i, w in apply(v, d, u).items()}
                    d -= 1
            if not v:
                continue
            mb = sum(1 << i for i, t in enumerate(p) if t)
            # At weight one the basis is exactly ell_i, A_i, E_i.
            drop = 0
            if d == 1 and set(v) <= {4, 5, 6} and min(v.values()) > 0:
                drop = sum(1 << k for k, l in enumerate(z) if not apply(v, d, l))
            row = [*p, mb, drop, len(v)]
            for i, c in sorted(v.items()):
                assert abs(c.numerator) < 2**51 and c.denominator < 2**51
                row += [i, c.numerator, c.denominator]
            rows.append(row)
        result.append("".join(map(str, order))+" "+str(len(rows)))
        result.extend(" ".join(map(str, r)) for r in rows)
    return ('\n'.join(result)+'\n').encode('ascii')


if __name__ == '__main__':
    content = make()
    assert hashlib.sha256(content).hexdigest() == DIGEST
    path = HERE/'log.txt'
    if path.exists():
        assert content == path.read_bytes()
    else:
        path.write_bytes(content)
    print(path.name, DIGEST)
