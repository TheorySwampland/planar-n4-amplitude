"""Exact necessary coefficient system for the 80-function weighted ansatz.

The algebraic coefficient functions are specialized at one rational point.
Pure functions remain formal compressed coproduct coordinates: their numerical
values are never evaluated. A consistent specialization still requires a full
symbolic differential verification before it establishes a function identity.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "product-fit-system.json"
MAX_DEGREE = 3
ZERO = (0, 0, 0)
UNITS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def clean(vector):
    return {key: value for key, value in vector.items() if value}


def jadd(*terms):
    out = defaultdict(Q)
    for scalar, jet in terms:
        for power, value in jet.items():
            out[power] += scalar * value
    return clean(out)


def jmul(a, b):
    out = defaultdict(Q)
    for pa, ca in a.items():
        for pb, cb in b.items():
            power = tuple(x + y for x, y in zip(pa, pb))
            if sum(power) <= MAX_DEGREE:
                out[power] += ca * cb
    return clean(out)


def jconst(value):
    return {ZERO: Q(value)} if value else {}


def jpower(jet, exponent, constant):
    """A rational-power jet with the exact chosen constant already supplied."""
    center = jet[ZERO]
    fluctuation = jadd((1 / center, jet), (-1, jconst(1)))
    power = jconst(1)
    binomial = Q(1)
    result = jconst(constant)
    for n in range(1, MAX_DEGREE + 1):
        power = jmul(power, fluctuation)
        binomial *= (exponent - n + 1) / n
        result = jadd((1, result), (constant * binomial, power))
    return result


def jinv(jet):
    return jpower(jet, Q(-1), 1 / jet[ZERO])


def jdiff(jet, direction):
    out = {}
    for power, value in jet.items():
        if power[direction]:
            reduced = list(power)
            reduced[direction] -= 1
            out[tuple(reduced)] = power[direction] * value
    return out


def state_add(*terms):
    out = {}
    for scalar, state in terms:
        for word, jet in state.items():
            out[word] = jadd((1, out.get(word, {})), (scalar, jet))
    return {word: jet for word, jet in out.items() if jet}


def state_multiply(jet, state):
    return {word: value for word, coefficient in state.items()
            if (value := jmul(jet, coefficient))}


def vector_add(*terms):
    out = defaultdict(Q)
    for scalar, vector in terms:
        for key, value in vector.items():
            out[key] += scalar * value
    return clean(out)


def build_operators(point):
    coordinate = [{ZERO: value, UNITS[i]: Q(1)} for i, value in enumerate(point)]
    u, v, w = coordinate
    one = jconst(1)
    epsilon = jadd((1, one), (-1, u), (-1, v), (-1, w))
    delta = jadd((1, jmul(epsilon, epsilon)), (-4, jmul(jmul(u, v), w)))
    d0 = delta[ZERO]
    rn, rd = isqrt(d0.numerator), isqrt(d0.denominator)
    assert rn * rn == d0.numerator and rd * rd == d0.denominator
    root = Q(rn, rd)
    inverse_root = jpower(delta, Q(-1, 2), 1 / root)
    inverse_coordinate = [jinv(x) for x in coordinate]
    inverse_complement = [jinv(jadd((1, one), (-1, x))) for x in coordinate]
    dlog = []
    for i in range(3):
        row = [{} for _ in range(9)]
        row[i] = inverse_coordinate[i]
        row[i + 3] = jadd((-1, inverse_complement[i]))
        for j in range(3):
            if i == j:
                row[j + 6] = jmul(jmul(epsilon, inverse_coordinate[i]), inverse_root)
            else:
                k = 3 - i - j
                numerator = jadd((1, epsilon), (2, coordinate[k]))
                row[j + 6] = jmul(jmul(numerator, inverse_complement[i]), inverse_root)
        dlog.append(row)

    def theta(state, direction):
        out = {}
        for word, coefficient in state.items():
            derivative = jdiff(coefficient, direction)
            if derivative:
                out[word] = jadd((1, out.get(word, {})), (1, derivative))
            for letter, entry in enumerate(dlog[direction]):
                if entry:
                    new_word = word + (letter,)
                    term = jmul(coefficient, entry)
                    out[new_word] = jadd((1, out.get(new_word, {})), (1, term))
        return state_multiply(coordinate[direction], out)

    @lru_cache(None)
    def euler(power):
        if power == ZERO:
            return {(): inverse_root}
        i = next(i for i, n in enumerate(power) if n)
        previous = list(power)
        previous[i] -= 1
        return theta(euler(tuple(previous)), i)

    def operator(terms):
        out = {}
        for coefficient, power in terms:
            out = state_add((1, out), (1, state_multiply(coefficient, euler(power))))
        return {word: jet[ZERO] for word, jet in out.items() if jet.get(ZERO)}

    def constant(value):
        return jconst(value)

    d0_terms = [
        (jadd((1, u), (-1, one)), (2, 1, 0)),
        (jadd((1, one), (-1, v)), (1, 2, 0)),
        (jadd((1, u), (-1, v)), (1, 1, 1)),
        (jadd((2, u), (-2, v)), (1, 1, 0)),
        (u, (0, 1, 0)), (u, (0, 1, 1)),
        (jadd((-1, v)), (1, 0, 0)), (jadd((-1, v)), (1, 0, 1)),
    ]
    lw_terms = [(jadd((1, one), (-1, w)), (0, 0, 2))]
    lw_terms += [(jadd((-1, w)), power) for power in
                 [(1, 0, 1), (0, 1, 1), (1, 1, 0), (1, 0, 0), (0, 1, 0), ZERO]]
    lw_terms.append((jadd((-2, w)), (0, 0, 1)))
    ds_terms = [(jadd((1, one), (-1, v)), (1, 1, 0)),
                (jadd((-1, v)), (1, 0, 0)), (jadd((-1, v)), (1, 0, 1))]
    k_terms = [(jadd((1, one), (-1, u), (-1, v)), (1, 1, 0)),
               (jadd((-1, v)), (1, 0, 0)), (jadd((-1, v)), (1, 0, 1)),
               (jadd((-1, u)), (0, 1, 0)), (jadd((-1, u)), (0, 1, 1))]
    dt_terms = k_terms + [(one, (1, 1, 0))]
    kc_terms = []
    for coefficient, power in k_terms:
        for increment in [ZERO, UNITS[0], UNITS[1]]:
            kc_terms.append((coefficient, tuple(a + b for a, b in zip(power, increment))))
    operators = {
        "Lw": operator(lw_terms), "D0": operator(d0_terms),
        "Ds": operator(ds_terms), "Dt": operator(dt_terms),
        "KC": operator(kc_terms), "W": operator([(one, UNITS[2])]),
    }
    return operators, root


def eliminate(rows, column_count):
    """Exact row reduction retaining a sparse left certificate for each pivot."""
    pivots = {}
    contradictions = []
    for row_index, row in enumerate(rows):
        vector = {int(k): Q(v) for k, v in row["A"]}
        right = [Q(v) for v in row["rhs"]]
        relation = {row_index: Q(1)}
        while vector:
            pivot = min(vector)
            lead = vector[pivot]
            if pivot not in pivots:
                vector = {k: v / lead for k, v in vector.items()}
                right = [v / lead for v in right]
                relation = {k: v / lead for k, v in relation.items()}
                pivots[pivot] = (vector, right, relation)
                break
            old_vector, old_right, old_relation = pivots[pivot]
            vector = vector_add((1, vector), (-lead, old_vector))
            right = [a - lead * b for a, b in zip(right, old_right)]
            relation = vector_add((1, relation), (-lead, old_relation))
        else:
            if any(right) and not all(any(Q(c["rhs"][case]) for c in contradictions) for case in range(2)):
                contradictions.append({
                    "source_row": row_index,
                    "rhs": [str(v) for v in right],
                    "left_certificate": [[k, str(v)] for k, v in sorted(relation.items())],
                })
    result = {"coefficient_rank": len(pivots), "contradiction": contradictions}
    if not contradictions:
        free = sorted(set(range(column_count)) - set(pivots))
        solutions = []
        for case in range(2):
            answer = [Q(0)] * column_count
            for pivot in sorted(pivots, reverse=True):
                vector, right, _ = pivots[pivot]
                answer[pivot] = right[case] - sum(v * answer[k] for k, v in vector.items() if k != pivot)
            solutions.append([str(v) for v in answer])
        kernel = []
        for column in free:
            answer = [Q(0)] * column_count
            answer[column] = Q(1)
            for pivot in sorted(pivots, reverse=True):
                vector, _, _ = pivots[pivot]
                answer[pivot] = -sum(v * answer[k] for k, v in vector.items() if k != pivot)
            kernel.append([str(v) for v in answer])
        result.update({"free_columns": free, "particular": solutions, "kernel": kernel})
    return result


def main():
    start = time.monotonic()
    data = json.loads(SOURCE.read_text())
    labels = ["u", "v", "w", "1-u", "1-v", "1-w", "yu", "yv", "yw"]
    matrix = [defaultdict(dict) for _ in labels]
    for letter, entries in data["matrix"].items():
        for row, col, coefficient in entries:
            matrix[labels.index(letter)][row][col] = Q(coefficient)
    normal = {item["expression"]: {i: Q(v) for i, v in item["coordinates"]}
              for item in data["closure_normal_form"]}

    def lookup(expression):
        if expression in normal:
            return normal[expression]
        reversed_product = "*".join(reversed(expression.split("*")))
        return normal[reversed_product]

    @lru_cache(None)
    def descend(index, word):
        if not word:
            return {index: Q(1)}
        out = defaultdict(Q)
        for lower, coefficient in matrix[word[0]].get(index, {}).items():
            for target, value in descend(lower, word[1:]).items():
                out[target] += coefficient * value
        return clean(out)

    def apply_operator(operator, vector):
        out = defaultdict(Q)
        for word, coefficient in operator.items():
            for index, source_value in vector.items():
                for target, value in descend(index, word).items():
                    out[target] += coefficient * source_value * value
        return clean(out)

    point = (Q(1, 4), Q(1, 5), Q(7, 25))
    operators, root = build_operators(point)
    print("Universal operator words", {name: len(op) for name, op in operators.items()},
          "seconds", round(time.monotonic() - start, 3), flush=True)
    h00 = vector_add((-Q(1, 4), lookup("G[5,49]")),
                     (Q(1, 4), lookup("G[5,53]")), (Q(1, 4), lookup("G[5,54]")))
    j02 = vector_add((Q(1, 4), lookup("G[5,49]")))
    j11 = vector_add((Q(1, 4), lookup("G[5,49]")),
                     (Q(1, 4), lookup("G[5,51]")), (-Q(1, 4), lookup("G[5,50]")))
    z2phi = lookup("G[3,13]*Z[2]")
    j01 = vector_add((-Q(1, 2), lookup("G[4,26]")))
    zero_seed = vector_add((1, apply_operator(operators["D0"], h00)),
                           (-1, apply_operator(operators["KC"], j01)))
    zero_source_free = apply_operator(operators["Lw"], h00)
    assert not zero_seed and not zero_source_free, (zero_seed, zero_source_free)
    print("New compressed differential engine: physical seed identities exact", flush=True)
    source_d10 = vector_add(
        (1, apply_operator(operators["KC"], vector_add((1, j11), (1, z2phi)))),
        (-1, apply_operator(operators["D0"], h00)),
        (-1, apply_operator(operators["Ds"], h00)),
    )
    source_d01 = vector_add(
        (1, apply_operator(operators["KC"], vector_add((2, j02), (2, z2phi)))),
        (-1, apply_operator(operators["Dt"], h00)),
    )
    source_l10 = vector_add((-1, apply_operator(operators["W"], h00)))
    right = {"Lw": (source_l10, {}), "D0": (source_d10, source_d01)}
    rows = []
    for name in ("Lw", "D0"):
        columns = []
        for column, generator in enumerate(data["generator"]):
            vector = {i: Q(v) for i, v in generator["coordinates"]}
            columns.append(apply_operator(operators[name], vector))
        targets = sorted(set().union(*(set(col) for col in columns),
                                      *(set(rhs) for rhs in right[name])))
        for target in targets:
            rows.append({"operator": name, "basis_global": target,
                         "basis": data["basis"][target]["expression"],
                         "weight": data["basis"][target]["weight"],
                         "A": [[i, str(col[target])] for i, col in enumerate(columns) if col.get(target)],
                         "rhs": [str(rhs.get(target, 0)) for rhs in right[name]]})
        print(name, "rows", len(targets), "seconds", round(time.monotonic() - start, 3), flush=True)
    metadata = {"point": [str(x) for x in point], "root": str(root),
                "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
                "column": [{"id": g["id"], "expression": g["expression"]} for g in data["generator"]],
                "scope": "Exact specialization of algebraic differential coefficients; no pure-function values evaluated",
                "row": rows}
    (HERE / "product-fit-matrix.json").write_text(json.dumps(metadata, indent=2) + "\n")
    result = eliminate(rows, len(data["generator"]))
    zero_columns = [i for i in range(len(data["generator"]))
                    if all(i not in dict(row["A"]) for row in rows)]
    result.update({"row_count": len(rows), "column_count": len(data["generator"]),
                   "point": metadata["point"], "root": str(root),
                   "physical_seed_residuals": [0, 0],
                   "zero_columns": zero_columns,
                   "individual_augmented_rank": [result["coefficient_rank"]
                       + int(any(Q(c["rhs"][case]) for c in result["contradiction"]))
                       for case in range(2)],
                   "matrix_sha256": sha256((HERE / "product-fit-matrix.json").read_bytes()).hexdigest(),
                   "system_sha256": metadata["source_sha256"],
                   "elapsed_seconds": time.monotonic() - start})
    (HERE / "product-fit-result.json").write_text(json.dumps(result, indent=2) + "\n")
    print("RESULT", {k: v for k, v in result.items()
                     if k not in ("particular", "kernel", "contradiction")},
          "contradictions", len(result["contradiction"]), flush=True)


if __name__ == "__main__":
    main()
