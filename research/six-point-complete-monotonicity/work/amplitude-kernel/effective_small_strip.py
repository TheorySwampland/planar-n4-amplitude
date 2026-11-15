"""Exact rational certificate for one index 1..4 and the other two >=5."""

import json
from fractions import Fraction


def harmonic(n: int, power: int = 1) -> Fraction:
    return sum((Fraction(1, k**power) for k in range(1, n + 1)), Fraction(0))


def certificate(i: int) -> dict[str, str | int]:
    h5 = harmonic(5)
    eta = h5 / 6
    theta = h5 / 36
    tail_bound = Fraction(7, 36)
    x = harmonic(i)
    p = harmonic(i, 2)
    a = Fraction(1, i + 1)
    ell = harmonic(i - 1)
    tau = harmonic(i, 3) - sum(
        (harmonic(n - 1) / n**2 for n in range(1, i + 1)), Fraction(0)
    )
    mu = max(Fraction(1, i), Fraction(5, 6 * i) + Fraction(i, 5 * (i + 1)))
    pair_bound = 2 * mu + Fraction(1, 3)
    c = 3 * x + 4 * a - ell - 1
    b = 2 * p - 2 * a * x - ell + 2 * a**2 - 2 * eta - 2 * tail_bound
    k_zeta = 6 * x - 3 * pair_bound - ell - Fraction(17, 3)
    k_rational = (
        tau + x * p - 4 * x * eta - 4 * a**2 * x - 8 * theta
        - 2 * a**3 - Fraction(1, 54) - p * (4 * x - Fraction(11, 3))
        - 2 * tail_bound * (2 * a + Fraction(1, 3) + 2 * x + 3)
    )
    minimum_rational = c * h5**2 + 2 * b * h5 + k_rational
    lower_bound = minimum_rational + k_zeta * (2 if k_zeta < 0 else 1)
    minimum_slope = c * h5 + b
    assert c > 0 and minimum_slope > 0 and lower_bound > 0
    return {
        "small_index": i,
        "bilinear_coefficient": str(c),
        "linear_coefficient": str(b),
        "constant_rational": str(k_rational),
        "constant_zeta2": str(k_zeta),
        "minimum_partial_slope": str(minimum_slope),
        "strict_rational_lower_bound": str(lower_bound),
    }


if __name__ == "__main__":
    print(json.dumps([certificate(i) for i in range(1, 5)], indent=2))
