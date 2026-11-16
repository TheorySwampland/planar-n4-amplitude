"""Exact positive-HPL normal form and polynomial-cone diagnostic.

Input rows mean coefficient*r**power*H_word(r). The scanner's density data are
read only. No density values or finite Taylor-coefficient scan are computed.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import argparse
import hashlib
import json
from math import comb, factorial
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
r, z2, z3, z5 = sp.symbols("r z2 z3 z5")
PERIODS = (z2, z3, z5)


@lru_cache(None)
def shuffle(first, second):
    if not first:
        return {second: 1}
    if not second:
        return {first: 1}
    result = defaultdict(int)
    for tail, multiplicity in shuffle(first[1:], second).items():
        result[(first[0],) + tail] += multiplicity
    for tail, multiplicity in shuffle(first, second[1:]).items():
        result[(second[0],) + tail] += multiplicity
    return dict(result)


@lru_cache(None)
def trailing_zero_normal_form(word):
    """H_word = sum c_(m,v) (-log r)^m H_v, with v empty or ending in 1."""
    if not word:
        return {(0, ()): Q(1)}
    trailing = 0
    for letter in reversed(word):
        if letter != 0:
            break
        trailing += 1
    if trailing == len(word):
        return {(trailing, ()): Q((-1)**trailing, factorial(trailing))}
    core = word[:len(word) - trailing] if trailing else word
    result = defaultdict(Q)
    for inserted in range(trailing + 1):
        log_power = trailing - inserted
        for shuffled, multiplicity in shuffle(core, (0,) * inserted).items():
            if shuffled[-1] == 1:
                result[log_power, shuffled] += Q(
                    (-1)**trailing * multiplicity, factorial(log_power))
    return dict(result)


def normalize_rows(rows):
    result = defaultdict(lambda: sp.Integer(0))
    for row in rows:
        word = tuple(int(letter) for letter in row["word"])
        if any(letter not in (0, 1) for letter in word):
            raise ValueError("Expected a binary HPL word")
        coefficient = sp.sympify(row["coefficient"], locals={"z2": z2, "z3": z3, "z5": z5})
        for key, multiplicity in trailing_zero_normal_form(word).items():
            result[key] += sp.Rational(multiplicity) * coefficient * r**int(row["power"])
    return {key: sp.expand(value) for key, value in result.items() if sp.expand(value) != 0}


def bernstein_coefficients(polynomial, degree=None):
    poly = sp.Poly(polynomial, r)
    degree = poly.degree() if degree is None else degree
    if degree < poly.degree():
        raise ValueError("Bernstein degree cannot be less than polynomial degree")
    return [sp.expand(sum(poly.nth(k) * sp.Rational(comb(j, k), comb(degree, k))
                          for k in range(j + 1))) for j in range(degree + 1)]


@lru_cache(None)
def zeta_interval(weight, terms):
    partial = sum((Q(1, n**weight) for n in range(1, terms + 1)), Q(0))
    lower = partial + Q(1, (weight - 1) * (terms + 1)**(weight - 1))
    upper = partial + Q(1, (weight - 1) * terms**(weight - 1))
    return lower, upper


def constant_interval(expression, terms=256):
    lower = upper = Q(0)
    for powers, coefficient in sp.Poly(sp.expand(expression), *PERIODS).terms():
        coefficient = Q(coefficient)
        lo = hi = Q(1)
        for weight, power in zip((2, 3, 5), powers):
            interval = zeta_interval(weight, terms)
            lo *= interval[0]**power
            hi *= interval[1]**power
        if coefficient >= 0:
            lower += coefficient * lo
            upper += coefficient * hi
        else:
            lower += coefficient * hi
            upper += coefficient * lo
    return lower, upper


def certified_sign(expression):
    expression = sp.expand(expression)
    if expression == 0:
        return {"sign": "zero", "expression": "0"}
    for terms in (64, 256, 1024):
        lower, upper = constant_interval(expression, terms)
        if lower > 0 or upper < 0:
            return {"sign": "positive" if lower > 0 else "negative",
                    "expression": str(expression), "zeta_sum_terms": terms,
                    "lower": str(lower), "upper": str(upper)}
    return {"sign": "undecided", "expression": str(expression),
            "zeta_sum_terms": terms, "lower": str(lower), "upper": str(upper)}


def polynomial_certificate(polynomial):
    """Try a finite Bernstein certificate; retain exact endpoint obstructions."""
    degree = int(sp.Poly(polynomial, r).degree())
    bernstein = bernstein_coefficients(polynomial)
    signs = [certified_sign(value) for value in bernstein]
    result = {"polynomial": str(polynomial), "degree": degree,
              "bernstein": signs,
              "nonnegative_bernstein_certificate": all(
                  item["sign"] in ("positive", "zero") for item in signs)}
    if not result["nonnegative_bernstein_certificate"]:
        endpoints = [certified_sign(polynomial.subs(r, value)) for value in (0, 1)]
        result["endpoint_sign"] = endpoints
        result["negative_endpoint_obstruction"] = any(
            value["sign"] == "negative" for value in endpoints)
    return result


def analyze(path):
    data = json.loads(path.read_text())
    rows = data["expression"] if isinstance(data, dict) else data
    grouped = normalize_rows(rows)
    records = []
    for (log_power, word), polynomial in sorted(grouped.items()):
        records.append({"log_power": log_power, "word": "".join(map(str, word)),
                        **polynomial_certificate(polynomial)})
    return {
        "source": str(path), "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "normal_form": "sum P_(m,word)(r)*(-log r)^m*H_word(r); word is empty or ends in1",
        "input_terms": len(rows), "normalized_groups": len(records),
        "maximum_word_weight": max((len(row["word"]) for row in rows), default=0),
        "maximum_polynomial_degree": max((row["degree"] for row in records), default=0),
        "all_coefficients_bernstein_nonnegative": all(
            row["nonnegative_bernstein_certificate"] for row in records),
        "negative_endpoint_groups": [i for i, row in enumerate(records)
                                     if row.get("negative_endpoint_obstruction")],
        "group": records,
        "scope": "Exact sufficient cone test. Negative coefficient functions obstruct this coefficientwise cone only; they do not determine the sign of the combined density.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    result = analyze(args.input)
    output = HERE / "density-sign-cone.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print("Positive-HPL groups:", result["normalized_groups"])
    print("All coefficient polynomials Bernstein nonnegative:",
          result["all_coefficients_bernstein_nonnegative"])
    print("Groups with exact negative endpoint coefficient:", result["negative_endpoint_groups"])
