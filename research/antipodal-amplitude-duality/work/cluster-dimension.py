"""Exact symbol-space dimension under specified homogeneous constraints.

Run: uv run --with sympy --with python-flint python <this-file> [weight ...]
The rational wedge constraints are polynomial identities, not sampled tests.
"""

from collections import defaultdict
from itertools import permutations, product
import json
from pathlib import Path
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def main(weights):
    u, v = sp.symbols("u v")
    w = 1 - u - v
    letters = [u / (v*w), v / (w*u), w / (u*v), (1-u)/u,
               (1-v)/v, (1-w)/w]
    oneforms = [(sp.cancel(sp.diff(x, u)/x), sp.cancel(sp.diff(x, v)/x))
                for x in letters]
    denominator = u*v*w*(1-u)*(1-v)*(1-w)
    wedges = {}
    for a, b in product(range(6), repeat=2):
        expr = sp.cancel(denominator * (oneforms[a][0]*oneforms[b][1]
                                       - oneforms[a][1]*oneforms[b][0]))
        wedges[a, b] = sp.Poly(expr, u, v).as_dict()
    group = [p + tuple(x+3 for x in p) for p in permutations(range(3))]
    banned = {(a, b) for a in range(3,6) for b in range(3,6) if a != b}
    banned |= {(a, a+3) for a in range(3)} | {(a+3, a) for a in range(3)}

    results = {
        "constraint": "integrability, first abc, final def, S3, no distinct def neighbors, no ad/be/cf in either order",
        "basis_convention": "Each key denotes the sum over distinct S3 images of that word; each word has coefficient given by the value.",
        "integrability_method": "Multiply each dlog wedge by u*v*w*(1-u)*(1-v)*(1-w), then equate every polynomial coefficient over QQ. The denominator is nonzero on U.",
        "weight": {},
    }
    for n in weights:
        words = [word for word in product(range(6), repeat=n)
                 if word[0]<3 and word[-1]>=3
                 and all(pair not in banned for pair in zip(word, word[1:]))]
        orbit_index = {}
        orbit_words = defaultdict(list)
        for word in words:
            canonical = min(tuple(g[a] for a in word) for g in group)
            if canonical not in orbit_index:
                orbit_index[canonical] = len(orbit_index)
            orbit_words[orbit_index[canonical]].append(word)
        equation = defaultdict(lambda: defaultdict(int))
        for orbit, orbitword in orbit_words.items():
            for word in orbitword:
                for slot in range(n-1):
                    residual = word[:slot] + word[slot+2:]
                    for monomial, coeff in wedges[word[slot], word[slot+1]].items():
                        equation[slot, residual, monomial][orbit] += int(coeff)
        rows = [{j: coeff for j, coeff in row.items() if coeff}
                for row in equation.values()]
        rows = [r for r in rows if r]
        columns = len(orbit_index)
        print(f"weight {n}: {len(words)} words, {columns} orbits, {len(rows)} polynomial equations", flush=True)
        matrix = DomainMatrix.from_dok({(i,j): sp.ZZ(c) for i,row in enumerate(rows)
                                      for j,c in row.items()}, (len(rows),columns), sp.ZZ)
        kernel = matrix.nullspace().to_Matrix()
        basis = []
        orbit_list = list(orbit_index)
        for row in kernel.tolist():
            divisor = sp.igcd(0, *[c for c in row if c])
            row = [int(c/divisor) for c in row]
            basis.append({"".join("abcdef"[a] for a in orbit_list[j]): c
                          for j,c in enumerate(row) if c})
        result = {"word_count": len(words), "orbit_count": columns,
                  "equation_count": len(rows), "dimension": kernel.rows,
                  "basis_orbit_coefficient": basis}
        results["weight"][str(n)] = result
        print(f"weight {n}: exact dimension {kernel.rows}", flush=True)
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(results, indent=2)+"\n")


if __name__ == "__main__":
    main([int(n) for n in sys.argv[1:]] or [2,4])
