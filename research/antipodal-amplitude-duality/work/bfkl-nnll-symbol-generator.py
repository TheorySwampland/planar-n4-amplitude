"""NNLL BFKL highest-length generator from primary spectral insertions.

All algebra uses exact rational free words; no form-factor data enters.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial
from pathlib import Path
import argparse
import json


HERE = Path(__file__).resolve().parent


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NLL = load_module("bfkl_nll", "bfkl-nll-symbol-generator.py")
LLA = NLL.LLA


def clean(p):
    return {w: c for w, c in p.items() if c}


def add(*terms):
    result = defaultdict(F)
    for coefficient, p in terms:
        for word, value in p.items():
            result[word] += coefficient * value
    return clean(result)


def mul(*factors):
    result = {(): F(1)}
    for p in factors:
        following = defaultdict(F)
        for first, a in result.items():
            for second, b in p.items():
                following[first + second] += a * b
        result = clean(following)
    return result


X, Q = {("X",): F(1)}, {("Q",): F(1)}


def xp(n):
    return {("X",) * n: F(1)}


def derivation(p, image):
    result = defaultdict(F)
    for word, coefficient in p.items():
        for j, letter in enumerate(word):
            if letter == "Q":
                for insertion, value in image.items():
                    result[word[:j] + insertion + word[j + 1:]] += coefficient * value
    return clean(result)


def time_derivative(p, n=1):
    image = add((F(1, 2), mul(Q, Q)), (F(-1, 2), xp(2)))
    for _ in range(n):
        p = derivation(p, image)
    return p


def mark(p, m):
    image = add((F(1, 2), mul(add((1, Q), (1, X)), xp(m - 1),
                                      add((1, Q), (-1, X)))))
    return derivation(p, image)


def left(p, n=1):
    return mul(xp(n), p)


def right(p, n=1):
    return mul(p, xp(n))


def ad(p, n=1):
    for _ in range(n):
        p = add((1, left(p)), (-1, right(p)))
    return p


def anti(p):
    return add((1, left(p)), (1, right(p)))


def phi1(p):
    return add((F(-1, 2), time_derivative(p, 2)), (F(-3, 8), ad(p, 2)))


def denergy(p):
    # Dnu E = -h2 + (chi_-^2-chi_+^2)/2.
    return add((-1, mark(p, 2)), (F(1, 2), left(p, 2)),
               (F(-1, 2), right(p, 2)))


def energy1(p):
    return add((F(-1, 2), mark(p, 3)), (F(1, 4), anti(mark(p, 2))),
               (F(1, 8), ad(add((1, left(p, 2)), (1, right(p, 2))))))


def dn_energy(p, n):
    # Dnu^n E = (-1)^n n! h_(n+1)
    #               + n!(chi_-^(n+1)-chi_+^(n+1))/2.
    rational_sign = (-1) ** (n + 1)
    return add(((-1) ** n * factorial(n), mark(p, n + 1)),
               (F(factorial(n) * rational_sign, 2), left(p, n + 1)),
               (F(-factorial(n) * rational_sign, 2), right(p, n + 1)))


def energy2(p):
    # E2=D4E/48 - V D3E/8 + V² D2E/8 - V N² DE/8.
    return add((F(1, 48), dn_energy(p, 4)),
               (F(1, 16), anti(dn_energy(p, 3))),
               (F(1, 32), anti(anti(dn_energy(p, 2)))),
               (F(1, 16), anti(ad(dn_energy(p, 1), 2))))


def nnll_polynomial():
    j = energy1(Q)
    g2 = denergy(denergy(Q))
    expected_g2 = add((F(1, 2), mul(Q, X, Q, X, Q)),
                      (F(-1, 4), left(Q, 4)), (F(-1, 4), right(Q, 4)))
    assert g2 == expected_g2
    expected_j = add((F(1, 8), mul(X, Q, X, Q)),
                     (F(1, 8), mul(Q, X, Q, X)),
                     (F(-1, 4), mul(Q, xp(2), Q)))
    assert j == expected_j
    constant = add((F(1, 2), phi1(phi1(Q))),
                   (-1, time_derivative(j)), (F(1, 8), g2),
                   (F(5, 32), ad(add((1, left(Q, 2)), (1, right(Q, 2))), 2)))
    linear = add((1, phi1(j)), (1, energy2(Q)))
    quadratic = add((F(1, 2), energy1(j)))
    for degree, p in enumerate((constant, linear, quadratic)):
        assert all(len(word) == degree + 5 for word in p)
        assert p == {word[::-1]: c for word, c in p.items()}
        assert sum(p.values()) == 0  # Q=X specialization.
    return constant, linear, quadratic


def evaluate_series(p, q, degree):
    result = [defaultdict(F) for _ in range(degree + 1)]
    for word, coefficient in p.items():
        series = [{(): F(1)}] + [{} for _ in range(degree)]
        for letter in word:
            factor = q if letter == "Q" else [{(0,): F(1)}] + [{} for _ in range(degree)]
            following = [defaultdict(F) for _ in range(degree + 1)]
            for n in range(degree + 1):
                for i in range(n + 1):
                    product = NLL.concatenate(series[i], factor[n - i])
                    LLA.add_into(following[n], product)
            series = [LLA.clean(tensor) for tensor in following]
        for n, tensor in enumerate(series):
            LLA.add_into(result[n], tensor, coefficient)
    return [LLA.clean(tensor) for tensor in result]


def generator(degree):
    polynomials = nnll_polynomial()
    q = NLL.riccati_series(degree)
    holomorphic = [defaultdict(F) for _ in range(degree + 1)]
    for shift, p in enumerate(polynomials):
        if shift > degree:
            continue
        series = evaluate_series(p, q, degree - shift)
        for k, tensor in enumerate(series):
            LLA.add_into(holomorphic[k + shift], tensor)
    physical = []
    for k, tensor in enumerate(holomorphic):
        completed = defaultdict(F)
        for word, coefficient in tensor.items():
            LLA.add_into(completed, LLA.end_peel(word), coefficient)
        tensor = LLA.physical_substitution(LLA.clean(completed))
        assert all(len(word) == k + 5 for word in tensor)
        physical.append(tensor)
    return physical, [LLA.clean(tensor) for tensor in holomorphic], polynomials


def serialize(p):
    return [[list(word), str(value)] for word, value in sorted(p.items())]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=3)
    args = parser.parse_args()
    assert args.degree >= 0
    physical, holomorphic, polynomial = generator(args.degree)
    record = {
        "scope": "Maximal-length NNLL BFKL generator from primary E2 and Phi2; no FF fitting",
        "source": "https://arxiv.org/html/1512.04963v1#S2 equation (2.12)",
        "normalization": "[t^k] C(W)=rev S_(k+5) I[Phi2 E^k+k(Phi1 E1+E2)E^(k-1)+k(k-1)E1²E^(k-2)/2]/k!",
        "energy_variable": "log v",
        "amplitude_prefactor_g2L": "2^(k+1) at loop L=k+3",
        "physical_letter": ["u", "1-u"],
        "polynomial": {j: serialize(p) for j, p in enumerate(polynomial)},
        "polynomial_word_count": [len(p) for p in polynomial],
        "coefficient": {
            k: {"weight": k + 5, "words": len(tensor),
                "symbol": serialize(tensor), "holomorphic_symbol": serialize(holomorphic[k])}
            for k, tensor in enumerate(physical)
        },
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"polynomial_words": record["polynomial_word_count"],
           "completed_words": {k: len(tensor) for k, tensor in enumerate(physical)}})


if __name__ == "__main__":
    main()
