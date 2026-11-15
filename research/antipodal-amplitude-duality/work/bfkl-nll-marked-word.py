#!/usr/bin/env python3
"""Exact free-algebra reduction of the marked NLL eigenvalue insertion.

The proof is in bfkl-nll-marked-word.md. This script verifies its finite
polynomial identity, rather than fitting a finite sequence of BFKL moments.
"""

from fractions import Fraction
import json
from pathlib import Path


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] = result.get(word, Fraction()) + coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def scale(coefficient, polynomial):
    return {word: coefficient * value for word, value in polynomial.items() if coefficient * value}


def mul(*polynomials):
    result = {(): Fraction(1)}
    for polynomial in polynomials:
        product = {}
        for left, coefficient_left in result.items():
            for right, coefficient_right in polynomial.items():
                word = left + right
                product[word] = product.get(word, Fraction()) + coefficient_left * coefficient_right
        result = {word: coefficient for word, coefficient in product.items() if coefficient}
    return result


def power(polynomial, exponent):
    return mul(*([polynomial] * exponent))


def anticommutator(left, right):
    return add(mul(left, right), mul(right, left))


def serialize(polynomial):
    return {"".join(word): str(coefficient) for word, coefficient in sorted(polynomial.items())}


X = {("X",): Fraction(1)}
Q = {("Q",): Fraction(1)}
G = scale(Fraction(1, 2), add(Q, scale(-1, X)))


def marked(p):
    """Dressed insertion of h_p(n), obtained by a marked harmonic product."""
    return scale(2, add(mul(power(X, p), G), mul(G, power(X, p - 1), G)))


def marked_factored(p):
    return scale(Fraction(1, 2), mul(add(Q, X), power(X, p - 1), add(Q, scale(-1, X))))


assert marked(2) == marked_factored(2)
assert marked(3) == marked_factored(3)

rational = scale(Fraction(1, 8), add(
    mul(X, X, X, Q),
    scale(-1, mul(X, X, Q, X)),
    mul(X, Q, X, X),
    scale(-1, mul(Q, X, X, X)),
))
eigenvalue_from_markers = add(
    rational,
    scale(Fraction(-1, 2), marked(3)),
    scale(Fraction(1, 4), anticommutator(X, marked(2))),
)
eigenvalue_closed = scale(Fraction(1, 8), add(
    mul(X, Q, X, Q),
    mul(Q, X, Q, X),
    scale(-2, mul(Q, X, X, Q)),
))
assert eigenvalue_from_markers == eigenvalue_closed

# Z=0 implies Q=X. This exact specialization checks the absence of a
# zeta-free zero-spin/pure-X contribution, rather than an arbitrary moment.
pure_x = add(*({tuple("X" for _ in word): coefficient}
               for word, coefficient in eigenvalue_closed.items()))
assert not pure_x

record = {
    "status": "Exact free-algebra identity; no finite-loop fit",
    "source": "https://arxiv.org/html/1512.04963v1#S3.SS3",
    "marked_harmonic_formula": "J_p = (Q+X) X^(p-1) (Q-X) / 2, p>=2",
    "rational_eigenvalue_piece": serialize(rational),
    "marked_h2": serialize(marked(2)),
    "marked_h3": serialize(marked(3)),
    "eigenvalue_insertion": serialize(eigenvalue_closed),
    "pure_X_specialization": serialize(pure_x),
    "nll_generator": "P(t)=-Q''/2-3[X,[X,Q]]/8+t*(XQXQ+QXQX-2QXXQ)/8",
    "scope": "Highest iterated length of the standard BFKL NLL insertion; positive-weight periods projected out",
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"exact_identity": True, "missing_pure_X_term": False, "record": str(destination)}, indent=2))
