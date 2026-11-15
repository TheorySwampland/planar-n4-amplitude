"""Reproduce the formal harmonic regrouping and rational interior margin.

Run with: uv run --with sympy python effective-domination.py
No Taylor coefficient box is evaluated.
"""

import sympy as sp


def main():
    h = sp.symbols("h0:3")
    a = sp.symbols("a0:3")
    delta = sp.symbols("d0:3")
    cube_sum = sp.symbols("c0:3")
    xi = sp.symbols("q0:3")
    zeta = sp.Symbol("Z")
    pairs = [(0, 1), (1, 2), (2, 0)]
    cycles = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    lower = 0
    pair_lower = {}
    tail = 0
    for i, j in pairs:
        x, y = h[i], h[j]
        aa, bb = a[i], a[j]
        dd, ee = delta[i], delta[j]
        cc, ff = cube_sum[i], cube_sum[j]
        pp, qq = xi[i], xi[j]
        shifted_xi_i = pp + 2 * aa**3 - aa * dd
        shifted_xi_j = qq + 2 * bb**3 - bb * ee
        physical = (
            (x + aa) * (y + bb) * (x + y + aa + bb) / 2
            + sp.Rational(3, 2) * zeta * (x + y + aa + bb)
            - sp.Rational(3, 2)
            * ((x + aa) * (ee - bb**2) + (y + bb) * (dd - aa**2))
            - cc - aa**3 - ff - bb**3
            + shifted_xi_i + shifted_xi_j
        )
        three_jensen = (
            (x**3 + y**3) / 2
            + sp.Rational(3, 2) * (aa + bb) * (x - y)**2
            + sp.Rational(3, 2) * zeta * (x + y)
            + sp.Rational(3, 2) * (x - y) * (dd - ee)
            - 2 * (cc + ff) + sp.Rational(3, 2) * (pp + qq)
        )
        pair_tail = aa * (1 - bb) / (1 - aa) + bb * (1 - aa) / (1 - bb)
        three_variance = (
            sp.Rational(3, 2)
            * (2 * cc + 2 * ff - pp - qq
               + dd * (aa + y + bb - 1)
               + ee * (bb + x + aa - 1))
            - 3 * zeta * pair_tail
        )
        pair_lower[(i, j)] = physical + three_jensen + three_variance
        lower += pair_lower[(i, j)]
        tail += pair_tail

    elementary = (
        sum(x**3 for x in h)
        + sum(h[i] * (h[j] - h[k])**2 / 2 for i, j, k in cycles)
        + 3 * zeta * sum(h)
        + sum((delta[i] - delta[j]) * (h[j] - h[i]) / 2 for i, j in pairs)
        + sum(xi)
        + sum(a[i] * (3 * h[i]**2 + 2 * (h[j] - h[k])**2
                      + 3 * zeta + delta[i] + 2 * delta[j] + 2 * delta[k])
              + 4 * (a[i]**2 * h[i] + a[i]**3) for i, j, k in cycles)
    )
    grouped = (
        3 * sp.prod(h) + 3 * zeta * sum(h) + sum(xi) - 3 * zeta * tail
        + sum(a[i] * (-2 * h[i] * h[j] - 2 * h[i] * h[k] + 4 * h[j] * h[k])
              + a[i]**2 * (-4 * h[i] + 2 * h[j] + 2 * h[k])
              + delta[i] * (-2 * a[j] - 2 * a[k] + 4 * h[i] - 2 * h[j] - 2 * h[k] - 3)
              for i, j, k in cycles)
        + sum(a[i] * a[j] * (h[i] + h[j])
              + 2 * a[i] * a[j] * (a[i] + a[j]) for i, j in pairs)
        - 2 * sum(aa**3 for aa in a)
    )
    assert sp.expand(lower - elementary - grouped) == 0

    h5 = sp.Rational(137, 60)
    minimum = sp.expand(2 * h5**3 - 5 * h5**2
                        + 3 * (2 * zeta - sp.Rational(8, 9)) * h5
                        - sp.Rational(28, 5) * zeta - sp.Rational(13, 6))
    assert minimum == sp.Rational(81, 10) * zeta - sp.Rational(1135597, 108000)
    certified_lower = minimum.subs(zeta, sp.Rational(3, 2))
    assert certified_lower == sp.Rational(176603, 108000)
    assert certified_lower > 0
    derivative_minimum = sp.expand(2 * h5**2 - sp.Rational(10, 3) * h5
                                   + 2 * zeta - sp.Rational(8, 9))
    assert derivative_minimum == sp.Rational(3469, 1800) + 2 * zeta

    # Optional stronger zero-index lower gap, using the exact axis surplus
    # 3 A^m_(0,i) >= v_i/2 + 3 H_i^2/2 + 3 zeta_2/2 + 3.
    axis_lower = 0
    for i in (1, 2):
        x, aa, dd, cc, pp = h[i], a[i], delta[i], cube_sum[i], xi[i]
        physical_axis = (
            x**2 / 2 + aa * x + 2 * aa**2 + 2 * x + 2 * aa
            + zeta / 2 + 1 - (sp.Rational(3, 2) + aa) * dd
            - cc + pp + aa**3
        )
        vi = (x**3 + 3 * zeta * x - x * dd + pp
              + aa * (3 * x**2 + 3 * zeta - 2 * dd)
              + 4 * aa**2 * x + 4 * aa**3)
        axis_lower += physical_axis + vi / 2 + sp.Rational(3, 2) * (x**2 + zeta) + 3
    zero_elementary = elementary.subs({h[0]: 0, a[0]: 1, delta[0]: zeta, xi[0]: 0})
    y, z = h[1], h[2]
    b, c = a[1], a[2]
    e, f = delta[1], delta[2]
    zero_tail = b * (1 - c) / (1 - b) + c * (1 - b) / (1 - c)
    zero_grouped = (
        (4 - 2 * b - 2 * c) * y * z + (zeta + 2) * (y + z) + 4
        - cube_sum[1] - cube_sum[2] + sp.Rational(3, 2) * (xi[1] + xi[2])
        - zeta * (2 * (b + c) + 3 * zero_tail)
        + 2 * b * c * (b + c) + 2 * (b**2 + c**2) + 2 * (b + c)
        + b * c * (y + z) + b * y + c * z
        + 2 * b**2 * (z - y) + 2 * c**2 * (y - z)
        + e * (-sp.Rational(5, 2) * b - 2 * c + 2 * y - 2 * z - 5)
        + f * (-2 * b - sp.Rational(5, 2) * c - 2 * y + 2 * z - 5)
    )
    assert sp.expand(axis_lower + pair_lower[(1, 2)] - zero_elementary - zero_grouped) == 0
    print("Formal harmonic identity: exact")
    print("Optional zero-index harmonic identity: exact")
    print("16 e_ijk lower bound for i,j,k >= 5:", minimum)
    print("Certified positive lower bound:", certified_lower)


if __name__ == "__main__":
    main()
