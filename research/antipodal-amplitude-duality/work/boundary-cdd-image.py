# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""Test the first higher CDD jet against the saved primary C6 image."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import gzip
import hashlib
import json
import re

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("physical_jet", HERE / "boundary-physical-jet.py")
PHYSICAL = module_from_spec(SPEC)
SPEC.loader.exec_module(PHYSICAL)
ALGEBRA = PHYSICAL.ALGEBRA


def clean(tensor):
    return {key: value for key, value in tensor.items() if value}


def concatenate(left, right):
    result = defaultdict(Fraction)
    for a, x in left.items():
        for b, y in right.items():
            result[a+b] += x*y
    return clean(result)


@cache
def shuffle_word(left, right):
    if not left:
        return {right: 1}
    if not right:
        return {left: 1}
    result = defaultdict(int)
    for tail, value in shuffle_word(left[1:], right).items():
        result[(left[0],)+tail] += value
    for tail, value in shuffle_word(left, right[1:]).items():
        result[(right[0],)+tail] += value
    return dict(result)


def cdd_target(difference_fourth=False):
    x, s = {(0,): -1, (1,): 1}, {(0,): 1, (1,): 1}
    x2 = concatenate(x, x)
    x4 = concatenate(x2, x2)
    primitive = defaultdict(Fraction)
    ALGEBRA.add_into(primitive, concatenate(x4, s))
    ALGEBRA.add_into(primitive, concatenate(s, x4))
    if difference_fourth:
        x3 = concatenate(x2, x)
        ALGEBRA.add_into(primitive, concatenate(concatenate(x3, s), x), -4)
        ALGEBRA.add_into(primitive, concatenate(concatenate(x, s), x3), -4)
        ALGEBRA.add_into(primitive, concatenate(concatenate(x2, s), x2), 6)
    else:
        ALGEBRA.add_into(primitive, concatenate(concatenate(x2, s), x2), -2)
    result = defaultdict(Fraction)
    for word, value in primitive.items():
        for cut in range(len(word)+1):
            for image, factor in shuffle_word(word[:cut], word[cut:][::-1]).items():
                result[image] += value*factor/2
    return clean(result)


def load_last_tables(raw):
    source = re.sub(r"#.*", "", raw.decode())
    source = re.sub(r"\\\s*\n", "", source)
    source = re.sub(r"\s+", "", source)
    result = []
    for last in range(4, 7):
        expression = re.search(rf"MC{last}_6:=(.*?):", source).group(1)
        expression = re.sub(r"s\[(\d+)\]", lambda m: "S"+m[1], expression)
        expression = re.sub(r"C\(5,(\d+)\)", lambda m: "C"+m[1], expression)
        expression = sp.expand(sp.sympify(expression.replace("^", "**")))
        table = {}
        for monomial, coefficient in expression.as_coefficients_dict().items():
            factors = sorted(str(x) for x in monomial.free_symbols)
            previous, index = int(factors[0][1:]), int(factors[1][1:])
            table[previous, index] = Fraction(coefficient)
        result.append(table)
    return result


def matrix(columns):
    rows = sorted(set().union(*(column.keys() for column in columns)))
    position = {key: j for j, key in enumerate(rows)}
    from sympy.polys.matrices import DomainMatrix
    entries = {(position[key], j): sp.QQ(Fraction(c).numerator, Fraction(c).denominator)
               for j, column in enumerate(columns) for key, c in column.items()}
    return DomainMatrix.from_dok(entries, (len(rows), len(columns)), sp.QQ), rows


def primary_prefix_comparison(target_image, second_target_image=None):
    saved = json.loads((HERE / "cluster-dimension.json").read_text())
    bases = saved["weight"]["6"]["basis_orbit_coefficient"]
    relations = (
        ((0, 1), (1, 0)), ((0, 2), (2, 0)), ((1, 2), (2, 1)),
        ((1, 3), (2, 3)), ((2, 4), (0, 4)), ((0, 5), (1, 5)),
    )
    constraints, weak_images = [], []
    for basis in bases:
        tensor = defaultdict(int)
        for key, coefficient in basis.items():
            word = tuple("abcdef".index(a) for a in key)
            for image in {tuple(g[a] for a in word) for g in ALGEBRA.GROUP}:
                tensor[image] += coefficient
        residual = defaultdict(int)
        for word, value in tensor.items():
            for index, (plus, minus) in enumerate(relations):
                if word[:2] == plus:
                    residual[index, word[2:]] += value
                elif word[:2] == minus:
                    residual[index, word[2:]] -= value
        constraints.append(clean(residual))
        _, e, f = ALGEBRA.basis_tail(basis)
        jet = defaultdict(Fraction)
        for word, c in f.items():
            jet[0, word] += c
        for word, c in e.items():
            jet[1, word] -= c
            jet[2, word] += c
        weak_images.append(clean(jet))
    constraint_matrix, _ = matrix(constraints)
    vectors = ALGEBRA.primitive_rows(constraint_matrix.nullspace())
    images = []
    for vector in vectors:
        column = defaultdict(Fraction)
        for c, image in zip(vector, weak_images):
            if c:
                ALGEBRA.add_into(column, image, c)
        images.append(clean(column))
    image_matrix, image_rows = matrix(images)
    augmented, _ = matrix(images+[target_image])
    rank, augmented_rank = image_matrix.rank(), augmented.rank()
    result = {
        "additional_condition": "Every weight-two prefix at fixed suffix lies in the primary physical nine-dimensional C2 symbol span",
        "prefix_relations": [
            "".join("abcdef"[a] for a in first)+"-"+"".join("abcdef"[a] for a in second)
            for first, second in relations
        ],
        "weak_source_dimension": len(bases),
        "prefix_constrained_dimension": len(vectors),
        "maximal_jet_image_rank": rank,
        "maximal_jet_kernel_dimension": len(vectors)-rank,
        "augmented_rank_with_CDD_target": augmented_rank,
        "target_is_member": rank == augmented_rank,
    }
    if second_target_image is not None:
        two_target_matrix, _ = matrix([target_image, second_target_image])
        twice_augmented, _ = matrix(images+[target_image, second_target_image])
        result["homogeneous_degree_four_thermal_class"] = {
            "polynomial_basis": ["(x^2-y^2)^2", "(x-y)^4"],
            "target_span_rank": two_target_matrix.rank(),
            "image_plus_both_targets_rank": twice_augmented.rank(),
            "no_nonzero_combination_in_image": twice_augmented.rank() == rank+two_target_matrix.rank(),
            "second_target_symbol": [[list(word), str(c)]
                                     for (degree, word), c in sorted(second_target_image.items())],
        }
    kernel_vectors = ALGEBRA.primitive_rows(image_matrix.nullspace())
    result["maximal_jet_kernel_orbit_coefficient"] = []
    for kernel_vector in kernel_vectors:
        weak_vector = [
            sum(kernel_vector[i]*vectors[i][j] for i in range(len(vectors)))
            for j in range(len(bases))
        ]
        result["maximal_jet_kernel_orbit_coefficient"].append(
            ALGEBRA.combine_basis(weak_vector, bases))
    if rank != augmented_rank:
        dual = image_matrix.transpose().nullspace().to_Matrix()
        target_column = sp.Matrix([sp.Rational(target_image.get(key, 0)) for key in image_rows])
        for row in dual.tolist():
            value = (sp.Matrix([row])*target_column)[0]
            if value:
                result["image_separator"] = {
                    "rows": [[degree, list(word), str(c)]
                             for (degree, word), c in zip(image_rows, row) if c],
                    "target_value": str(value),
                }
                break
        assert "image_separator" in result
        if second_target_image is not None:
            second_column = sp.Matrix([sp.Rational(second_target_image.get(key, 0))
                                       for key in image_rows])
            first_separator = None
            for row in dual.tolist():
                dual_row = sp.Matrix([row])
                values = [(dual_row*target_column)[0], (dual_row*second_column)[0]]
                if not any(values):
                    continue
                entry = {
                    "rows": [[degree, list(word), str(c)]
                             for (degree, word), c in zip(image_rows, row) if c],
                    "target_values": [str(c) for c in values],
                }
                if first_separator is None:
                    first_separator = (entry, values)
                    continue
                determinant = sp.Matrix([first_separator[1], values]).det()
                if determinant:
                    result["homogeneous_degree_four_thermal_class"]["dual_separator_pair"] = {
                        "separator": [first_separator[0], entry],
                        "determinant": str(determinant),
                    }
                    break
            if result["homogeneous_degree_four_thermal_class"]["no_nonzero_combination_in_image"]:
                assert "dual_separator_pair" in result["homogeneous_degree_four_thermal_class"]
    if rank == augmented_rank:
        dense = augmented.to_Matrix()
        solution, parameters = dense[:, :-1].gauss_jordan_solve(dense[:, -1])
        solution = solution.subs({parameter: 0 for parameter in parameters})
        source_vector = [
            sum(sp.Rational(vectors[i][j])*solution[i] for i in range(len(vectors)))
            for j in range(len(bases))
        ]
        candidate = defaultdict(Fraction)
        for c, basis in zip(source_vector, bases):
            for orbit, value in basis.items():
                candidate[orbit] += Fraction(c)*value
        result["candidate_orbit_coefficient"] = {
            word: str(c) for word, c in sorted(candidate.items()) if c}
    return result


def main():
    source_path = HERE / "source/arxiv-2204.11901v2/anc/Cfns.txt.gz"
    raw = gzip.decompress(source_path.read_bytes())
    saved_path = HERE / "boundary-physical-jet.json"
    saved = json.loads(saved_path.read_text())
    assert saved["source"]["sha256"] == hashlib.sha256(raw).hexdigest()
    basis = PHYSICAL.load_symbols(source_path, 5)[5]
    normal = {}
    for index, tensor in basis.items():
        result = defaultdict(Fraction)
        for word, coefficient in tensor.items():
            ALGEBRA.add_into(result, ALGEBRA.normal_word(word), coefficient)
        normal[index] = clean(result)
    tables = load_last_tables(raw)
    coordinates = saved["weight"]["6"]["constrained_basis_C_coordinates"]
    tails, images, leading = [], [], []
    for coordinate in coordinates:
        vector = {int(i): Fraction(c) for i, c in coordinate}
        current = []
        for table in tables:
            coefficient = defaultdict(Fraction)
            for (previous, index), value in table.items():
                if index in vector:
                    coefficient[previous] += value*vector[index]
            tensor = defaultdict(Fraction)
            for previous, value in coefficient.items():
                if value:
                    ALGEBRA.add_into(tensor, normal[previous], value)
            current.append(clean(tensor))
        tails.append(current)
        d, e, f = current
        image = defaultdict(Fraction)
        for word, value in f.items():
            image[0, word] += value
        for word, value in e.items():
            image[1, word] -= value
            image[2, word] += value
        images.append(clean(image))
        leading.append(ALGEBRA.leading(current))
    target = cdd_target()
    assert target and all(2 not in word for word in target)
    assert target == {tuple(1-a for a in word): c for word, c in target.items()}
    target_image = {(0, word): value for word, value in target.items()}
    image_matrix, image_rows = matrix(images)
    augmented, _ = matrix(images+[target_image])
    rank = image_matrix.rank()
    augmented_rank = augmented.rank()
    assert rank == saved["weight"]["6"]["first_jet_rank_by_minimum_retained_length"]["5"]
    member = augmented_rank == rank
    leading_matrix, _ = matrix(leading)
    leading_kernel = ALGEBRA.primitive_rows(leading_matrix.nullspace())
    reduced = []
    for vector in leading_kernel:
        image = defaultdict(Fraction)
        for coefficient, column in zip(vector, images):
            if coefficient:
                ALGEBRA.add_into(image, column, coefficient)
        reduced.append(clean(image))
    log_ranks = {}
    for k in range(6):
        projected = []
        for column in reduced:
            projected.append({
                (degree, word[:-k] if k else word): value
                for (degree, word), value in column.items()
                if (word[-k:] == (2,)*k if k else True)
                and 2 not in (word[:-k] if k else word)
            })
        log_ranks[str(k)] = matrix(projected)[0].rank()
    nonconstant_log = [{key: c for key, c in column.items() if 2 in key[1]}
                      for column in reduced]
    forbidden_rank = matrix(nonconstant_log)[0].rank()
    record = {
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "saved_subspace_sha256": hashlib.sha256(saved_path.read_bytes()).hexdigest(),
        "scope": "Maximal weight-five first-v CDD jet membership in the published C6 S3/final-def image; not a QFT proof of C-space membership",
        "target": "u(1-u) delta F1 = C(X^4 S+S X^4-2 X^2 S X^2)/2, X=B-U, S=U+B",
        "target_symbol": [[list(word), str(c)] for word, c in sorted(target.items())],
        "target_has_no_log_v": True,
        "target_leading_boundary_zero": True,
        "C6_constrained_dimension": len(images),
        "maximal_jet_image_rank": rank,
        "augmented_rank_with_target": augmented_rank,
        "target_is_member": member,
        "leading_zero_dimension": len(leading_kernel),
        "leading_zero_log_degree_image_rank": log_ranks,
        "leading_zero_nonconstant_log_image_rank": forbidden_rank,
        "C6_space_recomputed": False,
        "method": "Reuse saved C6 vectors; apply only last-entry MC4/5/6_6 tables to leading C5 symbols; exact rational image rank",
    }
    second = {(0, word): c for word, c in cdd_target(True).items()}
    record["primary_prefix_only_test"] = primary_prefix_comparison(target_image, second)
    if member:
        joined, rows = matrix(images+[target_image])
        rref, _ = joined.rref()
        solution = rref.to_Matrix()[:len(images), -1]
        record["target_coordinates"] = [str(c) for c in solution]
    else:
        # A single exact dual separator is retained for reproducible exclusion.
        left_kernel = image_matrix.transpose().nullspace().to_Matrix()
        target_column = sp.Matrix([sp.Rational(target_image.get(key, 0)) for key in image_rows])
        for row in left_kernel.tolist():
            value = (sp.Matrix([row])*target_column)[0]
            if value:
                record["image_separator"] = {
                    "rows": [[degree, list(word), str(c)]
                             for (degree, word), c in zip(image_rows, row) if c],
                    "target_value": str(value),
                }
                break
        assert "image_separator" in record
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    prefix = record["primary_prefix_only_test"]
    print({
        "C6_image_rank": rank, "C6_augmented_rank": augmented_rank,
        "minimal_prefix_space_dimension": prefix["prefix_constrained_dimension"],
        "minimal_prefix_image_rank": prefix["maximal_jet_image_rank"],
        "quartic_thermal_augmented_rank": prefix["homogeneous_degree_four_thermal_class"]["image_plus_both_targets_rank"],
        "quartic_thermal_class_excluded": prefix["homogeneous_degree_four_thermal_class"]["no_nonzero_combination_in_image"],
    })


if __name__ == "__main__":
    main()
