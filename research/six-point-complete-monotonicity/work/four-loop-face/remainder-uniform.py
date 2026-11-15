"""Exact finite positive-kernel source graph for every normal order.

This constructs no normal-index or bivariate coefficient scan.  The stored
sources are symbolic in the integer normal index j through strict finite
harmonic sums, using the physical E4 radial expression.
"""
from collections import defaultdict
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hpl-certificate"))
from common import interval

source_path = HERE / "radial.json"
physical = {
    w: sp.sympify(c, rational=True)
    for w, c in json.loads(source_path.read_text())["function"]["E4"].items()
    if "1" in w and "2" in w
}


def linear(items):
    result = defaultdict(lambda: sp.S.Zero)
    for coefficient, expression in items:
        for key, value in expression.items():
            result[key] += coefficient * value
    return {key: value for key, old in result.items()
            if (value := sp.expand(old)) != 0}


def top_integral(expression):
    result = defaultdict(lambda: sp.S.Zero)
    for (word, power, indices), coefficient in expression.items():
        sign = 1
        for cut in range(len(word) + 1):
            result[word[cut:], power + cut + 1, indices] += sign * coefficient
            if cut < len(word):
                sign *= 1 if word[cut] == "1" else -1
    return dict(result)


@lru_cache(None)
def top(word):
    if not word:
        return {}
    lower = top(word[1:])
    if word[0] in "01":
        return linear([(1 if word[0] == "0" else -1, top_integral(lower))])
    partial = defaultdict(lambda: sp.S.Zero)
    if "2" not in word[1:]:
        partial[word[1:], 0, ()] += 1
    for (hpl, power, indices), coefficient in lower.items():
        assert power >= 1
        partial[hpl, 0, (power,) + indices] += coefficient
    return linear([(1, top_integral(partial))])


def strip_one(expression):
    return {(word[1:], power, indices): coefficient
            for (word, power, indices), coefficient in expression.items()
            if word.startswith("1")}


def encode(expression):
    return [{"word": word, "power": power, "harmonic": list(indices),
             "coefficient": str(coefficient)}
            for (word, power, indices), coefficient in sorted(expression.items())]


states = defaultdict(dict)
for word, coefficient in physical.items():
    for length in range(len(word) + 1):
        states[word[:length]][word[length:]] = coefficient

principal = {}
for prefix in sorted(states, key=lambda p: (-len(p), p)):
    principal[prefix] = linear((coefficient, top(word))
                               for word, coefficient in states[prefix].items())

graph = {}
source_count = 0
for prefix in sorted(states, key=lambda p: (len(p), p)):
    sources = linear([(1, principal.get(prefix + "1", {})),
                      (-1, strip_one(principal[prefix]))])
    if sources:
        source_count += 1
    children = {letter: prefix + letter for letter in "012"
                if prefix + letter in states}
    graph[prefix] = {"child": children, "source": encode(sources)}

# A terminal zero-source branch has identically zero remainder.  Retain only
# ancestors of nonzero sources; all source-free branches disappear exactly.
active = set()
for prefix, row in graph.items():
    if row["source"]:
        active.update(prefix[:length] for length in range(len(prefix) + 1))
graph = {prefix: {"child": {letter: child for letter, child in row["child"].items()
                             if child in active}, "source": row["source"]}
         for prefix, row in graph.items() if prefix in active}
assert len(graph) == source_count == 42
assert max(map(len, graph)) == 4

# The deepest twenty sources keep exactly the same two-index zeta tail.
deepest = {}
for prefix, row in graph.items():
    if len(prefix) != 4:
        continue
    expression = {(r["word"], r["power"], tuple(r["harmonic"])):
                  sp.sympify(r["coefficient"]) for r in row["source"]}
    multiple = -expression["01", 1, ()]
    template = {("", 1, ()): 2 * sp.Symbol("z2") * multiple,
                ("", 1, (2,)): -multiple,
                ("01", 1, ()): -multiple}
    assert expression == template
    deepest[prefix] = str(multiple)
assert len(deepest) == 20

# The next layer is a five-atom span.  Each atom becomes coefficientwise
# nonnegative after V_j, although their physical multipliers are signed.
q = sp.Symbol("z2")
basis = [
    {("", 1, (1,)): 2*q, ("", 1, (1, 2)): -1,
     ("", 1, (2, 1)): -1, ("", 1, (3,)): -1, ("01", 1, (1,)): -1},
    {("1", 1, ()): 2*q, ("1", 1, (2,)): -1,
     ("101", 1, ()): -1, ("011", 1, ()): -2},
    {("", 2, ()): 2*q, ("", 2, (2,)): -1, ("01", 2, ()): -1},
    {("001", 1, ()): 1},
    {("011", 1, ()): 1},
]
next_layer = {}
for prefix, row in graph.items():
    if len(prefix) != 3:
        continue
    expression = {(r["word"], r["power"], tuple(r["harmonic"])):
                  sp.sympify(r["coefficient"]) for r in row["source"]}
    keys = sorted(set(expression).union(*(set(b) for b in basis)))
    matrix = sp.Matrix([[b.get(key, 0) for b in basis] for key in keys])
    vector = sp.Matrix([expression.get(key, 0) for key in keys])
    coefficients, parameters = matrix.gauss_jordan_solve(vector)
    assert not parameters.rows
    assert matrix * coefficients == vector
    next_layer[prefix] = [str(c) for c in coefficients]
assert len(next_layer) == 12


@lru_cache(None)
def second_harmonic(cutoff):
    return sum((sp.Rational(1, r*r) for r in range(1, cutoff + 1)), sp.S.Zero)


@lru_cache(None)
def deepest_coefficient(prefix, n, j):
    """Only the first homogeneous mixed layer of the grouped component."""
    if j < 1 or n < 0:
        return sp.S.Zero
    if not prefix:
        return (2*q-second_harmonic(j-1)-second_harmonic(n))/(j*(n+j))
    if prefix[0] == "0":
        return deepest_coefficient(prefix[1:], n, j)/(n+j)
    if prefix[0] == "1":
        return sum((deepest_coefficient(prefix[1:], m, j) for m in range(n)),
                   sp.S.Zero)/(n+j)
    return sum((deepest_coefficient(prefix[1:], n, k) for k in range(j)),
               sp.S.Zero)/(n+j)


grouped_initial = {}
for n, j in [(1, 3), (2, 2), (3, 1)]:
    value = sum((sp.sympify(c) * (deepest_coefficient(prefix, n, j)
                                + deepest_coefficient(prefix, j, n))/2
                 for prefix, c in deepest.items()), sp.S.Zero)
    grouped_initial[f"{n},{j}"] = str(sp.expand(value))
assert grouped_initial == {"1,3": "z2/128", "2,2": "-5*z2/384", "3,1": "z2/128"}


@lru_cache(None)
def harmonic(cutoff, indices):
    if not indices:
        return sp.S.One
    return sum((harmonic(m - 1, indices[1:]) / sp.Integer(m) ** indices[0]
                for m in range(1, cutoff + 1)), sp.S.Zero)


def root_source_at_one():
    """One exact component diagnostic, not an amplitude coefficient scan."""
    value = sp.S.Zero
    for row in graph[""]["source"]:
        if not row["word"]:
            value += sp.sympify(row["coefficient"]) * harmonic(0, tuple(row["harmonic"]))
    return sp.expand(value)


diagnostic = root_source_at_one()
lo, hi = interval(diagnostic)
result = {
    "definition": "B_p,j=M_j B_p0,j+W_j B_p1,j+M_j sum_(0<=k<j) B_p2,k+V_j C_p,j; C_p,j=A_p1,j-D_1 A_p,j; B_p,0=0",
    "source_term": "coefficient*j^(-power)*H_(j-1)(harmonic)*H_word(x), strict finite harmonic sums, j>=1",
    "scope": "Physical mixed E4; apply f(x)->f(x)-f(0) at the root and symmetrize x,y to obtain normal-family-remainder.json",
    "radial_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "raw_state_count": len(states),
    "state_count": len(graph),
    "nonzero_source_count": source_count,
    "source_term_count": sum(len(row["source"]) for row in graph.values()),
    "root_source_j1_x0": {"exact": str(diagnostic), "lower": str(lo), "upper": str(hi)},
    "deepest_source_multiple": deepest,
    "deepest_source_template": "(2*z2-H_(j-1)(2)-Li2(x))/j",
    "deepest_after_V_coefficient": "(2*z2-H_(j-1)(2)-H_n(2))/(j*(n+j)), n>=0,j>=1",
    "depth_three_basis": ["h*delta/j", "H_1(x)*delta/j", "delta/j^2",
                          "Li3(x)/j", "H_011(x)/j"],
    "depth_three_coefficient": next_layer,
    "deepest_symmetric_first_mixed_layer": grouped_initial,
    "state": graph,
}
(HERE / "remainder-uniform.json").write_text(json.dumps(result, indent=2) + "\n")
print({key: value for key, value in result.items() if key not in ("state", "source_term", "definition", "scope")})
