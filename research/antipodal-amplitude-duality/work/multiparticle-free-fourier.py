# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact binomial-reduction certificate for the physical four-scalar Born seed."""

from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import sympy as sp


def canonical(vector, parity):
    if not any(vector):
        return None
    if next(x for x in vector if x) < 0:
        vector = tuple(-x for x in vector)
    return vector, parity % 2


def reduce_binomials(rows, column):
    assert all(abs(v[column]) <= 1 for v, parity in rows)
    active = [row for row in rows if row[0][column]]
    result = set()
    # Endpoint at one; endpoint zero and leading coefficients give monomials.
    for v, parity in rows:
        endpoint = tuple(0 if j == column else power for j, power in enumerate(v))
        row = canonical(endpoint, parity)
        if row:
            result.add(row)
    # Every pair is retained: no compatibility pruning is used.
    for (v, parity), (w, other) in combinations(active, 2):
        resultant = tuple(w[column]*a-v[column]*b for a, b in zip(v, w))
        row = canonical(resultant, w[column]*parity-v[column]*other)
        if row:
            result.add(row)
    return result


def initial_rows(m, signs):
    edge_count, vertices = m*m, 2*m
    rows = set()
    for vertex in range(vertices):
        vector = [0]*(edge_count+vertices)
        vector[edge_count+vertex] = 1
        for left in range(m):
            for right in range(m):
                edge = m*left+right
                if vertex == left:
                    vector[edge] = signs[edge]
                if vertex == m+right:
                    vector[edge] = -signs[edge]
        rows.add(canonical(tuple(vector), 1))
    return rows


def serialize(rows):
    return [{"exponent": list(v), "sign_parity": p} for v, p in sorted(rows)]


def main():
    # Vertex ordering here is (1,3,2,4), edge ordering (12,14,32,34).
    all_runs, final = [], None
    for signs in product((-1, 1), repeat=4):
        rows = initial_rows(2, signs)
        stages = []
        for edge in range(4):
            maximum = max(abs(v[edge]) for v, _ in rows)
            assert maximum == 1
            rows = reduce_binomials(rows, edge)
            stages.append({"eliminated_edge": edge, "count": len(rows),
                           "rows": serialize(rows)})
        if final is None:
            final = rows
        else:
            assert rows == final
        all_runs.append({"orientation": list(signs),
                         "stage_count": [stage["count"] for stage in stages]})
        if signs == (1, 1, 1, 1):
            positive_stages = stages
    assert [stage["count"] for stage in positive_stages] == [5, 7, 10, 16]
    parameters = sp.symbols("A1 A3 A2 A4")
    letters = []
    A = sp.symbols("A")
    diagonal = set()
    for vector, parity in sorted(final):
        monomial = sp.prod(a**power for a, power in zip(parameters, vector[4:]))
        letter = 1-(-1)**parity*monomial
        letters.append(str(letter))
        diagonal.add(str(sp.factor(letter.subs({a: A for a in parameters}))))
    delta = sp.symbols("delta")
    green_transform = sp.Rational(1, 3)/(delta**2+1)-sp.Rational(1, 3)/(delta**2+4)
    assert sp.factor(green_transform-1/((delta**2+1)*(delta**2+4))) == 0
    a, b, c, d, shift = sp.symbols("a b c d shift")
    cauchy = sp.Matrix([[1/(a-c+shift), 1/(a-d+shift)],
                        [1/(b-c+shift), 1/(b-d+shift)]])
    cauchy_denominator = sp.prod(z-w+shift for z in (a, b) for w in (c, d))
    assert sp.factor(cauchy.det()*cauchy_denominator+(a-b)*(c-d)) == 0
    xx, yy, zz = sp.symbols("xx yy zz")
    expanded_n = (7*xx**4+18*xx**2*yy**2+7*yy**4
                  -56*zz**2*(xx**2+yy**2)+176*(xx**2+yy**2)
                  +112*zz**4-448*zz**2+1024)/16
    positive_n = (sp.Rational(7, 16)*(xx**2+yy**2-4*zz**2+8)**2
                  +xx**2*yy**2/4+4*(xx**2+yy**2)+36)
    assert sp.expand(expanded_n-positive_n) == 0

    # A concrete boundary of the unramified simple-reduction argument.
    rows = initial_rows(3, (1,)*9)
    k33_counts = []
    for edge in range(4):
        rows = reduce_binomials(rows, edge)
        k33_counts.append(len(rows))
    nonlinear = [(v, p) for v, p in rows if abs(v[4]) > 1]
    assert nonlinear
    witness = next((v, p) for v, p in sorted(nonlinear)
                   if v[9] == -1 and v[13] == -2 and sum(abs(x) for x in v[9:]) == 3)

    density_path = Path(__file__).with_name("multiparticle-free-density.json")
    record = {
        "scope": "Actual normalized four-scalar Born Fourier integral; fixed state, not infinite-twist resummation",
        "density_sha256": hashlib.sha256(density_path.read_bytes()).hexdigest(),
        "vertex_order": [1, 3, 2, 4],
        "edge_order": [[1, 2], [1, 4], [3, 2], [3, 4]],
        "binomial_convention": "monomial(integration_variables,external_A)=(-1)^sign_parity",
        "Green_kernel": "G(y)=exp(-abs(y))/6-exp(-2abs(y))/12",
        "positive_numerator_rewriting": True,
        "Cauchy_determinant": "det[1/(x_i-y_j+c)]_(2x2)=-Delta(x)Delta(y)/prod_(i,j)(x_i-y_j+c)",
        "simple_reduction": "All endpoint factors and all pairwise resultants retained; monomial factors tracked implicitly as zero/infinity divisors",
        "all_orientation_checks": all_runs,
        "positive_orientation_stage": positive_stages,
        "external_binomial_letters": letters,
        "external_monomial_letters": ["A1", "A2", "A3", "A4"],
        "diagonal_factorization": sorted(diagonal),
        "iterated_length_bound": 6,
        "bound_reason": "Four rational integrations and a logarithmic numerator of degree two; external rational differential operators do not raise length",
        "K33_natural_order_diagnostic": {
            "counts_after_first_four_edges": k33_counts,
            "next_column": 4,
            "quadratic_witness": serialize([witness])[0],
            "qualification": "Failure of this particular unramified simple reduction, not a non-MPL obstruction; a monomial Kummer cover can split the binomial",
        },
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    print({"orientations": len(all_runs), "stage_count": [5, 7, 10, 16],
           "external_binomials": len(letters), "length_bound": 6})


if __name__ == "__main__":
    main()
