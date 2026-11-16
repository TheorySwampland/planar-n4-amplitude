"""Appendix G and K1 adapters, with complete period-valued coproducts.

The stable normalization module key is shared with the parallel full-basis
adapter. Only weights at most five are constructed here.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
MODULE_KEY = "full_basis_normalization"
if MODULE_KEY not in sys.modules:
    spec = importlib.util.spec_from_file_location(
        MODULE_KEY, HERE / "full-basis-normalization.py")
    norm = importlib.util.module_from_spec(spec)
    sys.modules[MODULE_KEY] = norm
    spec.loader.exec_module(norm)
else:
    norm = sys.modules[MODULE_KEY]

Function = norm.Function
F1 = norm.F1
H1 = norm.H1
J1 = norm.J1
H = norm.H
phi = norm.phi
log = norm.log
z2, z3, z4 = norm.z2, norm.z3, norm.z4
variables = ("u", "v", "w")
LETTERS = ("u", "v", "w", "1-u", "1-v", "1-w", "yu", "yv", "yw")
ZERO = Function()


def complete_entries(entries):
    return {letter: entries.get(letter, ZERO) for letter in LETTERS}


@lru_cache(None)
def G_app_entries():
    """All nine weight-four cofunctions of the symmetric appendix G."""
    def y_component(a):
        b, c = (a + 1) % 3, (a + 2) % 3
        return (-2 * (sum(H((3, 1), i) for i in range(3))
                      - log[c] * H((2, 1), b) - log[b] * H((2, 1), c))
                + (sum(H(2, i) for i in range(3)) + log[b] * log[c])**2 / 2
                - log[b]**2 * log[c]**2 / 2 - 4 * z4)
    return complete_entries({"y" + variables[a]: y_component(a) for a in range(3)})


@lru_cache(None)
def G_app():
    return norm.coproduct_function(G_app_entries())


@lru_cache(None)
def K1_entries(a, b, c):
    """All nine cofunctions of K1(u_a,u_b,u_c), with 0=u,1=v,2=w."""
    if sorted((a, b, c)) != [0, 1, 2]:
        raise ValueError("K1 arguments must permute 0,1,2")

    def y_first(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return (-2 * sum(H((3, 1), i) for i in range(3))
                - 2 * (lb - lc) * H(3, a) + 2 * la * H(3, c)
                + 2 * lb * H((2, 1), c) + 2 * (la + lc) * H((2, 1), b)
                + (sum(H(2, i) for i in range(3)) - 2 * z2)**2 / 2
                + (la * (lb - lc) + lb * lc) * (H(2, a) + H(2, b) - 2 * z2)
                - (la * (lb + lc) - lb * lc) * H(2, c) - la * lb * lc**2
                - 2 * z3 * (la + lc - lb) + z4)

    def y_middle_piece(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return (-4 * H((3, 1), a) - 2 * (la - lc) * H(3, a)
                + 2 * (la + lc) * H((2, 1), a) + la**2 * H(2, a)
                + 2 * (H(2, a) + la**2 / 2)
                * (H(2, b) - lc**2 / 2 - 2 * z2) + 3 * z4)

    first = -F1(c) + log[c] * phi
    third = -F1(a) + log[a] * phi
    return complete_entries({
        variables[a]: first,
        "1-" + variables[a]: -first,
        variables[c]: third,
        "1-" + variables[c]: -third,
        "y" + variables[a]: y_first(a, b, c),
        "y" + variables[b]: y_middle_piece(a, b, c) + y_middle_piece(c, b, a),
        "y" + variables[c]: y_first(c, b, a),
    })


@lru_cache(None)
def K1(a, b, c):
    return norm.coproduct_function(K1_entries(a, b, c))


G_app_coproduct = G_app_entries
K1_coproduct = K1_entries


def cofunctions(function):
    """Extract all nine first cofunctions from a Function signature."""
    result = {letter: {} for letter in LETTERS}
    for (word, periods), value in function.signature.items():
        if word:
            result[word[0]][(word[1:], periods)] = value
    return {letter: Function(signature) for letter, signature in result.items()}


def permute(function, permutation):
    mapping = {variable: variables[permutation[i]] for i, variable in enumerate(variables)}
    signature = {}
    for (word, periods), value in function.signature.items():
        transformed = tuple(letter[:-1] + mapping[letter[-1]] for letter in word)
        signature[(transformed, periods)] = value
    return Function(signature)


def signature_record(function):
    return [{"word": list(word), "period_powers": list(periods), "coefficient": str(value)}
            for (word, periods), value in sorted(function.signature.items())]


@lru_cache(None)
def wedge_polynomials():
    """Polynomial dlog wedges, with the parity-dependent root removed."""
    u, v, w = sp.symbols("u v w")
    coordinates = (u, v, w)
    epsilon = 1 - u - v - w
    delta = epsilon**2 - 4 * u * v * w
    denominator = u * v * w * (1 - u) * (1 - v) * (1 - w)
    vectors = [
        (1/u, 0, 0), (0, 1/v, 0), (0, 0, 1/w),
        (-1/(1-u), 0, 0), (0, -1/(1-v), 0), (0, 0, -1/(1-w)),
        (epsilon/u, (1-u-v+w)/(1-v), (1-u+v-w)/(1-w)),
        ((1-u-v+w)/(1-u), epsilon/v, (1+u-v-w)/(1-w)),
        ((1-u+v-w)/(1-u), (1+u-v-w)/(1-v), epsilon/w),
    ]
    scaled = [[sp.cancel(denominator * entry) for entry in vector] for vector in vectors]
    result = {}
    for a, b in itertools.combinations(range(9), 2):
        number_y = int(a >= 6) + int(b >= 6)
        for axis1, axis2 in ((0, 1), (0, 2), (1, 2)):
            polynomial = (scaled[a][axis1] * scaled[b][axis2]
                          - scaled[a][axis2] * scaled[b][axis1])
            if number_y == 0:
                polynomial *= delta
            result[a, b, axis1, axis2] = {
                monomial: Q(coefficient)
                for monomial, coefficient in sp.Poly(sp.expand(polynomial), *coordinates).terms()
                if coefficient
            }
    return result


def integrability_residual(function):
    """Check only the new top adjacent pair; lower cofunctions are established."""
    letter_index = {letter: i for i, letter in enumerate(LETTERS)}
    tensors = defaultdict(lambda: defaultdict(Q))
    for (word, periods), value in function.signature.items():
        if len(word) < 2 or word[0] == word[1]:
            continue
        a, b = letter_index[word[0]], letter_index[word[1]]
        sign = 1 if a < b else -1
        pair = tuple(sorted((a, b)))
        tensors[(word[2:], periods)][pair] += sign * value
    wedge = wedge_polynomials()
    failures = []
    for tail, pairs in tensors.items():
        for axis1, axis2 in ((0, 1), (0, 2), (1, 2)):
            polynomial = defaultdict(Q)
            for (a, b), coefficient in pairs.items():
                for monomial, value in wedge[a, b, axis1, axis2].items():
                    polynomial[monomial] += coefficient * value
            polynomial = {key: value for key, value in polynomial.items() if value}
            if polynomial:
                failures.append({"tail": str(tail), "axes": [axis1, axis2],
                                 "terms": len(polynomial)})
    return failures


def build_result():
    functions = [("G_app", (), G_app(), G_app_entries())]
    functions += [("K1", args, K1(*args), K1_entries(*args))
                  for args in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]
    checks = []
    records = []
    for name, args, function, entries in functions:
        weight_ok = all(len(word) + sum(p*w for p, w in zip(periods, (2, 3, 5))) == 5
                        for word, periods in function.signature)
        parity_ok = all(sum(letter.startswith("y") for letter in word) % 2 == 1
                        for word, _ in function.signature)
        boundary_zero = all(word for word, _ in function.signature)
        failures = integrability_residual(function)
        expected_y_constant = Q(-8, 5) if name == "G_app" else Q(12, 5)
        boundary_y_ok = all(entries[letter].signature.get(((), (2, 0, 0)), Q(0))
                            == expected_y_constant for letter in ("yu", "yv", "yw"))
        check = {"function": name, "arguments": list(args),
                 "weight_five": weight_ok, "parity_odd": parity_ok,
                 "boundary_zero": boundary_zero, "y_boundary_constant": boundary_y_ok,
                 "top_integrability_residual_count": len(failures)}
        checks.append(check)
        if not all((weight_ok, parity_ok, boundary_zero, boundary_y_ok)) or failures:
            raise ValueError({"check": check, "first_failure": failures[:1]})
        records.append({"name": name, "arguments": list(args), "weight": 5,
                        "parity": -1, "boundary": "0",
                        "signature": signature_record(function),
                        "coproduct": {letter: signature_record(value)
                                      for letter, value in entries.items()}})

    symmetry_checks = {}
    for permutation in itertools.permutations(range(3)):
        symmetry_checks["G_app:" + str(permutation)] = (
            permute(G_app(), permutation).signature == G_app().signature)
        symmetry_checks["K1 covariance:" + str(permutation)] = (
            permute(K1(0, 1, 2), permutation).signature == K1(*permutation).signature)
    symmetry_checks["K1 first-third exchange"] = K1(0, 1, 2).signature == K1(2, 1, 0).signature
    if not all(symmetry_checks.values()):
        raise ValueError({"symmetry_failure": symmetry_checks})
    return {
        "schema": "period-complete-first-coproduct-v1",
        "normalization_module_key": MODULE_KEY,
        "normalization_module_sha256": hashlib.sha256((HERE / "full-basis-normalization.py").read_bytes()).hexdigest(),
        "appendix_sha256": hashlib.sha256((HERE / "source/1308.2276v2/R63.tex").read_bytes()).hexdigest(),
        "letter_order": list(LETTERS),
        "period_order": ["zeta2", "zeta3", "zeta5"],
        "word_convention": "First letter is the first extracted final coproduct entry; subsequent letters are recursively extracted. Empty word is a boundary period.",
        "function": records, "checks": checks, "symmetry_checks": symmetry_checks,
        "scope": "New appendix odd weight-five primitives only; all lower cofunctions reuse the fixed normalization adapter. No weight-six word expansion.",
    }


if __name__ == "__main__":
    result = build_result()
    (HERE / "full-basis-odd.json").write_text(json.dumps(result, indent=2) + "\n")
    print("Imported G_app and three K1 orientations; all new top integrability, symmetry, period, weight, and parity checks passed.")
    print("Signature term counts:", [len(row["signature"]) for row in result["function"]])
