"""Boundary reuse and an exact finite lower polynomial for the four-loop amplitude."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
import hashlib
import json
import math
import re

from physical import INPUT, polynomial, local, boundary

SHA = {
    'four-loop-line/certificate.json': 'c5422e4cbeb1dc5ad74def05ef9ccc0a29169f87487785fb71363f17cc4ca30e',
    'four-loop-line/hpl.json': '251e7e061f41f2d64eb5caa198691fbb203fac1f6d912cf319dd85e26c91c8f6',
    'four-loop-face/first-normal-coefficient.json': 'ae7d045b9f76dc0e568dac5b80d5465da157546476e512c7f309af5c3f19a58e',
    'four-loop-face/normal-family.json': '307deb7d768695a85f973fb3255cae360c1aea01a67f0c8aa8852e7000aff2f5',
    'four-loop-bulk-line/hpl.json': '33ff9a3650af0295f0f3322acd900c13e028feb10c1c822b2b777d9837875cbd',
    'four-loop-face/certificate-engine/certificate-coefficient.jsonl':
        '1bec1bedfebf7e05569be0aa2cb2898db53af0244b6315af4e89d7ee8ba9fcd8',
}


def source(name):
    data = (INPUT/name).read_bytes()
    assert hashlib.sha256(data).hexdigest() == SHA[name]
    return data.splitlines() if name.endswith('.jsonl') else json.loads(data)


def coverage():
    """Recheck the pair set and the printed Arb intervals from the local proof."""
    stops = [(3, 2436), (5, 2150), (6, 1898), (7, 1675), (11, 1304), (15, 897),
             (23, 699), (31, 481), (47, 424), (63, 258), (89, 228)]
    todo = {(i, j) for j in range(3, 90) for i in range(j, next(k for h, k in stops if j <= h))}
    assert len(todo) == 41391
    for line in source('four-loop-face/certificate-engine/certificate-coefficient.jsonl'):
        r = json.loads(line)
        todo.remove((r['i'], r['j']))
        m = re.fullmatch(r'\[(\S+) \+/- (\S+)\]', r['ball'])
        assert m and Q(m[1]) - Q(m[2]) > Q('0.07216')
    assert not todo
    print('41391 distinct normal pairs, printed lower endpoints > 0.07216')


Z = {
    'z2': (Q('1.64493'), Q('1.64494')),
    'z3': (Q('1.20205'), Q('1.20206')),
    'z5': (Q('1.03692'), Q('1.03693')),
    'z53': (Q(0), Q(2)),
}


def zeta_check():
    n = 1000
    for k in (2, 3, 5):
        a, b = Z['z'+str(k)]
        s = sum(Q(1, j**k) for j in range(1, n+1))
        assert a < s + Q(1, (k-1)*(n+1)**(k-1))
        assert b > s + Q(1, (k-1)*n**(k-1))
    assert Z['z3'][1]*Z['z5'][1] < 2


def lower(s):
    return sum(q*math.prod(Z[name][int(q < 0)] for name in names)
               for names, q in polynomial(s).items())


@lru_cache(None)
def hpl(word, n):
    if not word:
        return Q(n == 0)
    assert word[-1] == '1' and word[0] in '01'
    if n <= 0:
        return Q(0)
    if word[0] == '0':
        return hpl(word[1:], n)/n
    return sum(hpl(word[1:], i) for i in range(n))/n


def inputs():
    c0 = source('four-loop-line/hpl.json')['boundary']
    assert polynomial(c0) == boundary(local(4), 4)
    line = source('four-loop-line/certificate.json')
    assert line['negative_degree'] == list(range(2, 9))
    c = [lower(c0)]+[lower(line['exact_low_degree'][str(n)]) for n in range(1, 9)]
    face = source('four-loop-face/first-normal-coefficient.json')
    d = {p['n']: lower(p['coefficient']) for p in face['result']}
    g2 = source('four-loop-face/normal-family.json')['normal']['2']
    e = [(int(k), s, lower(v)) for k, t in g2.items() for s, v in t.items()]
    bulk = source('four-loop-bulk-line/hpl.json')['expression']
    a = [(p['power'], p['word'], lower(p['coefficient'])) for p in bulk]

    def coeff(rows, n):
        return sum(x*hpl(s, n+2-k) for k, s, x in rows)

    tab = {(0, 0, 0): c[0], (1, 1, 0): d[1]}
    tab.update({(n, 0, 0): c[n] for n in range(1, 9)})
    tab.update({(n, 1, 0): d[n] for n in range(2, 9)})
    tab.update({(n, 2, 0): coeff(e, n) for n in range(2, 9)})
    tab.update({(n, 1, 1): coeff(a, n) for n in range(1, 9)})
    vals = {k: int(q*10000//1) for k, q in tab.items()}
    assert len(vals) == 32
    assert all(vals[n, 1, 0]+9*vals[n, 0, 0] > 0 for n in range(2, 9))
    for j, k, first in [(0, 0, 0), (1, 0, 1), (2, 0, 2), (1, 1, 1)]:
        print(j, k, [vals[n, j, k] for n in range(first, 9)])
    return vals


def triangle(tab, t):
    """Homogenize to total degree ten and compare all 66 coefficients."""
    q, degree = 18, 10
    r = q*t
    assert r.denominator == 1
    r = r.numerator
    assert r % 6 == 0 and q < r <= 2*q
    v = [(q, r-q, 0), (q, (r-q)//2, (r-q)//2), (r//3,)*3, (r//2, r//2, 0)]
    for l in ([1, 3] if r < 2*q else [1]):
        linear = list(zip(v[0], v[l], v[2])) + [(q, q, q)]

        @lru_cache(None)
        def coeff(k):
            if not any(k):
                return {(0, 0): 1}
            j = next(m for m, n in enumerate(k) if n)
            other = tuple(n-int(m == j) for m, n in enumerate(k))
            w = defaultdict(int)
            for (a, b), n in coeff(other).items():
                w[a+1, b] += n*linear[j][0]
                w[a, b+1] += n*linear[j][1]
                w[a, b] += n*linear[j][2]
            return dict(w)

        vals = defaultdict(int)
        for exp, val in tab.items():
            for p in set(permutations(exp)):
                assert sum(p) <= degree
                for ij, n in coeff(p+(degree-sum(p),)).items():
                    vals[ij] += val*n
        norm = coeff((0, 0, 0, degree))
        assert len(norm) == 66
        lo, where = min((Q(vals[ij], 10000*s), ij) for ij, s in norm.items())
        assert lo > (82 if t == 2 else 1)
        print('t', t, 'triangle', l, 'min', lo, 'at', where)


if __name__ == '__main__':
    coverage()
    zeta_check()
    tab = inputs()
    triangle(tab, Q(5, 3))
    triangle(tab, Q(2))
