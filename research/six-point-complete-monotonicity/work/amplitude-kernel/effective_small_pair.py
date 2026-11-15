"""Exact affine bounds for 1 <= i <= j <= 4 and every k >= 5."""

import json
from fractions import Fraction as F


def harmonic(n: int, power: int = 1) -> F:
    return sum((F(1, k**power) for k in range(1, n + 1)), F(0))


def tau(n: int) -> F:
    return harmonic(n, 3) - sum(
        (harmonic(r - 1) / r**2 for r in range(1, n + 1)), F(0)
    )


def pair_endpoint(n: int) -> F:
    return max(F(1, n), F(5, 6 * n) + F(n, 5 * (n + 1)))


def certificate(i: int, j: int) -> dict[str, object]:
    h = harmonic(5)
    eta, theta, tail_bound = h / 6, h / 36, F(7, 36)
    x, y = harmonic(i), harmonic(j)
    p, q = harmonic(i, 2), harmonic(j, 2)
    a, b = F(1, i + 1), F(1, j + 1)
    ell, m = harmonic(i - 1), harmonic(j - 1)
    pair_bound = (
        a * (1 - b) / (1 - a) + b * (1 - a) / (1 - b)
        + pair_endpoint(i) + pair_endpoint(j)
    )
    slope_rational = (
        3 * x * y + 2 * (p + q) + 4 * a * y + 4 * b * x
        - 2 * a * x - 2 * b * y + 2 * (a**2 + b**2) - ell * m - ell - m
    )
    tail = tail_bound * min(F(0), 4 * h - 2 * (a + b) - 2 * (x + y) - 3)
    k_zeta = 4 * (x + y) - 3 * pair_bound - ell - m - F(26, 3) - 2 * (a + b)
    k_rational = (
        tau(i) + x * p + tau(j) + y * q - ell * m - 2 * (a + b) * x * y
        - 2 * eta * (x + y) + a**2 * (-4 * x + 2 * y)
        + b**2 * (-4 * y + 2 * x) - 4 * theta + a * b * (x + y)
        + 2 * a * b * (a + b) - 2 * (a**3 + b**3) - F(1, 108)
        - p * (4 * x - 2 * y - F(10, 3) - 2 * b)
        - q * (4 * y - 2 * x - F(10, 3) - 2 * a) + tail
    )
    endpoint_zeta = k_zeta - 2 * h
    minimum_slope = slope_rational - F(10, 3)
    lower_bound = slope_rational * h + k_rational + endpoint_zeta * F(5, 3)
    assert endpoint_zeta < 0 and minimum_slope > 0 and lower_bound > 0
    return {
        "fixed_pair": [i, j],
        "slope_rational": str(slope_rational),
        "slope_zeta2": "-2",
        "constant_rational": str(k_rational),
        "constant_zeta2": str(k_zeta),
        "strict_slope_lower_bound": str(minimum_slope),
        "strict_endpoint_lower_bound": str(lower_bound),
    }


if __name__ == "__main__":
    assert harmonic(5, 2) + F(1, 5) < F(5, 3)
    print(json.dumps([certificate(i, j) for i in range(1, 5) for j in range(i, 5)], indent=2))
