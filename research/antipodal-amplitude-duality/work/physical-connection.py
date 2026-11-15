# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Extract two-loop scalar connections from pre-duality integrated formulas.

Sources and normalization are documented in physical-connection.md.
Run with uv; output is a sparse exact connection and pairing in JSON.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

import sympy as sp


def add(*symbols):
    result = defaultdict(Q)
    for symbol in symbols:
        for word, coefficient in symbol.items():
            result[word] += coefficient
    return {word: value for word, value in result.items() if value}


def scale(symbol, coefficient):
    return {word: value * coefficient for word, value in symbol.items() if value * coefficient}


def tensor(*letters):
    result = {(): Q(1)}
    for letter in letters:
        result = {
            prefix + (index,): coefficient * entry
            for prefix, coefficient in result.items()
            for index, entry in enumerate(letter)
            if entry
        }
    return result


@lru_cache(None)
def word_shuffle(left, right):
    if not left:
        return (right,)
    if not right:
        return (left,)
    return tuple((left[0],) + word for word in word_shuffle(left[1:], right)) + tuple(
        (right[0],) + word for word in word_shuffle(left, right[1:])
    )


def multiply(left, right):
    result = defaultdict(Q)
    for a, ca in left.items():
        for b, cb in right.items():
            for word in word_shuffle(a, b):
                result[word] += ca * cb
    return {word: value for word, value in result.items() if value}


def power(symbol, n):
    result = {(): Q(1)}
    for _ in range(n):
        result = multiply(result, symbol)
    return result


def vector(*terms):
    return tuple(sum(Q(c) * basis[index][j] for index, c in terms) for j in range(6))


basis = tuple(tuple(Q(int(i == j)) for j in range(6)) for i in range(6))
u = tuple(vector(*[(j, Q(-1, 2)) for j in range(3) if j != i]) for i in range(3))


def li(n, z, one_minus_z):
    return scale(tensor(one_minus_z, *([z] * (n - 1))), -1)


def j4(z, one_minus_z):
    log = tensor(z)
    return add(
        li(4, z, one_minus_z),
        scale(multiply(log, li(3, z, one_minus_z)), -1),
        scale(multiply(power(log, 2), li(2, z, one_minus_z)), Q(1, 2)),
        scale(multiply(power(log, 3), li(1, z, one_minus_z)), Q(-1, 6)),
        scale(power(log, 4), Q(-1, 48)),
    )


def gsvv_l4(i):
    # At phi(U), x_i^+=x_i^-=-d_i. Constants in logarithms have no symbol.
    x = basis[i + 3]
    inverse_x = tuple(-v for v in x)
    one_minus_x = tuple(-v for v in u[i])
    one_minus_inverse = tuple(-v - d for v, d in zip(u[i], x))
    log_product = scale(tensor(x), 2)
    result = scale(power(log_product, 4), Q(1, 384))
    factorial = 1
    for m in range(4):
        if m:
            factorial *= m
        n = 4 - m
        twice_ell = add(li(n, x, one_minus_x), scale(li(n, inverse_x, one_minus_inverse), -(-1) ** n))
        result = add(result, scale(multiply(power(log_product, m), twice_ell), Q((-1) ** m, 2**m * factorial)))
    return result


def physical_symbols():
    amplitude_dilog = {}
    amplitude_li4 = {}
    ff_dilog = {}
    ff_li4 = {}
    ff_j4 = {}
    log_four = {}
    log_square = {}
    for i in range(3):
        # 1+a_i=d_j*d_k, j,k different from i.
        one_plus_a = vector(*[(j + 3, 1) for j in range(3) if j != i])
        amplitude_dilog = add(amplitude_dilog, li(2, basis[i], one_plus_a))
        amplitude_li4 = add(amplitude_li4, li(4, basis[i], one_plus_a))
        one_plus_d = tuple(-v for v in u[i])
        ff_dilog = add(ff_dilog, li(2, basis[i + 3], one_plus_d))
        ff_li4 = add(ff_li4, li(4, basis[i + 3], one_plus_d))
        z = tuple(-v for v in basis[i])
        one_minus_z = tuple(v - a for v, a in zip(one_plus_a, basis[i]))
        ff_j4 = add(ff_j4, j4(z, one_minus_z))
        log_four = add(log_four, power(tensor(u[i]), 4))
        log_square = add(log_square, power(tensor(u[i]), 2))
    gsvv_remainder = add(
        *(gsvv_l4(i) for i in range(3)),
        scale(amplitude_li4, Q(-1, 2)),
        scale(power(amplitude_dilog, 2), Q(-1, 8)),
    )
    amplitude = add(scale(gsvv_remainder, 4), scale(power(amplitude_dilog, 2), Q(1, 2)))
    log_product = add(*(tensor(log) for log in u))
    ff_remainder = add(
        scale(ff_j4, -2),
        scale(ff_li4, -8),
        scale(log_four, Q(-1, 3)),
        scale(power(log_product, 4), Q(-1, 24)),
        scale(power(ff_dilog, 2), -2),
        scale(power(log_square, 2), Q(1, 2)),
    )
    ff_one = scale(ff_dilog, 2)
    form_factor = add(ff_remainder, scale(power(ff_one, 2), Q(1, 2)))
    log_cross = add(*(multiply(tensor(u[i]), tensor(u[(i + 1) % 3])) for i in range(3)))
    minimal_one = add(ff_one, log_square, scale(log_cross, -1))
    minimal_form_factor = add(ff_remainder, scale(power(minimal_one, 2), Q(1, 2)))
    return amplitude, form_factor, minimal_form_factor


def residue(symbol, letter):
    return {word[:-1]: coefficient for word, coefficient in symbol.items() if word and word[-1] == letter}


def sympy_matrix(rows, columns):
    return sp.Matrix([[sp.Rational(row.get(word, 0)) for word in columns] for row in rows])


def module(symbol):
    weight = len(next(iter(symbol)))
    states = {weight: [symbol]}
    for k in range(weight - 1, -1, -1):
        candidates = [residue(state, letter) for state in states[k + 1] for letter in range(6)]
        candidates = [candidate for candidate in candidates if candidate]
        words = sorted(set().union(*(candidate.keys() for candidate in candidates)))
        independent = sympy_matrix(candidates, words).T.rref()[1]
        states[k] = []
        for index in independent:
            candidate = candidates[index]
            leading = candidate[min(candidate)]
            states[k].append(scale(candidate, 1 / leading))
    dimensions = [len(states[k]) for k in range(weight + 1)]
    offsets = [sum(dimensions[:k]) for k in range(weight + 1)]
    size = sum(dimensions)
    matrices = [sp.zeros(size) for _ in range(6)]
    for k in range(1, weight + 1):
        words = sorted(set().union(*(state.keys() for state in states[k - 1])))
        base = sympy_matrix(states[k - 1], words)
        columns = base.rref()[1]
        inverse = base[:, columns].inv()
        coordinate_words = [words[index] for index in columns]
        for i, state in enumerate(states[k]):
            for letter in range(6):
                target = residue(state, letter)
                coordinates = sympy_matrix([target], coordinate_words) * inverse
                if coordinates * base != sympy_matrix([target], words):
                    raise ValueError("Differential residue left the proposed module")
                for j, value in enumerate(coordinates):
                    matrices[letter][offsets[k] + i, offsets[k - 1] + j] = value
    return matrices, dimensions


def dual_pairing(amplitude, form_factor):
    size = amplitude[0].rows
    start = sp.eye(size)[:, 0]
    finish = sp.eye(size)[:, -1]
    columns_f = [start]
    columns_a = [finish]
    frontier = [(start, finish)]
    while frontier:
        next_frontier = []
        for vector_f, vector_a in frontier:
            for m, n in zip(amplitude, form_factor):
                candidate_f = n * vector_f
                candidate_a = -m.T * vector_a
                if not candidate_f:
                    continue
                trial = sp.Matrix.hstack(*columns_f, candidate_f)
                if trial.rank() > len(columns_f):
                    columns_f.append(candidate_f)
                    columns_a.append(candidate_a)
                    next_frontier.append((candidate_f, candidate_a))
        frontier = next_frontier
    if len(columns_f) != size:
        raise ValueError("Form-factor realization is not reachable")
    pairing = sp.Matrix.hstack(*columns_a) * sp.Matrix.hstack(*columns_f).inv()
    identities = all(m.T * pairing + pairing * n == sp.zeros(size) for m, n in zip(amplitude, form_factor))
    boundary = pairing * start == finish and start.T * pairing == finish.T
    return pairing, identities, boundary


def sparse(matrix):
    return [[i, j, str(matrix[i, j])] for i, j in product(range(matrix.rows), range(matrix.cols)) if matrix[i, j]]


if __name__ == "__main__":
    amplitude, form_factor, minimal = physical_symbols()
    ma, da = module(amplitude)
    mf, df = module(form_factor)
    _, dm = module(minimal)
    c, connection_ok, boundary_ok = dual_pairing(ma, mf)
    result = {
        "letter_order": ["a", "b", "c", "d", "e", "f"],
        "state_order": "ascending weight; independent residue basis",
        "symbol_word_count": {"amplitude": len(amplitude), "form_factor": len(form_factor), "minimal_subtraction_form_factor": len(minimal)},
        "module_dimension_by_weight": {"amplitude": da, "form_factor": df, "minimal_subtraction_form_factor": dm},
        "constant_dual_connection_identity": connection_ok,
        "scalar_boundary_exchange_identity": boundary_ok,
        "pairing_determinant": str(c.det()),
        "pairing_sparse": sparse(c),
        "amplitude_residue_matrix_sparse": {letter: sparse(matrix) for letter, matrix in zip("abcdef", ma)},
        "form_factor_residue_matrix_sparse": {letter: sparse(matrix) for letter, matrix in zip("abcdef", mf)},
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if "sparse" not in key}, indent=2))
