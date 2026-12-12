"""Exact pure and first-normal Taylor functions from the authors' matrices."""

from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import json
import sys
from gmpy2 import mpq as R

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from physical import local, polynomial

A = [{'1-u': 1, '1-v': 1, 'yu': 1, 'yv': -1},
     {'u': -1, 'yu': 1}, {'v': -1, 'yv': -1}]


def add(o, x, r=1):
    for i, a in x.items():
        y = o.get(i, 0) + a*r
        if y:
            o[i] = y
        else:
            o.pop(i, None)


def matrix(g, op, n):
    out = [{} for _ in range(n)]
    for name, factor in op.items():
        for i, j, v in g['matrix'][name]:
            if i < n:
                add(out[i], {j: R(v)*factor})
    return out


@lru_cache(None)
def primitive(w):
    """Integral from zero of H_w(t) dt."""
    if not w:
        return {(1, ''): 1}
    y = {(1, w): 1}
    if w[0] == '0':
        add(y, primitive(w[1:]), -1)
    else:
        y[0, w] = -1
        add(y, primitive(w[1:]))
    return y


def compute(loop=5):
    g = local(loop)
    n = g['offset'][2*loop] + g['dimension'][2*loop]
    m = [matrix(g, op, n) for op in A]
    extra = matrix(g, {'1-w': 1, 'yu': -1, 'yv': 1}, n)
    line, first = [], []
    for i in range(n):
        for data in [line, first]:
            test = {}
            for j, a in extra[i].items():
                add(test, data[j], a)
            assert not test
        v = {(0, '', z): R(x.numerator, x.denominator)
             for z, x in polynomial(g['boundary'][i]['exact']).items()}
        d = {}
        for l in range(3):
            for source, output in ((line, v), (first, d)):
                if l == 2 and output is v:
                    continue
                r = {}
                for j, f in m[l][i].items():
                    add(r, line[j] if l == 2 else source[j], f)
                for (p, w, z), f in r.items():
                    assert w or p or l
                    if l == 2 or p:
                        assert p == 0 if l == 2 else p == 1
                        for (a, b), h in primitive(w).items():
                            add(output, {(a, b, z): f*h*(-1 if l == 1 else 1)})
                        if l == 1:
                            add(output, {(0, '1'+w, z): f})
                    else:
                        add(output, {(0, str(l)+w, z): f})
        line.append(v)
        first.append(d)
    r, s = {}, {}
    for j, x in g['amplitude'][str(loop)]:
        add(r, line[j], R(x)*(-1)**loop)
        add(s, first[j], R(x)*(-1)**loop)
    return r, s


def save():
    r, s = compute()
    assert all(p == 0 and (not w or w[-1] == '1') for p, w, z in r)
    assert all((p or w) and (not w or w[-1] == '1') for p, w, z in s)
    print(len(r), len(s))
    d = [[[p, w, z, str(x)] for (p, w, z), x in sorted(y.items())] for y in (r, s)]
    (HERE/'line.json').write_text(json.dumps(d, separators=(',', ':'))+'\n')


if __name__ == '__main__':
    save()
