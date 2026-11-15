# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact quadratic-fiber coefficient metadata for the longitudinal x alphabet."""
from __future__ import annotations

import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

HERE = Path(__file__).resolve().parent
u, v, x = sp.symbols("u v x")
w = 1 - u - v
q = u * w / v
N = (v * x - u * w) * (x + 1)
D = (w - v * x) * (x + u)
source = json.loads((HERE / "qbar-longitudinal-alphabet.json").read_text())


def exact_equal(a: sp.Expr, b: sp.Expr) -> bool:
    return sp.cancel(a - b) == 0


def expression(a: sp.Expr) -> str:
    return str(sp.factor(sp.cancel(a)))


def canonical_factor(a: sp.Expr) -> tuple[sp.Rational, str]:
    poly = sp.Poly(a, u, v, domain=sp.QQ)
    den, poly = poly.clear_denoms()
    content, primitive = poly.primitive()
    unit = content / den
    if primitive.LC() < 0:
        primitive = -primitive
        unit = -unit
    return unit, str(primitive.as_expr())


factor_usage: dict[str, set[str]] = defaultdict(set)
raw_record: list[dict] = []


def coefficient(a: sp.Expr, use: str) -> dict:
    a = sp.cancel(a)
    record: dict = {"expression": expression(a)}
    if a == 0:
        record.update({"zero": True, "constant": "0", "factor_exponent": {}})
        return record
    num, den = sp.fraction(a)
    constant = sp.S.One
    exponents: dict[str, int] = defaultdict(int)
    for part, sign in [(num, 1), (den, -1)]:
        unit, factors = sp.factor_list(part, u, v)
        constant *= unit ** sign
        for factor, power in factors:
            factor_unit, key = canonical_factor(factor)
            constant *= factor_unit ** (sign * power)
            exponents[key] += sign * power
            factor_usage[key].add(use)
    exponents = {key: power for key, power in exponents.items() if power}
    reconstructed = constant
    for key, power in exponents.items():
        reconstructed *= sp.sympify(key) ** power
    assert exact_equal(a, reconstructed), use
    record.update({"zero": False, "constant": str(constant), "factor_exponent": exponents})
    raw_record.append(record)
    return record


puncture = {"0": sp.S.Zero, "-1": -sp.S.One, "-u": -u, "x0": q, "x1": w / v}
c_value = {13: u, 14: 1 / u, 15: (u + v) / u,
           16: u / (1 - v), 17: u / (1 - v) ** 2,
           18: (u + v) ** 2 / u}
monic: dict[int, sp.Expr] = {}
S: dict[int, sp.Expr] = {}
discriminant: dict[int, sp.Expr] = {}
polynomial = {}
for index in range(12, 19):
    original = sp.sympify(source["matrix_basis"][index].replace("^", "**"))
    poly = sp.Poly(original, x)
    leading = sp.factor(poly.LC())
    monic[index] = sp.cancel(original / leading)
    S[index] = sp.factor(-sp.Poly(monic[index], x).coeff_monomial(x))
    expected = x**2 + q if index == 12 else x**2 - S[index] * x - q
    assert exact_equal(monic[index], expected), index
    discriminant[index] = sp.factor(sp.discriminant(monic[index], x))
    item = {
        "kind": "Gram" if index == 12 else "fiber",
        "source_basis_index": index,
        "source_polynomial": str(original),
        "monic_polynomial": expression(monic[index]),
        "leading_coefficient": coefficient(leading, "leading_coefficient"),
        "S": coefficient(S[index], "S"),
        "root_sum": coefficient(S[index], "root_sum"),
        "root_product": coefficient(q if index == 12 else -q, "root_product"),
        "discriminant": coefficient(discriminant[index], "discriminant"),
        "puncture_evaluation": {
            name: coefficient(monic[index].subs(x, value), "puncture_evaluation")
            for name, value in puncture.items()
        },
    }
    if index != 12:
        c = c_value[index]
        fiber_leading = v * (1 - c)
        assert exact_equal(N + c * D, fiber_leading * monic[index]), index
        item.update({
            "fiber_c": coefficient(c, "fiber_c"),
            "fiber_leading_coefficient": coefficient(fiber_leading, "fiber_leading_coefficient"),
            "source_over_N_plus_cD": coefficient(leading / fiber_leading, "source_over_fiber"),
        })
    polynomial[str(index)] = item

resultant = {}
for i, j in combinations(range(12, 19), 2):
    result = sp.factor(sp.resultant(monic[i], monic[j], x))
    expected = q * discriminant[j] if i == 12 else -q * (S[i] - S[j])**2
    assert exact_equal(result, expected), (i, j)
    resultant[f"{i},{j}"] = coefficient(result, "resultant")

S_difference = {}
c_difference = {}
for i, j in combinations(range(13, 19), 2):
    difference = sp.factor(S[i] - S[j])
    assert exact_equal(monic[j] - monic[i], difference * x), (i, j)
    S_difference[f"{i},{j}"] = coefficient(difference, "S_difference")
    c_difference[f"{i},{j}"] = coefficient(c_value[i] - c_value[j], "c_difference")

puncture_difference = {
    f"{left},{right}": coefficient(a - b, "puncture_difference")
    for (left, a), (right, b) in combinations(puncture.items(), 2)
}

# The last two fibers have the same discriminant square class.  This gives
# two rational cross-difference norms, stronger than their product resultant.
B = (u + v) * (u - v**2 + 2*v - 1) / ((v - 1) * (u**2 + 2*u*v - u + v**2))
A = sp.factor((S[18] - B * S[17]) / 2)
assert exact_equal(discriminant[18], B**2 * discriminant[17])
assert exact_equal(monic[18].subs(x, A + B*x), B**2 * monic[17])
same_norm = sp.factor(A**2 - A * (1-B) * S[17] - q * (1-B)**2)
opposite_norm = sp.factor(A**2 - A * (1-B) * S[17] - B*S[17]**2 - q * (1+B)**2)
assert exact_equal(same_norm * opposite_norm, -q * (S[17] - S[18])**2)
shared_extension = {
    "fiber_index": [17, 18],
    "root_label_convention": "alpha_18_sigma=A+B*alpha_17_sigma, sigma=plus,minus",
    "A": coefficient(A, "shared_extension_affine_map"),
    "B": coefficient(B, "shared_extension_affine_map"),
    "discriminant_ratio_18_over_17": coefficient(B**2, "shared_extension_discriminant_ratio"),
    "same_label_difference_norm": coefficient(same_norm, "shared_extension_norm"),
    "opposite_label_difference_norm": coefficient(opposite_norm, "shared_extension_norm"),
    "identity": [
        "Q_18(A+B*x)=B**2*Q_17(x)",
        "(alpha_17_plus-alpha_18_plus)*(alpha_17_minus-alpha_18_minus)=same_label_difference_norm",
        "(alpha_17_plus-alpha_18_minus)*(alpha_17_minus-alpha_18_plus)=opposite_label_difference_norm",
    ],
}

simplex = [u, v, u - 1, v - 1, u + v, u + v - 1]
simplex_key = [canonical_factor(f)[1] for f in simplex]
extra_key = sorted(set(factor_usage) - set(simplex_key), key=lambda a: (sp.Poly(sp.sympify(a), u, v).total_degree(), a))
keys = simplex_key + extra_key
ids = {key: f"k{index:02d}" for index, key in enumerate(keys, 1)}
factor_registry = {
    ids[key]: {
        "polynomial": key,
        "category": "simplex" if key in simplex_key else "extra",
        "source_basis_index": simplex_key.index(key) + 1 if key in simplex_key else None,
        "usage": sorted(factor_usage[key]),
    }
    for key in keys
}
for record in raw_record:
    record["factor_exponent"] = {
        ids[key]: int(power) for key, power in sorted(record["factor_exponent"].items(), key=lambda kv: ids[kv[0]])
    }

discriminant_index = list(range(12, 19))
factor_id_order = list(factor_registry)
parity_matrix = [
    [polynomial[str(index)]["discriminant"]["factor_exponent"].get(key, 0) % 2
     for key in factor_id_order]
    for index in discriminant_index
]
gf2_matrix = DomainMatrix.from_list(parity_matrix, sp.GF(2))
rank = gf2_matrix.rank()
_, independent_position = gf2_matrix.transpose().rref()
dependency = [[int(entry) for entry in row]
              for row in gf2_matrix.transpose().nullspace().to_Matrix().tolist()]
fiber_rank = DomainMatrix.from_list(parity_matrix[1:], sp.GF(2)).rank()
independent_index = [discriminant_index[position] for position in independent_position]
assert rank == 6 and fiber_rank == 5
assert independent_index == [12, 13, 14, 15, 16, 17]
assert dependency == [[0, 0, 0, 0, 0, 1, 1]]
witness_factor = ["k01", "k28", "k18", "k22", "k13", "k27"]
witness_matrix = [[parity_matrix[position][factor_id_order.index(key)] for key in witness_factor]
                  for position in independent_position]
assert witness_matrix == [[int(i == j) for j in range(6)] for i in range(6)]
square_class_analysis = {
    "base_field": "Cbar(u,v), where Cbar is an algebraically closed characteristic-zero constant field",
    "constant_convention": "Nonzero algebraic constants are ignored modulo squares because they have square roots in the constant closure. This does not quotient out any nonconstant kinematic factor.",
    "method": "Parity of primitive irreducible Q[u,v] factor valuations. Distinct coprime rational irreducibles stay coprime after constant extension, and each is squarefree in characteristic zero; therefore these valuation classes detect square relations even over the constant closure.",
    "row_discriminant_index": discriminant_index,
    "column_factor_id": factor_id_order,
    "parity_matrix": parity_matrix,
    "rank_GF2": rank,
    "fiber_only_rank_GF2": fiber_rank,
    "independent_discriminant_index": independent_index,
    "dependency_basis_vector": dependency,
    "dependency_interpretation": "The only nontrivial square-class dependency is [Delta_17]=[Delta_18]; Delta_18=B**2*Delta_17 with B recorded in shared_quadratic_extension.",
    "class_representative": {
        str(index): {
            "factor_id": [key for key, bit in zip(factor_id_order, row) if bit],
            "polynomial": str(sp.prod(sp.sympify(factor_registry[key]["polynomial"])
                                      for key, bit in zip(factor_id_order, row) if bit)),
        }
        for index, row in zip(discriminant_index, parity_matrix)
    },
    "independence_witness": {
        "row_discriminant_index": independent_index,
        "column_factor_id": witness_factor,
        "parity_minor": witness_matrix,
        "determinant_GF2": 1,
    },
    "Gram_class": "[Delta_12]=[-q] since Delta_12=-4*q",
    "Gram_independent_of_fiber_span": rank == fiber_rank + 1,
    "generic_splitting_field_degree": 2**rank,
    "generic_Galois_group": "(Z/2Z)^6; signs for discriminants 12,...,17 are independent, and the sign for 18 follows 17 through the chosen affine root map",
    "scope": "A generic function-field statement. Special kinematic loci may change root multiplicity or lower extension degree.",
}

output = {
    "schema_version": 1,
    "status": "exact rational coefficient metadata; no multiplicative-relation completeness claim",
    "field": "Q(u,v)",
    "parameter": {"w": "1-u-v", "q": expression(q)},
    "coordinate": "x",
    "source": "qbar-longitudinal-alphabet.json:matrix_basis",
    "genericity": "Identities are rational-function identities. Logarithmic use excludes zero factors and coincident punctures; degenerate loci require limits.",
    "factor_convention": "Primitive irreducible polynomials in Q[u,v] with positive lexicographic leading coefficient; rational constants recorded exactly.",
    "log_convention": "For maximal symbols, nonzero rational constants have zero logarithm. Exact multiplicative records retain these constants.",
    "puncture": {key: expression(value) for key, value in puncture.items()},
    "polynomial": polynomial,
    "resultant": resultant,
    "S_difference": S_difference,
    "c_difference": c_difference,
    "puncture_difference": puncture_difference,
    "shared_quadratic_extension": shared_extension,
    "square_class_analysis": square_class_analysis,
    "identity": {
        "fiber_form": "Q_i(x)=x**2-S_i*x-q, i=13,...,18",
        "Gram_form": "Q_12(x)=x**2+q",
        "fiber_root_product": "alpha_i_plus*alpha_i_minus=-q",
        "fiber_evaluation_on_other_fiber": "Q_j(alpha_i_sigma)=(S_i-S_j)*alpha_i_sigma",
        "fiber_resultant": "Res_x(Q_i,Q_j)=-q*(S_i-S_j)**2",
        "Gram_fiber_resultant": "Res_x(Q_12,Q_i)=q*(S_i**2+4*q)",
        "fiber_discriminant": "Delta_i=S_i**2+4*q",
        "Gram_discriminant": "Delta_12=-4*q",
        "raw_fiber": "N+c_i*D=v*(1-c_i)*Q_i",
        "raw_cross_evaluation": "(N+c_j*D)(alpha_i_sigma)=(c_j-c_i)*D(alpha_i_sigma)",
    },
    "factor_registry": factor_registry,
    "summary": {
        "polynomial_count": len(polynomial),
        "simplex_factor_count": len(simplex_key),
        "extra_factor_count": len(extra_key),
        "extra_factor_id": [ids[key] for key in extra_key],
        "extra_relation_coefficient_factor_id": [ids[key] for key in extra_key if factor_usage[key] & {"discriminant", "resultant", "S_difference", "puncture_evaluation", "puncture_difference"}],
        "verified_identity": ["source monic normalization", "fiber normal form", "N+cD fiber form", "all pair resultants", "all coefficient factor reconstructions", "cross-fiber polynomial evaluation identity", "shared extension affine map", "shared extension split cross-difference norms"],
    },
}
(HERE / "qbar-fiber-metadata.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(output["summary"], indent=2))
print("S_i:")
for index in range(13, 19):
    print(index, expression(S[index]))
print("extra factors:")
for key in extra_key:
    print(ids[key], key, sorted(factor_usage[key]))
