"""Exact HPL restriction to (u,1,1), obtained from the coproduct system.

Run with uv run --with sympy <this-file>. The input system is extracted from
the unchanged author ancillary by ../three-loop-scan/extract.wl.
"""

from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import re

import sympy as sp


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "three-loop-scan/system.json"
ZETA = {k: sp.Symbol(f"z{k}") for k in range(2, 7)}
EVEN = {ZETA[4]: sp.Rational(2, 5)*ZETA[2]**2,
        ZETA[6]: sp.Rational(8, 35)*ZETA[2]**3}


def parse(expression):
    expression = re.sub(r"Z\[(\d+)\]", r"z\1", expression).replace("^", "**")
    return sp.expand(sp.sympify(expression).subs(EVEN))


def clean(expression):
    return {word: value for word, coefficient in expression.items()
            if (value := sp.expand(coefficient)) != 0}


def linear(terms):
    result = defaultdict(lambda: sp.S.Zero)
    for coefficient, expression in terms:
        for word, value in expression.items():
            result[word] += coefficient*value
    return clean(result)


@lru_cache(None)
def shuffle(a, b):
    if not a:
        return {b: 1}
    if not b:
        return {a: 1}
    result = defaultdict(int)
    for word, count in shuffle(a[1:], b).items():
        result[a[0] + word] += count
    for word, count in shuffle(a, b[1:]).items():
        result[b[0] + word] += count
    return dict(result)


def product(a, b):
    result = defaultdict(lambda: sp.S.Zero)
    for left, ca in a.items():
        for right, cb in b.items():
            for word, multiplicity in shuffle(left, right).items():
                result[word] += ca*cb*multiplicity
    return clean(result)


def derive():
    system = json.loads(SOURCE.read_text())
    size = len(system["boundary"])
    a_matrix = [defaultdict(lambda: sp.S.Zero) for _ in range(size)]
    b_matrix = [defaultdict(lambda: sp.S.Zero) for _ in range(size)]
    for letter, factor in {"1-u": 1, "yu": 2, "yv": -1, "yw": -1}.items():
        for row, column, value in system["matrix"][letter]:
            a_matrix[row][column] += factor*sp.Rational(value)
    for letter, factor in {"u": -1, "yu": 1}.items():
        for row, column, value in system["matrix"][letter]:
            b_matrix[row][column] += factor*sp.Rational(value)
    basis = []
    for row, boundary in enumerate(system["boundary"]):
        a = linear((value, basis[column]) for column, value in a_matrix[row].items())
        b = linear((value, basis[column]) for column, value in b_matrix[row].items())
        assert a.get("", 0) == 0, (row, "unexpected log(1-u)", a.get(""))
        expression = {"": parse(boundary["exact"])}
        expression = linear([(1, expression), (1, {"0"+w: c for w, c in a.items()}),
                             (1, {"1"+w: c for w, c in b.items()})])
        basis.append(expression)
    amplitude = {
        int(loop): linear((sp.Rational(coefficient), basis[row])
                          for row, coefficient in values)
        for loop, values in system["amplitude"].items()
    }
    log2 = linear([(1, amplitude[2]), (-sp.Rational(1, 2), product(amplitude[1], amplitude[1]))])
    log3 = linear([(-1, amplitude[3]), (1, product(amplitude[1], amplitude[2])),
                   (-sp.Rational(1, 3), product(product(amplitude[1], amplitude[1]), amplitude[1]))])
    result = {
        "variable": "z=1-u, with v=w=1; empty HPL word is constant 1",
        "coupling": "a=gYM^2 Nc/(8 pi^2)",
        "recurrence": "d_z G=A/z+B/(1-z); A=G^(1-u)+2G^yu-G^yv-G^yw; B=-G^u+G^yu",
        "function": {
            "minus_E1": linear([(-1, amplitude[1])]),
            "E2": amplitude[2], "minus_E3": linear([(-1, amplitude[3])]),
            "h2": log2, "h3": log3,
        },
    }
    result["function"] = {
        name: {word: str(c) for word, c in sorted(expression.items(), key=lambda p: (len(p[0]), p[0]))}
        for name, expression in result["function"].items()
    }
    (HERE / "hpl.json").write_text(json.dumps(result, indent=2)+"\n")
    for name, expression in result["function"].items():
        negatives = {word: coefficient for word, coefficient in expression.items()
                     if word and float(sp.N(sp.sympify(coefficient).subs({ZETA[k]: sp.zeta(k) for k in ZETA}))) < 0}
        print(name, "terms", len(expression), "negative HPL terms", negatives, flush=True)


if __name__ == "__main__":
    derive()
