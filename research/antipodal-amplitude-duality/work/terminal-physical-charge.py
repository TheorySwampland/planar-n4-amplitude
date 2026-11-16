"""Test the charge-conjugate transfer Ward identity on the Born FF kernel.

The operators and kernel are equations Tstates, DMi, and 1pptr in the
versioned TeX source of arXiv:2105.13367v2.  Run with uv run --with sympy.
"""

import itertools
import json
from pathlib import Path

import sympy as s

x, y, z = s.symbols("x y z", nonzero=True)


def simplify(poly):
    return {mask: s.cancel(value) for mask, value in poly.items() if value != 0}


def add(*polys):
    out = {}
    for poly in polys:
        for mask, value in poly.items():
            out[mask] = out.get(mask, 0)+value
    return simplify(out)


def scale(poly, coefficient):
    return {mask: coefficient*value for mask, value in poly.items()}


def ntheta(mask, site):
    return ((mask >> (4*site)) & 15).bit_count()


def first(poly, spectral, site, barred=False):
    coordinate = (x, y)[site]
    out = {}
    for mask, value in poly.items():
        a = ntheta(mask, site)
        if barred:
            a = 4-a
        out[mask] = (spectral+s.I-s.I*a/2)*value-s.I*coordinate*s.diff(value, coordinate)/2
    return simplify(out)


def dm(poly, spectral, site, kind, barred=False):
    out = {}
    for mask, value in poly.items():
        a = ntheta(mask, site)
        branch_a = 4-a if barred else a
        if kind == "M" and branch_a > 2:
            part = {mask: -s.I*value}
        else:
            use_bar = barred if branch_a <= 2 else not barred
            part = first({mask: value}, spectral, site, use_bar)
        out = add(out, part)
    return out


def theta_derivative(poly, destination, source):
    out = {}
    for mask, value in poly.items():
        for index in range(4):
            old, new = 4*source+index, 4*destination+index
            if not (mask >> old) & 1:
                continue
            sign = (-1)**((mask & ((1 << old)-1)).bit_count())
            after = mask ^ (1 << old)
            if (after >> new) & 1:
                continue
            sign *= (-1)**((after & ((1 << new)-1)).bit_count())
            after |= 1 << new
            out[after] = out.get(after, 0)+sign*value
    return simplify(out)


def transfer(poly, barred=False):
    # On total Grassmann degree four, the coefficient of z in T-Tbar is
    # identically zero.  The mixing terms are independent of z as well.
    direct = first(first(poly, s.Integer(0), 1, barred), s.Integer(0), 0, barred)
    mpart = dm(dm(poly, s.I/2, 1, "M", barred), -s.I/2, 0, "M", not barred)
    mpart = theta_derivative(mpart, 1 if barred else 0, 0 if barred else 1)
    dpart = dm(dm(poly, s.I/2, 1, "D", barred), -s.I/2, 0, "D", not barred)
    return add(direct, scale(mpart, (1 if barred else -1)*x/y), scale(dpart, -x*x/(y*y)))


def antisymmetric_basis(number_first):
    out = {}
    for p in itertools.permutations(range(4)):
        inversions = sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        sequence = [p[i]+(0 if i < number_first else 4) for i in range(4)]
        reorder = sum(sequence[i] > sequence[j] for i in range(4) for j in range(i+1, 4))
        mask = sum(1 << index for index in sequence)
        out[mask] = out.get(mask, 0)+s.Rational((-1)**(inversions+reorder), 24)
    return simplify(out)


def main():
    denominator = x*y+1/(x*y)+2*x/y
    basis = [antisymmetric_basis(a) for a in range(5)]
    kernel = add(scale(add(basis[0], basis[4]), denominator**-3),
                 scale(add(basis[3], scale(basis[1], -1)), -2*denominator**-2),
                 scale(basis[2], 3/denominator))
    difference = add(transfer(kernel), scale(transfer(kernel, barred=True), -1))
    expected = {240: 4*x*x/denominator**3, 15: -4*x*x/denominator**3}
    assert all(s.cancel(difference.get(mask, 0)-expected.get(mask, 0)) == 0
               for mask in set(difference) | set(expected))
    nonzero = {str(mask): str(s.factor(value)) for mask, value in difference.items() if value != 0}
    r, q, xi = s.symbols("r q xi")
    eigenvalue = s.expand((z-r-s.I*xi)*(z-q+s.I*xi)
                         -(z-r+s.I*xi)*(z-q-s.I*xi))
    assert s.expand(eigenvalue-2*s.I*xi*(q-r)) == 0
    result = {"ward_residual_nonzero": nonzero,
              "naive_coordinate_ward_identity": not bool(nonzero),
              "raw_coordinate_residual_checked": True,
              "two_particle_eigenvalue_difference": str(eigenvalue),
              "source": "arXiv:2105.13367v2: Tstates, DMi, 1pptr, Fulleq"}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
