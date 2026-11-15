# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Sound finite logarithmic reductions for longitudinal pole differences.

The retained generators are actual logarithmic functions, not an asserted
independent basis. All coefficient vectors use exact rational numbers.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
metadata = json.loads((HERE / "qbar-fiber-metadata.json").read_text())
alphabet = json.loads((HERE / "qbar-longitudinal-alphabet.json").read_text())
u, v, x, a, b, r, s, t = sp.symbols("u v x a b r s t")
w = 1 - u - v
q = u * w / v
fiber_index = list(range(13, 19))
puncture_name = ["0", "-1", "-u", "x0", "x1"]
point = [f"p{i}" for i in range(5)] + ["g+", "g-"] + [
    f"f{i}{sign}" for i in fiber_index for sign in ["+", "-"]
]
registry = metadata["factor_registry"]
factor_by_polynomial = {
    str(sp.Poly(item["polynomial"], u, v).monic().as_expr()): key
    for key, item in registry.items()
}


def combine(*terms: tuple[Fraction | int, dict]) -> dict[str, Fraction]:
    result: dict[str, Fraction] = {}
    for coefficient, vector in terms:
        for key, value in vector.items():
            result[key] = result.get(key, Fraction(0)) + Fraction(coefficient) * Fraction(value)
    return {key: value for key, value in sorted(result.items()) if value}


def atom(name: str) -> dict[str, Fraction]:
    return {name: Fraction(1)}


def record_log(record: dict) -> dict[str, Fraction]:
    assert not record["zero"]
    return {key: Fraction(value) for key, value in record["factor_exponent"].items()}


def rational_log(expression: sp.Expr) -> dict[str, Fraction]:
    numerator, denominator = sp.fraction(sp.cancel(expression))
    result: dict[str, Fraction] = {}
    for polynomial, sign in [(numerator, 1), (denominator, -1)]:
        _, factors = sp.factor_list(polynomial, u, v)
        for factor, exponent in factors:
            normalized = str(sp.Poly(factor, u, v).monic().as_expr())
            key = factor_by_polynomial[normalized]
            result[key] = result.get(key, Fraction(0)) + sign * exponent
    return {key: value for key, value in sorted(result.items()) if value}


def encode(vector: dict) -> dict[str, str]:
    return {key: str(value) for key, value in sorted(vector.items()) if value}


def pair(left: str, right: str) -> str:
    assert left != right
    return ",".join(sorted([left, right]))


Q = rational_log(q)
U = atom("k01")
P = {i: record_log(metadata["polynomial"][str(i)]["puncture_evaluation"]["-1"])
     for i in fiber_index}
R = {i: record_log(metadata["polynomial"][str(i)]["puncture_evaluation"]["-u"])
     for i in fiber_index}
Delta = {i: record_log(metadata["polynomial"][str(i)]["discriminant"])
         for i in fiber_index}
A = {i: atom(f"A{i}") for i in fiber_index}
B = {i: atom(f"B{i}") for i in fiber_index}
C = {i: atom(f"C{i}") for i in fiber_index}
C[13] = combine((1, rational_log(q + u)), (-1, B[13]))
C[14] = combine((2, A[14]), (1, P[14]), (1, R[14]), (-1, B[14]),
                (-1, U), (-1, Q), (-1, rational_log(1 + q/u)))
Bg, Cg = atom("Bg"), atom("Cg")
G = {i: atom(f"G{i}") for i in fiber_index}
gram_shared_norm = -v*(u+v-1)*(u*v-4*u+v*v-v) / (
    u*(u-v*v+2*v-1)*(u*u+2*u*v-u+v*v)
)
G[18] = combine((1, rational_log(gram_shared_norm)), (2, Bg), (2, Cg), (-1, G[17]))
Z = {(i, j): atom(f"Z{i}_{j}") for i, j in combinations(fiber_index, 2)}
Z[17, 18] = combine(
    (Fraction(1, 2), A[17]), (Fraction(1, 2), A[18]),
    (Fraction(-1, 2), Q),
    (Fraction(1, 2), record_log(metadata["shared_quadratic_extension"]["same_label_difference_norm"])),
)

difference: dict[str, dict[str, Fraction]] = {}


def put(left: str, right: str, value: dict) -> None:
    key = pair(left, right)
    assert key not in difference
    difference[key] = value


for i, j in combinations(range(5), 2):
    key = f"{puncture_name[i]},{puncture_name[j]}"
    put(f"p{i}", f"p{j}", record_log(metadata["puncture_difference"][key]))

for i in fiber_index:
    plus, minus = f"f{i}+", f"f{i}-"
    plus_puncture = [
        A[i], B[i], C[i],
        combine((1, A[i]), (1, P[i]), (-1, B[i])),
        combine((1, A[i]), (1, R[i]), (-1, C[i]), (-1, U)),
    ]
    minus_puncture = [
        combine((1, Q), (-1, A[i])),
        combine((1, P[i]), (-1, B[i])),
        combine((1, R[i]), (-1, C[i])),
        combine((1, Q), (-1, A[i]), (1, B[i])),
        combine((1, Q), (-1, A[i]), (1, C[i]), (-1, U)),
    ]
    for j in range(5):
        put(plus, f"p{j}", plus_puncture[j])
        put(minus, f"p{j}", minus_puncture[j])
        expected = record_log(metadata["polynomial"][str(i)]["puncture_evaluation"][puncture_name[j]])
        assert combine((1, plus_puncture[j]), (1, minus_puncture[j]), (-1, expected)) == {}
    put(plus, minus, combine((Fraction(1, 2), Delta[i])))

for i, j in combinations(fiber_index, 2):
    Sdiff = record_log(metadata["S_difference"][f"{i},{j}"])
    put(f"f{i}+", f"f{j}+", Z[i, j])
    put(f"f{i}+", f"f{j}-", combine((1, Sdiff), (1, A[i]), (-1, Z[i, j])))
    put(f"f{i}-", f"f{j}+", combine((1, Sdiff), (1, A[j]), (-1, Z[i, j])))
    put(f"f{i}-", f"f{j}-", combine((1, Q), (-1, A[i]), (-1, A[j]), (1, Z[i, j])))

gram_P = rational_log(1 + q)
gram_R = rational_log(u*u + q)
gram_plus = [combine((Fraction(1, 2), Q)), Bg, Cg,
             combine((Fraction(1, 2), Q), (1, Bg)),
             combine((Fraction(1, 2), Q), (1, Cg), (-1, U))]
gram_minus = [combine((Fraction(1, 2), Q)),
              combine((1, gram_P), (-1, Bg)),
              combine((1, gram_R), (-1, Cg)),
              combine((Fraction(1, 2), Q), (1, gram_P), (-1, Bg)),
              combine((Fraction(1, 2), Q), (1, gram_R), (-1, Cg), (-1, U))]
for j in range(5):
    put("g+", f"p{j}", gram_plus[j])
    put("g-", f"p{j}", gram_minus[j])
    expected = record_log(metadata["polynomial"]["12"]["puncture_evaluation"][puncture_name[j]])
    assert combine((1, gram_plus[j]), (1, gram_minus[j]), (-1, expected)) == {}
put("g+", "g-", combine((Fraction(1, 2), Q)))
for i in fiber_index:
    put(f"f{i}+", "g+", combine((Fraction(1, 2), A[i]), (Fraction(1, 2), G[i])))
    put(f"f{i}+", "g-", combine((Fraction(1, 2), A[i]), (Fraction(1, 2), Delta[i]), (Fraction(-1, 2), G[i])))
    put(f"f{i}-", "g+", combine((Fraction(1, 2), Q), (Fraction(-1, 2), A[i]), (Fraction(1, 2), G[i])))
    put(f"f{i}-", "g-", combine((Fraction(1, 2), Q), (Fraction(-1, 2), A[i]), (Fraction(1, 2), Delta[i]), (Fraction(-1, 2), G[i])))

assert len(difference) == 171
assert set(difference) == {pair(left, right) for left, right in combinations(point, 2)}
generator = {}
for i in fiber_index:
    generator[f"A{i}"] = {"argument": f"alpha_{i}_plus", "difference_definition": {pair(f"f{i}+", "p0"): "1"}}
    generator[f"B{i}"] = {"argument": f"alpha_{i}_plus+1", "difference_definition": {pair(f"f{i}+", "p1"): "1"}}
    if i not in [13, 14]:
        generator[f"C{i}"] = {"argument": f"alpha_{i}_plus+u", "difference_definition": {pair(f"f{i}+", "p2"): "1"}}
    if i != 18:
        generator[f"G{i}"] = {
            "argument": f"S_{i}-2*r",
            "difference_definition": {pair(f"f{i}+", "g+"): "2", pair(f"f{i}+", "p0"): "-1"},
            "field": "Q(u,v,r), r^2=-q",
        }
generator["Bg"] = {"argument": "r+1", "difference_definition": {pair("g+", "p1"): "1"}}
generator["Cg"] = {"argument": "r+u", "difference_definition": {pair("g+", "p2"): "1"}}
for i, j in combinations(fiber_index, 2):
    if (i, j) != (17, 18):
        generator[f"Z{i}_{j}"] = {"argument": f"alpha_{i}_plus-alpha_{j}_plus", "difference_definition": {pair(f"f{i}+", f"f{j}+"): "1"}}
assert len(generator) == 37
for definition in generator.values():
    vector = combine(*[(Fraction(coefficient), difference[key])
                       for key, coefficient in definition["difference_definition"].items()])
    name = next(key for key, value in generator.items() if value is definition)
    assert vector == atom(name), name

# Exact universal polynomial identities behind the logarithmic formulas.
assert sp.rem((a-r)**2 - a*(s-2*r), a*a-s*a+r*r, a) == 0
assert sp.cancel((-q/a + q/b) - q*(a-b)/(a*b)) == 0
assert sp.rem((a+1)*(a+u) - (q+u), a*a+(u+1)*a-q, a) == 0
S14 = sp.sympify(metadata["polynomial"]["14"]["S"]["expression"])
assert sp.cancel(sp.rem((a-q)*(a-q/u)-q*(1+q/u), a*a-S14*a-q, a)) == 0
assert sp.rem((a*a-t*a-q)-(s-t)*a, a*a-s*a-q, a) == 0
S17 = sp.sympify(metadata["polynomial"]["17"]["S"]["expression"])
S18 = sp.sympify(metadata["polynomial"]["18"]["S"]["expression"])
gram_shared_residual = sp.together(
    (S17-2*r)*(S18-2*r)-gram_shared_norm*(r+1)**2*(r+u)**2
).as_numer_denom()[0]
assert sp.cancel(sp.rem(gram_shared_residual, r*r+q, r)) == 0

# The normalized Galois norm is a separate, noninjective projection.
projection = {}
for left, right in combinations(point, 2):
    if left.startswith("p") and right.startswith("p"):
        value = difference[pair(left, right)]
    elif left.startswith("p"):
        i = int(left[1:])
        index = "12" if right.startswith("g") else right[1:-1]
        value = combine((Fraction(1, 2), record_log(metadata["polynomial"][index]["puncture_evaluation"][puncture_name[i]])))
    elif left.startswith("g") and right.startswith("g"):
        value = combine((Fraction(1, 2), Q))
    elif left.startswith("g"):
        value = combine((Fraction(1, 4), Q), (Fraction(1, 4), Delta[int(right[1:-1])]))
    elif left[1:-1] == right[1:-1]:
        value = combine((Fraction(1, 2), Delta[int(left[1:-1])]))
    else:
        i, j = int(left[1:-1]), int(right[1:-1])
        if (i, j) == (17, 18):
            field = "same_label_difference_norm" if left[-1] == right[-1] else "opposite_label_difference_norm"
            value = combine((Fraction(1, 2), record_log(metadata["shared_quadratic_extension"][field])))
        else:
            value = combine((Fraction(1, 4), Q), (Fraction(1, 2), record_log(metadata["S_difference"][f"{i},{j}"])))
    projection[pair(left, right)] = value

# Projecting the full reduction must agree with the direct norm formula.
generator_projection = {
    name: combine(*[(Fraction(coefficient), projection[key])
                   for key, coefficient in definition["difference_definition"].items()])
    for name, definition in generator.items()
}
for key, vector in difference.items():
    projected = combine(*[(coefficient, atom(name) if name in registry else generator_projection[name])
                          for name, coefficient in vector.items()])
    assert projected == projection[key], key

linearization = {}
for index, source_expression in enumerate(alphabet["matrix_basis"]):
    item = {"source_expression": source_expression}
    if index == 0:
        item.update({"constant_log": {}, "root_linear_log": {}, "regulator_log": {"epsilon": "1"}})
    elif index < 7:
        item.update({"constant_log": {f"k{index:02d}": "1"}, "root_linear_log": {}})
    else:
        polynomial = sp.Poly(sp.sympify(source_expression.replace("^", "**")), x)
        if index < 12:
            root_id = {7: "p0", 8: "p1", 9: "p2", 10: "p4", 11: "p3"}[index]
            root_log = {root_id: "1"}
        elif index == 12:
            root_log = {"g+": "1", "g-": "1"}
        elif index <= 18:
            root_log = {f"f{index}+": "1", f"f{index}-": "1"}
        else:
            root_log = {f"h{index}_{j}": "1" for j in range(1, 5)}
            item["scope"] = "Formal four-root linearization; these unused source letters are outside the 19-point difference table."
            item["root_definition"] = f"The four roots with multiplicity of source polynomial {index}."
        item.update({"constant_log": encode(rational_log(polynomial.LC())), "root_linear_log": root_log,
                     "leading_coefficient": str(sp.factor(polynomial.LC())), "degree": polynomial.degree()})
    linearization[str(index)] = item

point_definition = {f"p{i}": metadata["puncture"][name] for i, name in enumerate(puncture_name)}
point_definition.update({"g+": "r, r^2=-q", "g-": "-r"})
point_definition.update({f"f{i}{sign}": f"alpha_{i}_{'plus' if sign == '+' else 'minus'}, root of x^2-S_{i}*x-q"
                         for i in fiber_index for sign in ["+", "-"]})
common = {
    "schema_version": 2,
    "log_convention": "Logarithmic classes modulo nonzero algebraic constants. Signs vanish; coefficients are exact rational strings.",
    "point_order": point,
    "point_definition": point_definition,
    "root_label_convention": metadata["shared_quadratic_extension"]["root_label_convention"],
    "pair_key": "Lexicographically sorted point IDs, joined with a comma. Diagonal differences are undefined.",
    "factor_registry": registry,
    "square_class_analysis": metadata.get("square_class_analysis", {}),
    "genericity": metadata["genericity"],
}
norm_output = common | {
    "status": "Exact normalized Galois norm on logarithmic classes.",
    "difference_projection": {key: encode(value) for key, value in sorted(projection.items())},
    "scope": "Tensorwise projection is necessary, not sufficient, for equality. Its restriction to the rational-factor space is the identity.",
    "count": len(projection),
}
output = common | {
    "status": "Exact finite presentation sufficient for sound zero certificates; relation completeness is not asserted.",
    "generator": generator,
    "difference_reduction": {key: encode(value) for key, value in sorted(difference.items())},
    "linear_relation_row": [
        {"D:" + key: "1"} | {name: str(-value) for name, value in sorted(vector.items())}
        for key, vector in sorted(difference.items())
    ],
    "generator_projection": {name: encode(value) for name, value in generator_projection.items()},
    "shared_Gram_relation": {
        "identity": "(S_17-2*r)*(S_18-2*r)=H*(r+1)^2*(r+u)^2",
        "H": str(sp.factor(gram_shared_norm)),
        "H_log": encode(rational_log(gram_shared_norm)),
        "G18_reduction": encode(G[18]),
    },
    "input_letter_linearization": linearization,
    "summary": {
        "finite_point_count": len(point), "difference_count": len(difference),
        "retained_algebraic_generator_count": len(generator),
        "rational_factor_count_used": len({name for vector in difference.values() for name in vector if name in registry}),
        "not_a_dimension_claim": "The 37 retained algebraic logs may satisfy additional multiplicative relations.",
        "verified": ["universal polynomial identities", "all puncture norm rows", "all generator definitions", "full reduction versus direct Galois norm", "source coefficient factorization"],
    },
}
(HERE / "qbar-pole-difference.json").write_text(json.dumps(output, indent=2) + "\n")
(HERE / "qbar-pole-norm.json").write_text(json.dumps(norm_output, indent=2) + "\n")
print(json.dumps(output["summary"], indent=2))
