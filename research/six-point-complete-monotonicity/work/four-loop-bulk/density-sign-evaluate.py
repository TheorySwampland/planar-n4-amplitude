"""Rigorous point enclosures for a grouped real binary-HPL density.

This is a bounded diagnostic, not an inference of interval positivity. HPLs
ending in one use their positive power series and a geometric tail enclosure.
"""

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import json
from math import factorial
from pathlib import Path

from flint import arb, ctx
import sympy as sp

HERE = Path(__file__).resolve().parent
Z2, Z3, Z5 = sp.symbols("z2 z3 z5")


@lru_cache(None)
def shuffle(left, right):
    if not left:
        return {right: 1}
    if not right:
        return {left: 1}
    out = defaultdict(int)
    for word, coefficient in shuffle(left[1:], right).items():
        out[left[0] + word] += coefficient
    for word, coefficient in shuffle(left, right[1:]).items():
        out[right[0] + word] += coefficient
    return dict(out)


@lru_cache(None)
def positive_word(word):
    """H_word = sum c * (-log r)^m * H_end-one(r), with H_empty=1."""
    if not word:
        return {(0, ""): Fraction(1)}
    if "1" not in word:
        return {(len(word), ""): Fraction((-1)**len(word), factorial(len(word)))}
    prefix = word.rstrip("0")
    trailing = len(word) - len(prefix)
    result = defaultdict(Fraction)
    for j in range(trailing + 1):
        for merged, multiplicity in shuffle(prefix, "0" * j).items():
            if merged.endswith("1"):
                result[trailing - j, merged] += Fraction((-1)**trailing * multiplicity,
                                                         factorial(trailing - j))
    return dict(result)


def group(expression):
    result = defaultdict(lambda: sp.Integer(0))
    for term in expression:
        coefficient = sp.sympify(term["coefficient"])
        for (log_power, word), scalar in positive_word(term["word"]).items():
            result[term["power"], log_power, word] += sp.Rational(scalar.numerator, scalar.denominator) * coefficient
    return {key: sp.expand(value) for key, value in result.items() if value != 0}


def arb_coefficient(expression):
    periods = [arb(n).zeta() for n in (2, 3, 5)]
    value = arb(0)
    for powers, coefficient in sp.Poly(expression, Z2, Z3, Z5).terms():
        term = arb(int(coefficient.p)) / int(coefficient.q)
        for period, power in zip(periods, powers):
            term *= period**power
        value += term
    return value


def end_one_values(words, r, order):
    states = {""}
    for word in words:
        states.update(word[i:] for i in range(len(word)))
    states = sorted(states, key=lambda word: (len(word), word))
    cumulative = {word: arb(int(word == "")) for word in states}
    values = {word: arb(int(word == "")) for word in states}
    power = arb(1)
    for n in range(1, order + 1):
        power *= r
        row = {"": arb(0)}
        for word in states[1:]:
            row[word] = (row[word[1:]] if word[0] == "0" else cumulative[word[1:]]) / n
            values[word] += row[word] * power
        for word in states[1:]:
            cumulative[word] += row[word]
    tail = r**(order + 1) / (1 - r)
    for word in states[1:]:
        values[word] += arb(0, tail)
    return values, tail


def enclose(grouped, point, order):
    r = arb(point.numerator) / point.denominator
    log = -r.log()
    values, tail = end_one_values({word for _, _, word in grouped if word}, r, order)
    coefficient_by_word = defaultdict(lambda: arb(0))
    for (power, log_power, word), coefficient in grouped.items():
        coefficient_by_word[log_power, word] += arb_coefficient(coefficient) * r**power
    value = sum((coefficient * log**log_power * values[word]
                 for (log_power, word), coefficient in coefficient_by_word.items()), arb(0))
    return {"r": str(point), "series_order": order, "interval": str(value),
            "positive": bool(value > 0), "negative": bool(value < 0),
            "single_hpl_tail_bound": str(tail)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=HERE / "density/w11.json")
    parser.add_argument("--output", type=Path, default=HERE / "density-sign-diagnostic.json")
    parser.add_argument("--at", nargs="+", default=["1/4", "1/2", "3/4"])
    parser.add_argument("--order", type=int, default=400)
    parser.add_argument("--bits", type=int, default=160)
    args = parser.parse_args()
    ctx.prec = args.bits
    data = json.loads(args.input.read_text())
    grouped = group(data["expression"])
    samples = [enclose(grouped, Fraction(point), args.order) for point in args.at]
    out = {"scope": "Bounded density diagnostic with rigorous HPL series tails; no global sign inference.",
           "source_sha256": sha256(args.input.read_bytes()).hexdigest(), "bits": args.bits,
           "grouped_term_count": len(grouped), "point": samples}
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    for sample in samples:
        print(sample, flush=True)


if __name__ == "__main__":
    main()
