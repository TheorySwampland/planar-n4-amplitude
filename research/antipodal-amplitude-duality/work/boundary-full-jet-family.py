# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""An all-weight kernel of complete period-free first-power boundary data."""

from itertools import combinations
from math import factorial
from pathlib import Path
import json

import sympy as sp

L = sp.symbols("L")


def differential_inverse(poly, shift):
    """Return (d/dL-shift)^(-1) poly on the finite polynomial space."""
    result = sp.Integer(0)
    derivative = sp.expand(poly)
    power = 1
    while derivative != 0:
        result -= derivative / sp.Integer(shift)**power
        derivative = sp.diff(derivative, L)
        power += 1
    return sp.expand(result)


def infinity_coefficients(word, depth=2):
    """Period-free x^-r coefficients for symbol-order H_word, r<=depth."""
    coefficients = [sp.Integer(1)] + [sp.Integer(0)]*depth
    for n, letter in enumerate(word, 1):
        old = coefficients
        coefficients = [L**n / factorial(n)]
        for r in range(1, depth+1):
            forcing = (sum((-1)**j * old[r-j] for j in range(r+1))
                       if letter == "T" else old[r])
            coefficients.append(differential_inverse(forcing, r))
    return tuple(coefficients)


def zero_leading_coefficient(word):
    """Lowest x-power and its log polynomial at x=0."""
    power = 0
    coefficient = sp.Integer(1)
    for letter in word:
        if letter == "T":
            power += 1
        if power == 0:
            coefficient = sp.integrate(coefficient, L)
        else:
            coefficient = differential_inverse(coefficient, -power)
    return power, sp.expand(coefficient)


def patterns(n):
    positions = tuple(range(2, n-1))
    result = []
    for count in range(1, len(positions)+1):
        for occupied in combinations(positions, count):
            if any(b-a == 1 for a, b in zip(occupied, occupied[1:])):
                continue
            word = "".join("T" if j in occupied or j == n else "A"
                           for j in range(1, n+1))
            result.append((occupied, word))
    return result


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def finite_jet_cube(depth):
    n = 4*depth + 4
    fixed = set(range(2, 2*depth+1, 2)) | {n}
    optional = tuple(range(2*depth+2, 4*depth+3, 2))
    result = {}
    for size in range(len(optional)+1):
        for selected in combinations(optional, size):
            occupied = fixed | set(selected)
            word = "".join("T" if j in occupied else "A"
                           for j in range(1, n+1))
            assert word[0] == "A" and word[-1] == "T" and "TT" not in word
            result[word] = (-1)**size
    return result


def main():
    count_record = {}
    for n in range(6, 11):
        candidates = patterns(n)
        assert len(candidates) == fibonacci(n-1)-1
        incidence = sp.Matrix([
            [1] + [int(j in occupied) for j in range(2, n-1)]
            for occupied, _ in candidates
        ]).T
        rank = incidence.rank()
        assert rank == n-2
        assert len(candidates)-rank == fibonacci(n-1)-n+1
        count_record[n] = {
            "word_count": len(candidates), "first_boundary_rank": rank,
            "kernel_dimension": len(candidates)-rank,
        }

    rectangle = {
        "ATATAAAT": 1, "ATAATAAT": -1,
        "AAATAAAT": -1, "AAAATAAT": 1,
    }
    infinity = [sp.Integer(0)]*3
    small_second = sp.Integer(0)
    word_record = {}
    for w, c in rectangle.items():
        coeff = infinity_coefficients(w)
        power, low = zero_leading_coefficient(w)
        assert power >= 2
        for j in range(3):
            infinity[j] += c*coeff[j]
        if power == 2:
            small_second += c*low
        word_record[w] = {
            "coefficient": c,
            "large_first": str(coeff[1]),
            "small_power": power,
            "small_leading": str(low),
        }
    infinity = [sp.expand(x) for x in infinity]
    small_second = sp.expand(small_second)
    assert infinity[0] == infinity[1] == 0
    assert infinity[2] != 0 and small_second != 0

    # At u=1/2, A_a=A_c=1/v+O(1), A_b=4v+O(v^2).
    # Since the rectangle's zeroth/first large terms vanish, no subleading
    # argument conversion enters its second-power coefficient.
    ell, log_four = sp.symbols("ell_v log_four")
    midpoint_second = sp.expand(
        2*infinity[2].subs(L, -ell)
        + 16*small_second.subs(L, ell+log_four)
    )
    assert midpoint_second != 0
    assert midpoint_second.coeff(ell, 4) == sp.Rational(1, 3)
    cube_record = {}
    for depth in range(3):
        cube = finite_jet_cube(depth)
        large = [sp.Integer(0)]*(depth+2)
        low = sp.Integer(0)
        for word, coefficient in cube.items():
            values = infinity_coefficients(word, depth+1)
            for r, value in enumerate(values):
                large[r] += coefficient*value
            small_power, small_value = zero_leading_coefficient(word)
            assert small_power >= depth+1
            if small_power == depth+1:
                low += coefficient*small_value
        large = [sp.expand(value) for value in large]
        assert all(value == 0 for value in large[:depth+1])
        assert large[-1] != 0 and sp.expand(low) != 0
        cube_record[depth] = {
            "weight": 4*depth+4, "binary_word_coefficient": cube,
            "large_coefficients_through_depth": [str(value) for value in large[:-1]],
            "large_next_coefficient": str(large[-1]),
            "small_first_possible_power": depth+1,
            "small_first_coefficient": str(sp.expand(low)),
        }
    result = {
        "scope": "All-weight constructive kernel of complete period-free leading and first-power boundary coefficients within the stated constrained MPL family",
        "alphabet": {"A": "log(x)", "T": "log(1+x)"},
        "MPL_lift": "H_VA(x)=int_0^x H_V(t)dt/t; H_VT(x)=int_0^x H_V(t)dt/(1+t), tangential zero basepoint",
        "cyclic_arguments": ["a=u/(v*w)", "b=v/(u*w)", "c=w/(u*v)"],
        "constraints": "First abc, final def, S3, integrability, no distinct def neighbors, no ad/be/cf",
        "rank_proof": "Distinct-degree position polynomials and affine span of nonempty independent-set incidence vectors",
        "kernel_dimension": "F_(n-1)-n+1 for n>=6",
        "finite_count_check": count_record,
        "weight_eight_rectangle": word_record,
        "rectangle_large_zeroth": str(infinity[0]),
        "rectangle_large_first": str(infinity[1]),
        "rectangle_large_second": str(infinity[2]),
        "rectangle_small_second": str(small_second),
        "rectangle_fixed_u_midpoint_second": str(midpoint_second),
        "finite_jet_cube": cube_record,
        "cube_all_weight_theorem": "For every P>=0, a nonzero constrained weight-(4P+4) MPL symbol has zero complete period-free boundary expansion through v^P on all three collinear edges",
        "period_qualification": "Projection removes positive-weight endpoint periods; full physical function equality is not claimed",
        "proof": "boundary-full-jet-family.md",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "count": count_record, "rectangle_first_zero": True,
        "rectangle_large_second": str(infinity[2]),
        "rectangle_small_second": str(small_second),
        "cube_checked_depth": list(cube_record),
    }, indent=2))


if __name__ == "__main__":
    main()
