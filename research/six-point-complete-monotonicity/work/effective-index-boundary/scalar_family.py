#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact all-k scalar-hexagon families for fixed 0<=i<=j<=4.

Write phi_(i,j,k)=R_ij(k)*T_k+S_ij(k), T_k=2*zeta(2)-H_k^(2).
The rational recurrence for S and the supplied closed form of R are resolved
into simple poles (A_r*T_k+B_r)/(k+r). All manipulations are symbolic over Q;
there is no numerical evaluation or finite-k coefficient scan.
"""

import argparse
import json
import time
from functools import cache
from pathlib import Path

import sympy as sp

k = sp.Symbol("k")


def rational_source(i, j):
    if i == j == 0:
        raise ValueError("The (0,0) family is the supplied initial condition.")
    if i == 0 or j == 0:
        return sp.Rational(1, (i+j)**2)
    return sp.Rational(1, i*j)


@cache
def r_family(i, j):
    if i < 0 or j < 0:
        return sp.S.Zero
    return sp.cancel(sp.binomial(i+j, i)*sp.rf(k+1, i)*sp.rf(k+1, j)
                     /sp.rf(k+1, i+j+1))


@cache
def s_family(i, j):
    if i < 0 or j < 0 or i == j == 0:
        return sp.S.Zero
    return sp.cancel(((i+k)*s_family(i-1, j)+(j+k)*s_family(i, j-1)
                      -rational_source(i, j))/(i+j+k+1))


def partial_fraction(expression, maximum_shift):
    """Extract rational residues and reconstruct the entire rational function."""
    residues = []
    for shift in range(1, maximum_shift+1):
        residue = sp.cancel((k+shift)*expression).subs(k, -shift)
        if residue.is_Rational is not True:
            raise ArithmeticError("A coefficient was not a rational simple-pole residue.")
        residues.append(residue)
    reconstructed = sum((residue/(k+shift)
                         for shift, residue in enumerate(residues, start=1)), sp.S.Zero)
    residual = sp.cancel(expression-reconstructed)
    if residual != 0:
        raise ArithmeticError("The proposed simple-pole list does not reconstruct the function.")
    return residues, residual


def family_record(i, j):
    r, s = r_family(i, j), s_family(i, j)
    maximum_shift = i+j+1
    a, r_residual = partial_fraction(r, maximum_shift)
    b, s_residual = partial_fraction(s, maximum_shift)
    if i == j == 0:
        recurrence_residual = sp.cancel(r-1/(k+1))
    else:
        recurrence_residual = sp.cancel(
            (i+j+k+1)*r-(i+k)*r_family(i-1, j)-(j+k)*r_family(i, j-1)
        )
    if recurrence_residual != 0:
        raise ArithmeticError("The supplied R formula does not satisfy its rational recurrence.")
    return {
        "index": [i, j], "k_scope": "all integers k>=0",
        "R": str(r), "S": str(s),
        "R_partial_fraction": str(sp.apart(r, k)),
        "S_partial_fraction": str(sp.apart(s, k)),
        "r_min": 1, "r_max": maximum_shift,
        "A": [str(value) for value in a],
        "B": [str(value) for value in b],
        "pole": [{"r": shift, "A": str(ar), "B": str(br)}
                 for shift, (ar, br) in enumerate(zip(a, b), start=1)],
        "symbolic_residual": {
            "R_reconstruction": str(r_residual),
            "S_reconstruction": str(s_residual),
            "R_recurrence": str(recurrence_residual),
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("scalar-family.json"))
    args = parser.parse_args()
    start = time.monotonic()
    families = [family_record(i, j) for i in range(5) for j in range(i, 5)]
    record = {
        "scope": "Exact symbolic families for 0<=i<=j<=4 and every integer k>=0; no k sampling.",
        "T_k": "2*zeta(2)-H_k^(2)",
        "representation": "phi_(i,j,k)=sum_(r=1)^(i+j+1) (A_r*T_k+B_r)/(k+r)",
        "R_closed_form": "binomial(i+j,i)*rising(k+1,i)*rising(k+1,j)/rising(k+1,i+j+1)",
        "S_initial": "S_(0,0)=0; negative fixed indices give zero",
        "S_recurrence": "S_(i,j)=((i+k)*S_(i-1,j)+(j+k)*S_(i,j-1)-q_(i,j))/(i+j+k+1)",
        "q_source": "1/(i+j)^2 if exactly one fixed index is zero; 1/(i*j) if both are positive",
        "list_convention": "A and B lists contain all shifts r=1,...,r_max, including zero entries.",
        "symmetry": "Exchange of i,j gives the same family.",
        "sympy_version": sp.__version__,
        "family_count": len(families), "family": families,
        "seconds": time.monotonic()-start,
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"family_count": len(families), "all_symbolic_residuals_zero": True,
                      "output": str(args.output), "seconds": record["seconds"]}), flush=True)


if __name__ == "__main__":
    main()
