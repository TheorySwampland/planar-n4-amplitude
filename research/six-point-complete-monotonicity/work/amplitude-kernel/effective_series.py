"""Exact Taylor coefficients of -C_eff at (u,v,w)=(1,1,1).

Each result is represented as a rational linear combination of zeta(4),
zeta(2), and 1. This is a coefficient calculator, not an all-order proof.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import cache
from math import comb, factorial


def q(a=0, b=0, c=0):
    return (F(a), F(b), F(c))


ZERO = q()
Z4 = q(1)
Z2 = q(0, 1)


def add(*values):
    return tuple(sum((value[i] for value in values), F(0)) for i in range(3))


def scale(c, value):
    return tuple(F(c) * x for x in value)


@cache
def harmonic(n: int, p: int = 1):
    return sum((F(1, k**p) for k in range(1, n + 1)), F(0))


@cache
def stirling(n: int, p: int):
    if n == 0:
        return int(p == 0)
    if p <= 0 or p > n:
        return 0
    return stirling(n - 1, p - 1) + (n - 1) * stirling(n - 1, p)


def log_power(n: int, p: int):
    """[z^n] (-log(1-z))^p."""
    return F(factorial(p) * stirling(n, p), factorial(n))


def difference_power(i: int, j: int, p: int):
    """[z^i y^j] (L(y)-L(z))^p."""
    return sum(
        (F((-1) ** r * comb(p, r)) * log_power(i, r) * log_power(j, p - r)
         for r in range(p + 1)),
        F(0),
    )


def a4_coefficient(n: int):
    if n == 0:
        return F(0)
    h = harmonic(n)
    return (h**3 + 3 * h * harmonic(n, 2) + 2 * harmonic(n, 3)) / (6 * n)


@cache
def n_coefficient(i: int, j: int):
    rational = (
        (a4_coefficient(i) if j == 0 else 0)
        + (a4_coefficient(j) if i == 0 else 0)
        - difference_power(i, j, 4) / 24
    )
    return q(
        -F(7, 4) if i == j == 0 else 0,
        -difference_power(i, j, 2) / 2,
        rational,
    )


@cache
def g_mellin(i: int, j: int):
    """Taylor coefficient of I_m=N/(1-u-v)."""
    return add(*(
        scale(-comb(i + j - r - s, i - r), n_coefficient(r, s))
        for r in range(i + 1) for s in range(j + 1)
    ))


@cache
def square_moment(a: int, b: int):
    """Integral of x^(a-1)y^(b-1) W(x,y)/(1-xy), a,b >=1."""
    if a < b:
        return square_moment(b, a)
    if a == b:
        result = scale(F(7, 4), Z4)
        for p in range(1, a):
            result = add(
                result,
                q(0, -F(1, p * p), harmonic(p, 2) / p**2 - F(1, p**4)),
            )
        return result
    d = a - b
    hd = harmonic(d)
    rational = ((hd**2 - harmonic(d, 2)) / 2 - hd / d) / d**2
    for p in range(1, b):
        rational -= (
            F(1, p**2 * (p + d)**2)
            + (harmonic(p + d) - harmonic(p)) / (p * (p + d) * d)
        )
    return q(0, F(1, d*d), rational)


@cache
def g_physical(i: int, j: int):
    return add(*(
        scale((-1) ** (r + s) * comb(i, r) * comb(j, s), square_moment(r + 1, s + 1))
        for r in range(i + 1) for s in range(j + 1)
    ))


@cache
def g(i: int, j: int):
    return add(g_physical(i, j), scale(3, g_mellin(i, j)))


def omega1_over_w(i: int, j: int, k: int):
    if i == j == 0:
        return q(0, -2, harmonic(k, 2))
    if i > 0 and j > 0:
        return q(0, 0, F(1, i * j))
    return q(0, 0, F(1, (i + j)**2))


@cache
def phi(i: int, j: int, k: int):
    if min(i, j, k) < 0:
        return ZERO
    n = i + j + k
    numerator = add(
        scale(i + k, phi(i - 1, j, k)),
        scale(j + k, phi(i, j - 1, k)),
        scale(-1, omega1_over_w(i, j, k)),
    )
    return scale(F(1, n + 1), numerator)


@cache
def cumulative_phi(i: int, j: int, k: int):
    if min(i, j, k) < 0:
        return ZERO
    return add(*(
        phi(a, b, c)
        for a in range(i + 1) for b in range(j + 1) for c in range(k + 1)
    ))


def cross(i: int, j: int):
    return q(0, 1, ((harmonic(i) - harmonic(j))**2 - harmonic(i, 2) - harmonic(j, 2)) / 2)


@cache
def v_coefficient(i: int):
    rational = sum((
        F(4, n**3) + 4 * harmonic(n - 1) / n**2
        + (2 * harmonic(n - 1, 2) + 3 * harmonic(n - 1)**2) / n
        for n in range(1, i + 2)
    ), F(0))
    return q(0, harmonic(i + 1), rational)


def pair(i: int, j: int):
    return add(
        scale(i + 1, add(*(g(i, n) for n in range(j + 1)))),
        scale(j + 1, add(*(g(m, j) for m in range(i + 1)))),
    )


def coefficient(i: int, j: int, k: int):
    rational_part = add(pair(i, j), pair(j, k), pair(k, i))
    subtraction = ZERO
    for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
        subtraction = add(
            subtraction,
            scale(harmonic(a + 1) + F(3, a + 1), cross(b, c)),
            v_coefficient(a),
            q(0, F(3, a + 1), -3 * harmonic(a, 2) / (a + 1)),
        )
    scalar_part = add(
        scale(-2, cumulative_phi(i, j, k)),
        cumulative_phi(i - 1, j, k),
        cumulative_phi(i, j - 1, k),
        cumulative_phi(i, j, k - 1),
    )
    return scale(F(1, 16), add(rational_part, scale(-1, subtraction), scale(-1, scalar_part)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index', action='append', help='One index i,j,k; may be repeated.')
    args = parser.parse_args()
    indices = [tuple(map(int, s.split(','))) for s in args.index] if args.index else [(0, 0, 0), (1, 0, 0)]
    for index in indices:
        if len(index) != 3 or min(index) < 0:
            parser.error('Each index must contain three nonnegative integers.')
        a, b, c = coefficient(*index)
        print(f'{index}: ({a}) zeta(4) + ({b}) zeta(2) + ({c})')
