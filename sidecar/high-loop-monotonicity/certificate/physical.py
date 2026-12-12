"""Match the local noncosmic tables, including all corner periods, to 1609.00669."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import argparse
import ast
import hashlib
import json
import re

from residue import HERE, INPUT, STEIN, Tables, read, parse, amplitude

def nonzero(d):
    return {i: x for i, x in d.items() if x}


def mul(u, v):
    w = defaultdict(Q)
    for i, x in u.items():
        for j, y in v.items():
            w[tuple(sorted(i+j))] += x*y
    return nonzero(w)


def addto(u, v, a=1):
    for i, x in v.items():
        u[i] = u.get(i, 0) + a*x


@lru_cache(None)
def polynomial(s):
    """Only integer literals and polynomials in the enumerated indeterminates."""
    s = ''.join(s.split()).replace('^', '**')
    s = re.sub(r'g\[(\d+)\]', r'g\1', s)
    s = re.sub(r'Z\[(\d+)(?:,(\d+))?\]', r'z\1\2', s)

    def convert(node):
        if isinstance(node, ast.Constant):
            assert type(node.value) is int
            return {(): Q(node.value)} if node.value else {}
        if isinstance(node, ast.Name):
            assert re.fullmatch(r'g[1-9][0-9]*|z(?:[2357]|53|73)', node.id)
            return {(node.id,): Q(1)}
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return {i: -x for i, x in convert(node.operand).items()}
        assert isinstance(node, ast.BinOp)
        v, w = convert(node.left), convert(node.right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            addto(v, w, 1 if isinstance(node.op, ast.Add) else -1)
            return nonzero(v)
        if isinstance(node.op, ast.Mult):
            return mul(v, w)
        assert set(w) == {()} and w[()] > 0 and w[()].denominator == 1
        if isinstance(node.op, ast.Div):
            return {i: x/w[()] for i, x in v.items()}
        assert isinstance(node.op, ast.Pow) and w[()] <= 5
        a = {(): Q(1)}
        for _ in range(int(w[()])):
            a = mul(a, v)
        return a
    return convert(ast.parse(s, mode='eval').body)


def relative(loop):
    return {4: 'four-loop-scan', 5: 'five-loop-scan'}[loop]+'/system-exact.json'


def local(loop):
    portable = HERE/'work'/relative(loop)
    data = portable.read_bytes()
    assert hashlib.sha256(data).hexdigest() == PORTABLE_DIGEST[loop]
    return json.loads(data)


# Exact data only. A certificate must not depend on the unused numeric strings
# in the original local Wolfram serialization.
PORTABLE_DIGEST = {
    4: '29665b63776adb07cd20d7250151227ca91d9698e21e42f1a0c3a6d92274ceb6',
    5: 'a13c8015ec7ab65995295f49ade3006fb06828974b2d4dffecbad26740c1f0e3',
}


def exact_row(p):
    labels = ('z2', 'z3', 'z5', 'z7', 'z53', 'z73')
    z = {name: 'Z['+', '.join(name[1:])+']' for name in labels}
    seq = sorted(p, key=lambda t: tuple(t.count(x) for x in reversed(labels)))
    terms = []
    for key in seq:
        value = p[key]
        terms.append(str(value)+''.join('*'+z[t] for t in key))
    out = ' + '.join(terms).replace(' + -', ' - ') or '0'
    assert polynomial(out) == p
    return out


def extract(loop):
    """Recover all exact fields used by the proofs from the public .m file."""
    m = Tables(read(STEIN, HERE/'work'))
    labels = [p+x for p in ('', '1-', 'y') for x in 'uvw']
    edges = {name: [] for name in labels}
    dim, off, b = [1], [0], []
    for k in range(1, 2*loop+1):
        off.append(off[-1]+dim[-1])
        current = 0
        for label in labels:
            slot = 'MG'+label.replace('1-', 'om')
            row = defaultdict(Q)
            for n, d, i, j in parse(m[f'{slot}[{k}]'], k-1):
                if not n:
                    continue
                assert i >= 1 and 1 <= j <= dim[k-1]
                current = max(current, i)
                row[j, i] += Q(n, d)
            for (j, i), q in sorted(nonzero(row).items()):
                edges[label].append([off[k]+i-1, off[k-1]+j-1, str(q)])
        assert current
        dim.append(current)
    for k, n in enumerate(dim):
        p = [{} for _ in range(n)]
        for word, q in polynomial(m[f'G111[{k}]']).items():
            assert word[0].startswith('g') and all(v.startswith('z') for v in word[1:])
            i = int(word[0][1:])
            assert 1 <= i <= n
            p[i-1][word[1:]] = q
        b.extend({'weight': k, 'index': i+1, 'exact': exact_row(v)} for i, v in enumerate(p))
    amp = {}
    for k in range(1, loop+1):
        a = m.row(f'euvw[{k}]', 2*k)
        amp[str(k)] = [[off[2*k]+i-1, str(q/2**k)] for i, q in sorted(a.items())]
    return dict(dimension=dim, offset=off, matrix=edges, boundary=b, amplitude=amp)


def restore(loop, write):
    obj = extract(loop)
    data = json.dumps(obj, separators=(',', ':')).encode('ascii')+b'\n'
    digest = hashlib.sha256(data).hexdigest()
    print('public exact fields', loop, digest, flush=True)
    assert digest == PORTABLE_DIGEST[loop]
    if write:
        dst = HERE/'work'/relative(loop)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            assert dst.read_bytes() == data
        else:
            with dst.open('xb') as f:
                f.write(data)


def match(loop):
    system = local(loop)
    off, dim = system['offset'], system['dimension']
    assert off == [sum(dim[:k]) for k in range(2*loop+1)]
    assert sum(dim) == len(system['boundary'])
    m = Tables(read(STEIN, INPUT))
    count = 0
    assert set(system['matrix']) == {p+x for x in 'uvw' for p in ('', '1-', 'y')}
    for letter, edges in system['matrix'].items():
        tag = 'MG'+letter.replace('1-', 'om')
        coeff = defaultdict(Q)
        for k in range(1, 2*loop+1):
            for n, d, i, j in parse(m[f'{tag}[{k}]'], k-1):
                if not n:
                    continue
                assert 1 <= i <= dim[k] and 1 <= j <= dim[k-1]
                coeff[off[k]+i-1, off[k-1]+j-1] += Q(n, d)
        z = {(i, j): Q(x) for i, j, x in edges}
        assert len(z) == len(edges) and z == nonzero(coeff)
        count += len(z)

    for k, n in enumerate(dim):
        total = {}
        for i in range(1, n+1):
            row = system['boundary'][off[k]+i-1]
            assert row['weight'] == k and row['index'] == i
            addto(total, mul({(f'g{i}',): Q(1)}, polynomial(row['exact'])))
        assert nonzero(total) == polynomial(m[f'G111[{k}]'])
    for k in range(1, loop+1):
        z = {i-off[2*k]+1: Q(x)*(-1)**k for i, x in system['amplitude'][str(k)]}
        assert z == amplitude(m, k, True, None)
    print('matched', loop, 'entries', count, 'corner states', sum(dim), 'MHV rows', loop)
    return system


def boundary(system, loop):
    out = {}
    for i, a in system['amplitude'][str(loop)]:
        addto(out, polynomial(system['boundary'][i]['exact']), Q(a)*(-1)**loop)
    return nonzero(out)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--extract', action='store_true', help='write the two exact-only tables under work/')
    args = p.parse_args()
    for n in (4, 5):
        if args.extract:
            restore(n, args.extract)
            continue
        sys = match(n)
        print('signed value at 111', boundary(sys, n))
