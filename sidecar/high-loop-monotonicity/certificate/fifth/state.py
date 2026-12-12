"""Graded Steinmann system, using only the exact fields of the verified file."""

from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from physical import local

L = list("uvw") + ["1-" + x for x in "uvw"] + ["y" + x for x in "uvw"]


@lru_cache(None)
def kernel():
    g = local(5)
    n = len(g["boundary"])
    m = {}
    for l, edges in g["matrix"].items():
        a = [{} for _ in range(n)]
        for i, j, r in edges:
            assert j not in a[i]
            a[i][j] = Q(r)
        m[l] = a
    return g, m


def add(o, d, x=1):
    for i, q in d.items():
        o[i] = o.get(i, 0) + q * x


def clean(d):
    return {i: x for i, x in d.items() if x}
