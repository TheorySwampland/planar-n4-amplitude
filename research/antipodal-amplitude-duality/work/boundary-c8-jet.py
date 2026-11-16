# /// script
# dependencies = ["python-flint==0.9.0", "numpy==2.4.3"]
# ///
"""Compressed modular boundary maps on the primary weight-eight C space.

All 1495 source columns are retained. Symbol-row bases consist of actual
word-coefficient rows, selected by transpose pivots, not modular row mixtures.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb
from pathlib import Path
import argparse
import gc
import gzip
import hashlib
import importlib.util
import json
import pickle
import resource
import sys
import time

import numpy as np
from flint import nmod_mat


HERE = Path(__file__).resolve().parent
COUNTS = {0: 1, 1: 3, 2: 9, 3: 22, 4: 52, 5: 122, 6: 284, 7: 654, 8: 1495}
NORMAL = ((1, -1, -1), (-1, -1, 1), (-1, 1, -1),
          (-1, 1, 0), (0, 0, -1), (1, -1, 0))
QSING = (-1, 1, -1, 0, -1, 0)
RCOEF = ((0, 0, 0, 0, 0, 1), (1, 1, -1, 0, -1, 0),
         (0, 0, 0, 0, 1, 0))


def source_hash(path):
    path = Path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    digest = hashlib.sha256()
    with opener(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024*1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canon(weight):
    return [tuple(word)+(2,)*k for k in range(weight+1)
            for word in product((0, 1), repeat=weight-k)]


def all_canon(weight):
    return [word for n in range(weight+1) for word in canon(n)]


class Field:
    def __init__(self, prime):
        self.p = prime
        self.inverse = [0, 1]+[0]*(prime-2)
        for i in range(2, prime):
            self.inverse[i] = -(prime//i)*self.inverse[prime % i] % prime
        self.max_inner_dimension = 0

    def scalar(self, value):
        denominator = value.denominator % self.p
        if not denominator:
            raise ValueError("Prime divides a primary coefficient denominator")
        return value.numerator % self.p * self.inverse[denominator] % self.p

    def dense(self, sparse, rows, columns):
        matrix = np.zeros((rows, columns), dtype=np.int64)
        for row, values in sparse.items():
            for column, value in values.items():
                matrix[row-1, column-1] = self.scalar(value)
        return matrix

    def mul(self, left, right):
        assert left.shape[1] == right.shape[0]
        self.max_inner_dimension = max(self.max_inner_dimension, left.shape[1])
        # Every product and partial sum is an exactly representable integer.
        assert left.shape[1]*(self.p-1)**2 < 2**53
        value = np.asarray(left, dtype=np.float64) @ np.asarray(right, dtype=np.float64)
        return np.remainder(value, self.p).astype(np.int64)

    def flint(self, matrix):
        return nmod_mat(matrix.shape[0], matrix.shape[1],
                        matrix.reshape(-1).tolist(), self.p)

    def rank(self, matrix):
        if not matrix.shape[0]:
            return 0
        return self.flint(matrix).rank()

    def original_row_basis(self, matrix):
        echelon, rank = self.flint(matrix.T.copy()).rref()
        pivots = []
        for row in echelon.tolist()[:rank]:
            pivots.append(next(j for j, value in enumerate(row) if value))
        assert len(pivots) == rank
        return matrix[pivots, :].copy(), pivots

    def nullspace(self, matrix):
        null, nullity = self.flint(matrix).nullspace()
        basis = np.fromiter((int(null[i, j]) for i in range(matrix.shape[1])
                             for j in range(nullity)), dtype=np.int64,
                            count=matrix.shape[1]*nullity)
        return basis.reshape(matrix.shape[1], nullity), matrix.shape[1]-nullity


def combination(matrices, coefficients, prime):
    result = np.zeros_like(matrices[0])
    for matrix, coefficient in zip(matrices, coefficients):
        if coefficient:
            result += coefficient*matrix
    return result % prime


def leading_step(previous, matrices, weight, field):
    old_words = canon(weight-1)
    old_index = {word: i for i, word in enumerate(old_words)}
    new_words = canon(weight)
    maps = [field.mul(previous, combination(matrices,
                                           [row[a] for row in NORMAL], field.p))
            for a in range(3)]
    result = np.vstack([maps[word[-1]][old_index[word[:-1]]]
                        for word in new_words])
    return result


def jet_step(previous, normal_previous, matrices, weight, field):
    old_words = all_canon(weight-2) if weight >= 2 else []
    words = all_canon(weight-1)
    index = {word: i for i, word in enumerate(words)}
    result = np.zeros((3, len(words), COUNTS[weight]), dtype=np.int64)
    singular = combination(matrices, QSING, field.p)
    for degree in range(3):
        if old_words:
            result[degree, :len(old_words)] = field.mul(previous[degree], singular)
    top_words = canon(weight-1)
    top_index = [index[word] for word in top_words]
    maximal = []
    for degree in range(3):
        regular = field.mul(normal_previous,
                            combination(matrices, RCOEF[degree], field.p))
        result[degree, top_index] += regular
        maximal.append(regular)
    result %= field.p
    # Solve J_k+J_(k+1)=forcing_k, for each HPL word and each u degree.
    for hpl_length in range(weight):
        for hpl_word in product((0, 1), repeat=hpl_length):
            for k in range(weight-2-hpl_length, -1, -1):
                row = index[tuple(hpl_word)+(2,)*k]
                next_row = index[tuple(hpl_word)+(2,)*(k+1)]
                result[:, row] = (result[:, row]-result[:, next_row]) % field.p
    return result, np.vstack(maximal)


def matrix_hash(matrix):
    return hashlib.sha256(memoryview(np.ascontiguousarray(matrix)).cast("B")).hexdigest()


@cache
def expanded_normal(word):
    if not word:
        return {(): 1}
    result = defaultdict(int)
    for prefix, coefficient in expanded_normal(word[:-1]).items():
        for letter, value in enumerate(NORMAL[word[-1]]):
            if value:
                result[prefix+(letter,)] += coefficient*value
    return dict(result)


def check_direct_word_map(weight, normal, jet, field, source):
    """Compare compressed rows with the independent explicit-word jet formula."""
    normal_index = {word: i for i, word in enumerate(canon(weight))}
    jet_index = {word: i for i, word in enumerate(all_canon(weight-1))}
    normal_reference = np.zeros_like(normal)
    jet_reference = np.zeros_like(jet)
    for column, tensor in source[str(weight)].items():
        column = int(column)-1
        for raw_word, value in tensor:
            word = tuple("abcdef".index(letter) for letter in raw_word)
            value = field.scalar(Fraction(value))
            for image, c in expanded_normal(word).items():
                if image in normal_index:
                    normal_reference[normal_index[image], column] += value*c
            singular_scale = 1
            for removed in range(len(word)):
                last = word[-removed-1]
                prefix = word[:len(word)-removed-1]
                for image, c in expanded_normal(prefix).items():
                    trailing = 0
                    for letter in reversed(image):
                        if letter != 2:
                            break
                        trailing += 1
                    for derivative in range(trailing+1):
                        target = image[:-derivative] if derivative else image
                        if target not in jet_index:
                            continue
                        coefficient = (value*c*singular_scale*(-1)**derivative
                                       *comb(removed+derivative, derivative))
                        for degree in range(3):
                            if RCOEF[degree][last]:
                                jet_reference[degree, jet_index[target], column] += (
                                    coefficient*RCOEF[degree][last])
                singular_scale *= QSING[last]
                if not singular_scale:
                    break
    assert np.array_equal(normal_reference % field.p, normal)
    assert np.array_equal(jet_reference % field.p, jet)
    return {"weight": weight, "all_source_columns": COUNTS[weight],
            "direct_word_normal_and_full_jet_match": True}


@cache
def shuffle_word(left, right):
    if not left:
        return {right: 1}
    if not right:
        return {left: 1}
    result = defaultdict(int)
    for word, coefficient in shuffle_word(left[1:], right).items():
        result[(left[0],)+word] += coefficient
    for word, coefficient in shuffle_word(left, right[1:]).items():
        result[(right[0],)+word] += coefficient
    return dict(result)


def thermal_cdd_targets():
    # (x-y)^2 times the three exchange-symmetric homogeneous quartics.
    polynomials = [
        {(6, 0): 1, (5, 1): -2, (4, 2): 1,
         (2, 4): 1, (1, 5): -2, (0, 6): 1},
        {(5, 1): 1, (4, 2): -2, (3, 3): 2, (2, 4): -2, (1, 5): 1},
        {(4, 2): 1, (3, 3): -2, (2, 4): 1},
    ]
    targets = []
    for polynomial in polynomials:
        primitive = defaultdict(int)
        for (a, b), coefficient in polynomial.items():
            for word in product((0, 1), repeat=7):
                # The slot a is S=U+B; all other slots are X=B-U.
                sign = (-1)**sum(letter == 0 for j, letter in enumerate(word) if j != a)
                primitive[word] += coefficient*sign
        result = defaultdict(int)
        for word, coefficient in primitive.items():
            if not coefficient:
                continue
            for cut in range(8):
                for image, multiplicity in shuffle_word(word[:cut], word[cut:][::-1]).items():
                    result[image] -= coefficient*multiplicity
        targets.append({word: Fraction(c, 2) for word, c in result.items() if c})
    return targets


def thermal_cdd_test(maximal, image, constraint_kernel, constraint_rank, field):
    tensors = thermal_cdd_targets()
    word_index = {word: i for i, word in enumerate(canon(7))}
    target = np.zeros((maximal.shape[0], 3), dtype=np.int64)
    for column, tensor in enumerate(tensors):
        for word, coefficient in tensor.items():
            target[word_index[word], column] = field.scalar(coefficient)
    base_rank = field.rank(image)
    target_rank = field.rank(target)
    individual_ranks = [field.rank(np.column_stack((image, target[:, j])))
                        for j in range(3)]
    combined_rank = field.rank(np.column_stack((image, target)))
    result = {
        "polynomial_basis": ["(x-y)^2*(x^4+y^4)",
                             "(x-y)^2*(x^3*y+x*y^3)", "(x-y)^2*x^2*y^2"],
        "normalization": "-1/2 C[sum_(a+b=6) h_ab X^a S X^b], X=B-U,S=U+B; polynomial u-degree zero and no log(v)",
        "target_symbols": [
            [["".join("UB"[a] for a in word), str(c)] for word, c in sorted(tensor.items())]
            for tensor in tensors
        ],
        "target_span_rank_mod_prime": target_rank,
        "image_rank_mod_prime": base_rank,
        "individual_augmented_image_rank_mod_prime": individual_ranks,
        "combined_augmented_image_rank_mod_prime": combined_rank,
        "individual_augmented_joint_rank_mod_prime": [constraint_rank+r for r in individual_ranks],
        "combined_augmented_joint_rank_mod_prime": constraint_rank+combined_rank,
        "conditional_rational_exclusion_of_entire_span": (
            constraint_rank+base_rank == 1251
            and target_rank == 3 and combined_rank == base_rank+3),
        "target_matrix_hash": matrix_hash(target),
        "qualification": "Augmented joint rank above the declared rational symbol rank certifies exclusion; equality only certifies modular membership.",
    }
    members = [j for j, rank in enumerate(individual_ranks) if rank == base_rank]
    if members:
        _, column_pivots = field.original_row_basis(image.T.copy())
        independent = image[:, column_pivots]
        augmented = np.column_stack((independent, target[:, members]))
        echelon, rank = field.flint(augmented).rref()
        assert rank == base_rank
        coefficients = np.fromiter(
            (int(echelon[i, base_rank+j]) for i in range(base_rank)
             for j in range(len(members))), dtype=np.int64,
            count=base_rank*len(members)).reshape(base_rank, len(members))
        candidate = field.mul(constraint_kernel[:, column_pivots], coefficients)
        assert np.array_equal(field.mul(maximal, candidate), target[:, members])
        result["modular_candidate_C_coordinates"] = {
            j: [[i+1, int(value)] for i, value in enumerate(candidate[:, column]) if value]
            for column, j in enumerate(members)
        }
    return result


def main():
    parser = argparse.ArgumentParser()
    source_dir = HERE/"source/arxiv-2204.11901v2/anc"
    parser.add_argument("--small-source", default=str(source_dir/"Cfns.txt.gz"))
    parser.add_argument("--c8-source", default=str(source_dir/"Ccop8.txt.gz"))
    parser.add_argument("--c8-cache", default="/tmp/boundary-C8-table.pkl")
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--max-weight", type=int, choices=(4, 6, 8), default=8)
    args = parser.parse_args()
    start = time.perf_counter()
    field = Field(args.prime)
    spec = importlib.util.spec_from_file_location("ctable", HERE/"boundary-c-table.py")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    small_names = [f"MC{last}_{weight}" for weight in range(1, min(7, args.max_weight)+1)
                   for last in range(1, 7)]
    small_names += [f"MC{symmetry}{weight}" for weight in (2, 4, 6)
                    if weight <= args.max_weight for symmetry in ("cyc", "flip")]
    sparse = helper.load_tables(args.small_source, small_names)
    matrices = {}
    symmetries = {}
    for weight in range(1, min(7, args.max_weight)+1):
        matrices[weight] = [field.dense(sparse.pop(f"MC{last}_{weight}"),
                                        COUNTS[weight-1], COUNTS[weight])
                            for last in range(1, 7)]
    for weight in (2, 4, 6):
        if weight <= args.max_weight:
            symmetries[weight] = [field.dense(sparse.pop(f"MC{name}{weight}"),
                                              COUNTS[weight], COUNTS[weight])
                                  for name in ("cyc", "flip")]
    del sparse
    if args.max_weight == 8:
        cache = Path(args.c8_cache)
        if cache.exists():
            with cache.open("rb") as stream:
                sparse = pickle.load(stream)
        else:
            sparse = helper.load_tables(args.c8_source,
                                         [f"MC{j}_8" for j in range(1, 7)]
                                         + ["MCcyc8", "MCflip8"])
        matrices[8] = [field.dense(sparse.pop(f"MC{last}_8"), COUNTS[7], COUNTS[8])
                       for last in range(1, 7)]
        symmetries[8] = [field.dense(sparse.pop(f"MC{name}8"), COUNTS[8], COUNTS[8])
                         for name in ("cyc", "flip")]
        del sparse
        gc.collect()
    print("tables loaded", round(time.perf_counter()-start, 2), flush=True)

    symbol_basis = np.ones((1, 1), dtype=np.int64)
    symbol_words = [()]
    normal = np.ones((1, 1), dtype=np.int64)
    jet = np.zeros((3, 0, 1), dtype=np.int64)
    output = {}
    selections = {}
    direct_validation = []
    reference = json.loads((HERE/"boundary-physical-constraint.json").read_text())["symbol_basis"]
    for weight in range(1, args.max_weight+1):
        previous_basis = symbol_basis
        previous_words = symbol_words
        products = [field.mul(previous_basis, m) for m in matrices[weight]]
        source = np.vstack(products)
        symbol_basis, pivots = field.original_row_basis(source)
        candidate_words = [word+(last,) for last in range(6) for word in previous_words]
        symbol_words = [candidate_words[i] for i in pivots]
        selections[weight] = {
            "symbol_rank": len(pivots), "candidate_rows": source.shape[0],
            "selected_source_rows": pivots,
            "selected_words": ["".join("abcdef"[a] for a in word) for word in symbol_words],
            "row_basis_hash": matrix_hash(symbol_basis),
        }
        new_jet, maximal = jet_step(jet, normal, matrices[weight], weight, field)
        normal = leading_step(normal, matrices[weight], weight, field)
        jet = new_jet
        if weight in (2, 4):
            direct_validation.append(check_direct_word_map(weight, normal, jet, field, reference))
        print("weight", weight, "symbol rank", len(pivots),
              "seconds", round(time.perf_counter()-start, 2), flush=True)
        if weight not in symmetries:
            continue
        identity = np.eye(COUNTS[weight], dtype=np.int64)
        constraints = np.vstack([
            *(field.mul(symbol_basis, (group-identity) % field.p)
              for group in symmetries[weight]),
            *products[:3],
        ])
        kernel, rank = field.nullspace(constraints)
        leading_rank = field.rank(field.mul(normal, kernel))
        maximal_image = field.mul(maximal, kernel)
        maximal_rank = field.rank(maximal_image)
        full_jet = jet.reshape(-1, COUNTS[weight])
        full_rank = field.rank(field.mul(full_jet, kernel))
        graded_ranks = {}
        words = all_canon(weight-1)
        for minimum in range(weight-1, -1, -1):
            indices = [i for i, word in enumerate(words) if len(word) >= minimum]
            restricted = jet[:, indices, :].reshape(-1, COUNTS[weight])
            graded_ranks[minimum] = field.rank(field.mul(restricted, kernel))
        leading_constraints = np.vstack((constraints, normal))
        leading_kernel, leading_constraint_rank = field.nullspace(leading_constraints)
        top_words = canon(weight-1)
        block_size = len(top_words)

        def logarithm_rows(powers):
            return [degree*block_size+i for degree in range(3)
                    for i, word in enumerate(top_words)
                    if word.count(2) in powers]

        logarithm_rank = {
            k: field.rank(field.mul(maximal[logarithm_rows({k})], leading_kernel))
            for k in range(weight)
        }
        loop = weight//2
        selected_logs = {loop-1, loop-2} if loop >= 2 else {0}
        selected_rank = field.rank(field.mul(
            maximal[logarithm_rows(selected_logs)], leading_kernel))
        higher_rows = logarithm_rows(set(range(loop, weight)))
        higher_rank = field.rank(field.mul(maximal[higher_rows], leading_kernel))
        loop_count_constraints = np.vstack((leading_constraints, maximal[higher_rows]))
        loop_count_kernel, loop_count_constraint_rank = field.nullspace(loop_count_constraints)
        selected_after_loop_count = field.rank(field.mul(
            maximal[logarithm_rows(selected_logs)], loop_count_kernel))
        tower_prefix = {
            cutoff: field.rank(field.mul(
                maximal[logarithm_rows(set(range(cutoff, loop)))], loop_count_kernel))
            for cutoff in range(loop-1, -1, -1)
        }
        record = {
            "source_columns_retained": COUNTS[weight],
            "symbol_rank_mod_prime": len(pivots),
            "period_kernel_dimension_mod_prime": COUNTS[weight]-len(pivots),
            "constraint_shape": list(constraints.shape),
            "constraint_rank_mod_prime": rank,
            "constrained_symbol_dimension_mod_prime": len(pivots)-rank,
            "leading_map_shape": list(normal.shape),
            "leading_rank_on_constraint_kernel": leading_rank,
            "maximal_jet_shape": list(maximal.shape),
            "maximal_jet_rank_on_constraint_kernel": maximal_rank,
            "full_jet_shape": list(full_jet.shape),
            "full_jet_rank_on_constraint_kernel": full_rank,
            "jet_rank_by_minimum_length": graded_ranks,
            "joint_maximal_rank": rank+maximal_rank,
            "joint_full_rank": rank+full_rank,
            "constraint_hash": matrix_hash(constraints),
            "maximal_jet_hash": matrix_hash(maximal),
            "full_jet_hash": matrix_hash(full_jet),
            "leading_hash": matrix_hash(normal),
            "injectivity_saturation_mod_prime": rank+full_rank == len(pivots),
            "leading_zero_projection": {
                "constraint_rank_mod_prime": leading_constraint_rank,
                "symbol_dimension_mod_prime": len(pivots)-leading_constraint_rank,
                "rank_by_log_power": logarithm_rank,
                "LL_NLL_log_power": sorted(selected_logs, reverse=True),
                "LL_NLL_rank": selected_rank,
                "LL_NLL_joint_rank_with_constraints": leading_constraint_rank+selected_rank,
                "higher_than_loop_count_rank": higher_rank,
                "after_loop_count_symbol_dimension_mod_prime": len(pivots)-loop_count_constraint_rank,
                "LL_NLL_rank_after_loop_count": selected_after_loop_count,
                "LL_NLL_joint_rank_after_loop_count": loop_count_constraint_rank+selected_after_loop_count,
                "tower_prefix_rank_after_loop_count": tower_prefix,
                "tower_prefix_joint_rank_after_loop_count": {
                    cutoff: loop_count_constraint_rank+r for cutoff, r in tower_prefix.items()
                },
                "constraint_hash": matrix_hash(leading_constraints),
            },
        }
        if weight == 8:
            record["homogeneous_degree_six_thermal_CDD"] = thermal_cdd_test(
                maximal, maximal_image, kernel, rank, field)
        if weight == 4:
            assert (len(pivots), len(pivots)-rank, leading_rank, maximal_rank, full_rank) == (48, 5, 5, 5, 5)
        if weight == 6:
            assert (len(pivots), len(pivots)-rank, leading_rank, maximal_rank, full_rank) == (246, 19, 17, 19, 19)
            assert [logarithm_rank[k] for k in range(3)] == [2, 2, 2]
        output[weight] = record
        print("boundary", weight, {
            "constraint_rank": rank,
            "constrained_dimension_mod_prime": len(pivots)-rank,
            "leading_rank": leading_rank,
            "maximal_jet_rank": maximal_rank,
            "full_jet_rank": full_rank,
            "tower_prefix_rank_after_loop_count": tower_prefix,
            **({"CDD_augmented_image_rank": record["homogeneous_degree_six_thermal_CDD"][
                "combined_augmented_image_rank_mod_prime"]} if weight == 8 else {}),
        }, flush=True)

    result = {
        "scope": "Compressed modular diagnostic on the primary C space with all source columns retained",
        "prime": args.prime,
        "source_hash": {
            "Cfns.txt": source_hash(args.small_source),
            **({"Ccop8.txt": source_hash(args.c8_source)} if args.max_weight == 8 else {}),
        },
        "method": "Literal symbol-row selection by transpose pivots; canonical HPL-word times log(v) rows; period-free full first-power recursion",
        "canonical_row": "A word in U,B followed by a string of L=log(v), coefficient with factorial-divided logarithm convention",
        "matrix_product": "Exact-integer float64 products followed by modular reduction; every partial sum is <2^53",
        "maximum_inner_dimension": field.max_inner_dimension,
        "maximum_integer_dot_bound": field.max_inner_dimension*(field.p-1)**2,
        "source_row_selection": selections,
        "direct_word_validation": direct_validation,
        "weight": output,
        "rational_injectivity_qualification": "A joint rank saturation proves rational injectivity only conditional on the corresponding rational symbol rank upper bound and the primary C-space containment; modular dimensions alone are not asserted exact over QQ",
        "seconds": time.perf_counter()-start,
        "max_rss_native": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "platform": sys.platform,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print({"complete": True, "seconds": result["seconds"],
           "max_rss_native": result["max_rss_native"]}, flush=True)


if __name__ == "__main__":
    main()
