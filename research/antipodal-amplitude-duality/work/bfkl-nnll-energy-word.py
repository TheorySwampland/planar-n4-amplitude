"""Exact NNLL energy insertions in the completed free algebra.

This reduces the primary spectral polynomials, without finite-loop fitting.
"""

from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] = result.get(word, F()) + coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def scale(coefficient, polynomial):
    return {word: coefficient * value for word, value in polynomial.items() if coefficient * value}


def mul(*polynomials):
    result = {(): F(1)}
    for polynomial in polynomials:
        product = {}
        for left, a in result.items():
            for right, b in polynomial.items():
                word = left + right
                product[word] = product.get(word, F()) + a * b
        result = {word: coefficient for word, coefficient in product.items() if coefficient}
    return result


X = {("X",): F(1)}
Q = {("Q",): F(1)}


def xpower(n):
    return {("X",) * n: F(1)}


def marked(m):
    return scale(F(1, 2), mul(add(Q, X), xpower(m - 1), add(Q, scale(-1, X))))


def delta(m, polynomial):
    """Mark h_m: delta_m X=0 and delta_m Q=J_m; extend by Leibniz."""
    result = {}
    for word, coefficient in polynomial.items():
        for i, letter in enumerate(word):
            if letter == "Q":
                result = add(result, mul({word[:i]: coefficient}, marked(m), {word[i + 1:]: F(1)}))
    return result


def v_insert(polynomial):
    return scale(F(-1, 2), add(mul(X, polynomial), mul(polynomial, X)))


def n_insert(polynomial):
    return add(mul(X, polynomial), scale(-1, mul(polynomial, X)))


def ac_x(polynomial):
    return add(mul(X, polynomial), mul(polynomial, X))


def anticommutator(left, right):
    return add(mul(left, right), mul(right, left))


def d_e_insert(r, polynomial):
    """Multiply spectrally by D^r E, retaining maximal length."""
    rational = scale(F((-1) ** (r + 1) * factorial(r), 2), add(
        mul(xpower(r + 1), polynomial), scale(-1, mul(polynomial, xpower(r + 1))),
    ))
    return add(scale((-1) ** r * factorial(r), delta(r + 1, polynomial)), rational)


def e1_insert(polynomial):
    return add(scale(F(-1, 4), d_e_insert(2, polynomial)),
               scale(F(1, 2), v_insert(d_e_insert(1, polynomial))))


def e2_insert(polynomial):
    return add(
        scale(F(1, 48), d_e_insert(4, polynomial)),
        scale(F(-1, 8), v_insert(d_e_insert(3, polynomial))),
        scale(F(1, 8), v_insert(v_insert(d_e_insert(2, polynomial)))),
        scale(F(-1, 8), v_insert(n_insert(n_insert(d_e_insert(1, polynomial))))),
    )


def specialize_q_to_x(polynomial):
    return add(*({("X",) * len(word): coefficient} for word, coefficient in polynomial.items()))


def serialize(polynomial):
    return {"".join(word): str(coefficient) for word, coefficient in sorted(polynomial.items())}


def main():
    e1 = e1_insert(Q)
    e2 = e2_insert(Q)
    e1_squared = e1_insert(e1)
    e2_compact = scale(F(1, 32), add(
        scale(-1, n_insert(n_insert(ac_x(mul(Q, X, Q))))),
        ac_x(ac_x(mul(Q, X, X, Q))),
        scale(-6, ac_x(mul(Q, X, X, X, Q))),
        scale(8, mul(Q, xpower(4), Q)),
    ))
    e1_squared_compact = scale(F(1, 64), add(
        scale(2, ac_x(ac_x(mul(Q, X, Q, X, Q)))),
        scale(-4, ac_x(mul(Q, X, anticommutator(X, Q), X, Q))),
        scale(8, mul(Q, X, X, Q, X, X, Q)),
        scale(-1, n_insert(n_insert(anticommutator(xpower(4), Q)))),
    ))
    assert e2 == e2_compact
    assert e1_squared == e1_squared_compact
    assert e1 == scale(F(1, 8), add(
        mul(X, Q, X, Q), mul(Q, X, Q, X), scale(-2, mul(Q, X, X, Q)),
    ))
    # Marking commutes because the source is a scalar exponential in h_m.
    assert delta(2, marked(3)) == delta(3, marked(2))
    assert delta(2, marked(2)) == scale(F(1, 2), add(
        mul(marked(2), X, add(Q, scale(-1, X))),
        mul(add(Q, X), X, marked(2)),
    ))
    for polynomial, length in ((e2, 6), (e1_squared, 7)):
        assert all(len(word) == length for word in polynomial)
        assert not specialize_q_to_x(polynomial)
        assert polynomial == {word[::-1]: coefficient for word, coefficient in polynomial.items()}
    record = {
        "status": "Exact primary spectral-polynomial reduction, no finite-loop fit",
        "source": "https://arxiv.org/html/1512.04963v1#S2, equation (2.12)",
        "convention": "D=-i partial_nu; chi_minus inserts -X on left, chi_plus -X on right",
        "marked_derivation": "delta_m Q=(Q+X)X^(m-1)(Q-X)/2; delta_m X=0",
        "differentiated_E_operator": "A_r=(-1)^r r! delta_(r+1)+(-1)^(r+1)r!(L^(r+1)-R^(r+1))/2",
        "E1_operator": "-A_2/4+V A_1/2",
        "E2_operator": "A_4/48-V A_3/8+V^2 A_2/8-V N^2 A_1/8",
        "V_operator": "-(L+R)/2",
        "N_operator": "L-R",
        "E1": serialize(e1),
        "E2": serialize(e2),
        "E1_squared": serialize(e1_squared),
        "E2_compact": "32 K=-ad_X^2 ac_X(QXQ)+ac_X^2(QX^2Q)-6 ac_X(QX^3Q)+8 QX^4Q",
        "E1_squared_compact": "64 H=2 ac_X^2(QXQXQ)-4 ac_X(QX{X,Q}XQ)+8 QX^2QX^2Q-ad_X^2({X^4,Q})",
        "pure_X_specialization": "zero",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"E2": serialize(e2), "E1_squared": serialize(e1_squared)}, indent=2))


if __name__ == "__main__":
    main()
