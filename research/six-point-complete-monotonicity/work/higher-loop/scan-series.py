"""Explore Taylor coefficients of the published double-small-ratio data."""
import ast
import argparse
import functools
import json
import re
from pathlib import Path

import mpmath as mp

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--max-power', type=int, default=400)
parser.add_argument('--precision', type=int, default=80)
args = parser.parse_args()
mp.mp.dps = args.precision
N = args.max_power
base = Path(__file__).resolve().parent
source = (base / '1611.08325v2/eTilde_u_HPL_expressions.dat').read_text()
matches = list(re.finditer(r'eTilde\[u\]\[(\d+), (\d+), (\d+)\] =', source))


def add(a, b):
    out = a.copy()
    for k, v in b.items():
        out[k] = out.get(k, mp.mpf(0)) + v
    return out


def mul(a, b):
    out = {}
    for k, v in a.items():
        for l, w in b.items():
            assert not k or not l
            t = k or l
            out[t] = out.get(t, mp.mpf(0)) + v * w
    return out


def evaluate(node):
    if isinstance(node, ast.Expression):
        return evaluate(node.body)
    if isinstance(node, ast.Constant):
        return {'': mp.mpf(node.value)}
    if isinstance(node, ast.Name):
        if node.id.startswith('h'):
            return {node.id[1:]: mp.mpf(1)}
        if node.id.startswith('z'):
            return {'': mp.zeta(int(node.id[1:]))}
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return {k: -v for k, v in evaluate(node.operand).items()}
    if isinstance(node, ast.BinOp):
        a, b = evaluate(node.left), evaluate(node.right)
        if isinstance(node.op, ast.Add):
            return add(a, b)
        if isinstance(node.op, ast.Sub):
            return add(a, {k: -v for k, v in b.items()})
        if isinstance(node.op, ast.Mult):
            return mul(a, b)
        if isinstance(node.op, ast.Div):
            assert set(b) == {''}
            return {k: v / b[''] for k, v in a.items()}
        if isinstance(node.op, ast.Pow):
            assert set(a) == set(b) == {''}
            return {'': a[''] ** b['']}
    raise ValueError(ast.dump(node))


@functools.lru_cache(None)
def hpl_coeff(word):
    if not word:
        return [mp.mpf(1)] + [mp.mpf(0)] * N
    prev = hpl_coeff(word[1:])
    out = [mp.mpf(0)] * (N + 1)
    if word[0] == '0':
        assert prev[0] == 0
        for n in range(1, N + 1):
            out[n] = prev[n] / n
    else:
        running = mp.mpf(0)
        for n in range(1, N + 1):
            running += prev[n - 1]
            out[n] = running / n
    return out


results = []
for i, match in enumerate(matches):
    end = matches[i + 1].start() if i + 1 < len(matches) else source.index('eTilde[u][L_')
    expr = re.sub(r'\s+', ' ', source[match.end():end]).strip().replace('^', '**')
    expr = re.sub(r'HPL\[\{([01, ]+)\}, 1 - u\]', lambda m: 'h' + re.sub('[, ]', '', m[1]), expr)
    expr = re.sub(r'Zeta\[(\d+)\]', r'z\1', expr)
    terms = evaluate(ast.parse(expr, mode='eval'))
    coeff = [mp.mpf(0)] * (N + 1)
    for word, weight in terms.items():
        for n, c in enumerate(hpl_coeff(word)):
            coeff[n] += weight * c
    bad = [(n, mp.nstr(c, 25)) for n, c in enumerate(coeff) if c < -mp.mpf('1e-65')]
    nonzero = [(n, c) for n, c in enumerate(coeff) if abs(c) > mp.mpf('1e-65')]
    row = {'label': list(map(int, match.groups())), 'terms': len(terms), 'negative_terms': sum(c < 0 for c in terms.values()), 'negative_coefficients': bad}
    if nonzero:
        n, c = min(nonzero, key=lambda t: t[1])
        row.update(minimum_coefficient_index=n, minimum_coefficient=mp.nstr(c, 25))
    results.append(row)
    print(row, flush=True)
(base / 'series-scan.json').write_text(json.dumps({'precision': mp.mp.dps, 'max_power': N, 'results': results}, indent=2) + '\n')
