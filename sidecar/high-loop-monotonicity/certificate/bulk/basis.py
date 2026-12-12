"""Compress the four-loop triple cut and check its flatness over Q."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import math

from cut import build, validate

HERE = Path(__file__).resolve().parent
LETTERS = 'uvwabcdef'
SIZE = [1, 9, 26, 20, 6, 1]
DIGEST = 'dd3e599d596b40b880b2509044658846d1c24036d6e55da40d8f77a528ba401b'


def derivative(t, z):
    return {w[:-1]: q for w, q in t.items() if w and w[-1] == z}


def gauss(rows, d):
    """Select an exact basis. The powers of two only order the pivots."""
    if d <= 1:
        return {w: {w: Q(1)} for w in (LETTERS if d else [''])}
    scales = {i: 2**((d-i)//2) for i in range(d % 2, d+1, 2)}
    piv = {}
    while rows:
        _, i, w = max((abs(x)*scales[len(w)], i, w)
                      for i, v in enumerate(rows) for w, x in v.items())
        v = rows.pop(i)
        r = {k: x/v[w] for k, x in v.items()}
        for t in [*piv.values(), *rows]:
            if w not in t:
                continue
            a = t[w]
            for k, x in r.items():
                t[k] = t.get(k, 0) - a*x
                if not t[k]:
                    del t[k]
        piv[w] = r
        rows = [t for t in rows if t]
    return piv


def compute(t):
    basis = [{} for _ in range(6)]
    diff = [{} for _ in range(6)]
    basis[5] = {None: t}
    for d in range(5, 0, -1):
        parent = [derivative(v, z) for v in basis[d].values() for z in LETTERS]
        basis[d-1] = gauss([p.copy() for p in parent if p], d-1)
        for i, a in enumerate(parent):
            for j, (w, v) in enumerate(basis[d-1].items()):
                if w not in a:
                    continue
                x = a[w]
                diff[d][i//9, i % 9, j] = x
                for k, y in v.items():
                    a[k] = a.get(k, 0) - x*y
                    if not a[k]:
                        del a[k]
            assert not a, 'exact reconstruction failed'
    assert list(map(len, basis)) == SIZE
    print('sizes', SIZE, 'edges by letter', list(map(len, diff)))
    return basis, diff


def wedge_rows():
    """Integer span test for the coefficients of the 36 wedge products.

    After clearing the distinct divisors 1+a_i, 1-a_i*a_j, 1+a*b*c once
    each, each partial degree is at most four. Test a 5 x 5 x 5 grid.
    """
    span = {}
    for a in product(range(2, 7), repeat=3):
        tot = math.prod(a)
        h = Q(tot, 1+tot)
        t = []
        for i in range(3):
            w = [int(i == j)*(-1) for j in range(3)]
            w += [(Q(a[j], 1+a[j]) if i == j else 0) - h for j in range(3)]
            w += [(Q(tot//a[j], 1-tot//a[j]) if i != j else 0) + h for j in range(3)]
            n = math.lcm(*(q.denominator for q in w))
            t.append([int(x*n) for x in w])
        for x, y in combinations(t, 2):
            row = [x[i]*y[j] - x[j]*y[i] for i, j in combinations(range(9), 2)]
            for k, p in span.items():
                if row[k]:
                    row = [x*p[k] - y*row[k] for x, y in zip(row, p)]
                    g = math.gcd(*row)
                    if g > 1:
                        row = [j//g for j in row]
            if any(row):
                span[next(i for i, q in enumerate(row) if q)] = row
    return list(span.values())


def check_flat(diff):
    rows = wedge_rows()
    slots = {p: i for i, p in enumerate(combinations(range(9), 2))}
    for d in range(2, 6):
        prev = defaultdict(list)
        for (j, b, k), y in diff[d-1].items():
            prev[j].append((b, k, y))
        cc = defaultdict(lambda: defaultdict(Q))
        for (i, a, j), x in diff[d].items():
            for b, k, y in prev[j]:
                if a != b:
                    slot = slots[min(a, b), max(a, b)]
                    cc[i, k][slot] += (1 if a < b else -1)*x*y
        for v in cc.values():
            den = math.lcm(*(x.denominator for x in v.values()))
            g = {i: int(q*den) for i, q in v.items() if q}
            assert all(sum(row[i]*q for i, q in g.items()) == 0 for row in rows)
    print('flatness verified, wedge span rank', len(rows))


def encode(basis, diff):
    b = [sum(SIZE[:i]) for i in range(7)]
    data = [' '.join(map(str, b))]
    for d in range(1, 6):
        r = {}
        for (i, k, j), x in diff[d].items():
            r.setdefault((b[d]+i, b[d-1]+j), {})[k] = x
        data.append(str(len(r)))
        for (i, j), v in sorted(r.items()):
            den = math.lcm(*(x.denominator for x in v.values()))
            nums = [int(v.get(k, 0)*den) for k in range(9)]
            assert max(map(abs, nums+[den])) < 2**51
            data.append(' '.join(map(str, [i, j, den]+nums)))
    # Tangential origin, all logarithmic constants set to zero.
    for d in range(6):
        for p in basis[d].values():
            q = p.get('', Q(0))
            assert max(abs(q.numerator), q.denominator) < 2**51
            data.append(f'{q.numerator} {q.denominator}')
    return ('\n'.join(data)+'\n').encode('ascii')


if __name__ == '__main__':
    validate()
    basis, diff = compute(build(4))
    check_flat(diff)
    content = encode(basis, diff)
    assert hashlib.sha256(content).hexdigest() == DIGEST
    path = HERE/'system.txt'
    if path.exists():
        assert content == path.read_bytes()
    else:
        path.write_bytes(content)
    print(path.name, DIGEST)
