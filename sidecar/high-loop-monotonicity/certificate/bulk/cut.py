"""Triple discontinuities from the Steinmann ancillary file, with rational arithmetic.

In each word the rightmost letter differentiates first. For a word of
length k at loop L, the suppressed factor is zeta(2)**((2*L-3-k)//2).
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from residue import Tables, amplitude, read, STEIN, parse

tb = Tables(read(STEIN, Path(__file__).parent))
X, A, D, M = 'uvw', 'abc', 'def', 'ijk'


def mat(level):
    m = defaultdict(lambda: defaultdict(list))
    for label in X + D + M:
        name = X[D.index(label)] if label in D else X[M.index(label)] if label in M else label
        op = ('om' if label in D else 'y' if label in M else '') + name
        for n, d, r, c in parse(tb[f'MG{op}[{level}]'], level-1):
            if n:
                m[label][r].append((c, Q(n, d)))
    return m


ms = {l: mat(l) for l in range(1, 9)}
top = {l: amplitude(tb, l, True, None) for l in range(1, 5)}


def add(r, a, s):
    for k, x in s.items():
        if x:
            r[k] = r.get(k, 0) + a*x


def comp(d):
    return {i: x for i, x in d.items() if x}


def pull(level, row, op):
    out = defaultdict(Q)
    for label, x in op.items():
        m = ms[level][label]
        for i, c in row.items():
            for j, b in m.get(i, []):
                out[j] += c*b*x
    return comp(out)


def raise_row(level, col, op):
    out = defaultdict(Q)
    for label, x in op.items():
        for i, r in ms[level][label].items():
            for j, b in r:
                if j in col:
                    out[i] += x*b*col[j]
    return comp(out)


origin = {a: {a: -1, M[i]: -1} for i, a in enumerate(X)}


def project(values, word, alphabet=origin, base=0):
    for level, label in enumerate(word, start=base+1):
        values = raise_row(level, values, alphabet[label])
    return values


def alphabet(basis='origin'):
    """Original letters (u,1-u,y) or the real forms (ell,A,E) in (7.4)."""
    if basis == 'old':
        return {x: {x: 1} for x in X + D + M}
    y = dict(origin)
    for i in range(3):
        y[A[i]] = {X[(i+1) % 3]: 1, X[(i+2) % 3]: 1, D[i]: 1}
        y[D[i]] = {l[j]: 1 for j in range(3) if j != i for l in (X, D)}
    return y


def dot(a, b):
    return sum(a[i]*b[i] for i in a.keys() & b.keys())


@lru_cache(None)
def cutseed(d):
    """Triple sine formula, for odd d <= 7. At d=7 only the
    projections onto the nine four-loop last letters are needed."""
    c0 = {1: Q(1)}
    c2 = dict(enumerate(map(Q, (2, -1, 2, -1, 2, -1)), 1))
    c4 = {1: Q(1, 4)}
    for r in [0, 7, 14]:
        c4[r+3], c4[r+6], c4[r+8] = -9, Q(19, 4), Q(-7, 4)
    for r in [23, 24, 25]:
        c4[r] = Q(21, 2)
    c4 = {i: v*Q(2, 5) for i, v in c4.items()}
    constants = {0: c0, 2: c2, 4: c4}
    out = defaultdict(Q)
    for i, j, k in product(range(3), repeat=3):
        base = d - 3 - 2*(i+j+k)
        if base not in constants:
            continue
        factor = math.prod(Q((-6)**a, math.factorial(2*a+1)) for a in (i, j, k))
        word = 'u'*(2*i+1) + 'v'*(2*j+1) + 'w'*(2*k+1)
        add(out, factor, project(constants[base], word, origin, base))
    return comp(out)


def tensor2(loop, base, seed, alph):
    """Contract the two halves of each word at the middle weight."""
    left = {'': seed}
    right = {'': top[loop]}
    split = (base + 2*loop)//2
    for i in range(base+1, split+1):
        left = {k+a: r for k, j in left.items() for a, c in alph.items()
                if (r := raise_row(i, j, c))}
    for i in range(2*loop, split, -1):
        right = {a+k: r for k, j in right.items() for a, c in alph.items()
                 if (r := pull(i, j, c))}
    return {k+h: x for k, j in left.items() for h, l in right.items() if (x := dot(j, l))}


def validate():
    """All the rational projections of the four-loop cut construction."""
    def unit(*indices):
        return dict.fromkeys(indices, Q(1))

    def S(b, pattern, c):
        col = {}
        for p, q, r in set(permutations(pattern)):
            add(col, 1, project(c, 'u'*p+'v'*q+'w'*r, base=b))
        return comp(col)

    def check(col, x, y):
        expect = dict(zip('uvwdefijk', [x]*3+[-x]*3+[y]*3))
        assert tensor2(4, 7, col, alphabet('old')) == comp(expect)

    assert cutseed(3) == {1:-1, 5:-1, 9:-1, 13:1}
    assert cutseed(5) == {4:1, 16:1, 28:1, 49:-4, 50:-4, 51:-4}
    for j in (3, 7, 11):
        col = S(3, (1,1,1), unit(j))
        assert not dot(top[3], col)
        assert not tensor2(4, 6, col, alphabet('old'))

    for j in (4,5,7,11,12,14,18,19,21,26,27):
        check(S(4, (1,1,1), unit(j)), 0, 0)
    for indices, x, y in [
        ((1,), 26, -26), ((2,9,16), Q(15,16), Q(-3,4)),
        ((3,10,17), Q(1,2), Q(-1,2)), ((6,13,20), Q(1,2), Q(1,16)),
        ((8,15,22), Q(-1,2), Q(13,8)), ((23,24,25), 0, Q(-9,32))]:
        check(S(4, (1,1,1), unit(*indices)), x, y)
    c2 = dict(enumerate((2,-1,2,-1,2,-1), 1))
    check(S(2, (3,1,1), c2), Q(33,8), Q(-75,16))
    check(S(0, (3,3,1), unit(1)), Q(29,16), Q(-29,16))
    check(S(0, (5,1,1), unit(1)), Q(45,16), Q(-45,16))
    check(cutseed(7), Q(101,160), Q(-31,32))


def build(loop):
    t = {}
    for d in range(3, 2*loop+1, 2):
        v = tensor2(loop, d, cutseed(d), alphabet())
        print('loop', loop, 'seed', d, 'terms', len(v))
        t.update(v)
    for p in permutations(range(3)):
        tr = str.maketrans(X+A+D, ''.join(l[j] for l in (X, A, D) for j in p))
        assert {w.translate(tr): v for w, v in t.items()} == t
    assert all(w[-1] not in D for w in t)
    return t


if __name__ == '__main__':
    validate()
    assert build(2) == dict.fromkeys(A, Q(1, 4))
    assert len(build(3)) == 252
    assert len(build(4)) == 18762
