"""All-negative planar-invariant lift of the lower six-point discriminant chamber."""

import json
import sympy as sp


def main():
    a, b, c = sp.symbols("a b c")
    pair = [-a, -b, -c, -a, -b, -c]

    def distance(i, j):
        i, j = i % 6, j % 6
        gap = (j-i) % 6
        if gap in (0, 1, 5):
            return sp.Integer(0)
        if gap == 2:
            return pair[i]
        if gap == 3:
            return sp.Integer(-1)
        return pair[j]

    gram = sp.Matrix(6, 6, lambda i, j: (
        distance(i, j+1)+distance(i+1, j)-distance(i, j)-distance(i+1, j+1)
    ))
    surface = a*a+b*b+c*c+2*a*b*c-1
    second = a*a+b*b+c*c-2*a*b-2*b*c-2*c*a+2*a+2*b+2*c-3
    determinant = sp.factor(gram[:5, :5].det())
    expected = -2*surface*second
    sign_identity = sp.expand(second+2*((1-a)*(1-b)*(1-c)+2*a*b*c)-surface)
    assert gram == gram.T
    assert gram*sp.ones(6, 1) == sp.zeros(6, 1)
    assert all(gram[i, i] == 0 for i in range(6))
    assert sp.expand(determinant-expected) == 0
    assert sign_identity == 0
    symmetric = gram.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 2), c: sp.Rational(1, 2)})
    print(json.dumps({
        "principal_five_determinant": str(determinant),
        "surface_equation": str(surface),
        "second_factor": str(second),
        "symmetric_point_rank": symmetric.rank(),
        "symmetric_point_eigenvalue_multiplicity": {
            str(eigenvalue): count for eigenvalue, count in symmetric.eigenvals().items()
        },
        "all_polynomial_residuals_zero": True,
    }, indent=2))


if __name__ == "__main__":
    main()
