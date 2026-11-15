#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certified enclosure of ζ(5,3)=sum_{n>m>=1} n^-5 m^-3.

Euler--Maclaurin accelerates the outer tail after using
H_(n-1)^(3)=ζ(3)-ζ(3,n). Its first omitted term bounds the
analytic remainder. Arb encloses the finite arithmetic and Hurwitz zeta calls.
This never identifies ζ(5,3) with the Hurwitz function ζ(5,3).
"""

import argparse
import json
import time
from pathlib import Path

import flint
from flint import arb, ctx


def evaluate(cutoff=1000, terms=40, digits=230):
    if cutoff < 2 or terms < 1 or digits < 20:
        raise ValueError("Require cutoff>=2, terms>=1, digits>=20.")
    ctx.dps = digits
    start = time.monotonic()
    harmonic = arb(0)
    prefix = arb(0)
    for n in range(1, cutoff):
        prefix += harmonic/arb(n)**5
        harmonic += 1/arb(n)**3

    # True Hurwitz zeta appears only in these single-index outer tail sums.
    tail = arb(3).zeta()*arb(5).zeta(cutoff)
    tail -= arb(7).zeta(cutoff)/2 + arb(8).zeta(cutoff)/2
    for k in range(1, terms+1):
        coefficient = arb.bernoulli(2*k)*(2*k+1)/2
        tail -= coefficient*arb(2*k+7).zeta(cutoff)
    approximation = prefix+tail
    error = abs(arb.bernoulli(2*terms+2))*(2*terms+3)/2
    error *= arb(2*terms+9).zeta(cutoff)
    enclosure = approximation+arb(0, error.upper())
    return {
        "definition": "sum_{n>m>=1} n^(-5) m^(-3)",
        "cutoff": cutoff, "euler_maclaurin_terms": terms,
        "working_decimal_digits": digits, "python_flint_version": flint.__version__,
        "value": enclosure.str(200, radius=False, more=True),
        "enclosure": enclosure.str(215, more=True),
        "analytic_remainder_bound": error.str(20, more=True),
        "finite_arithmetic_ball": approximation.str(235, more=True),
        "relative_accuracy_bits": enclosure.rel_accuracy_bits(),
        "seconds": time.monotonic()-start,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", type=int, default=1000)
    parser.add_argument("--terms", type=int, default=40)
    parser.add_argument("--digits", type=int, default=230)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = evaluate(args.cutoff, args.terms, args.digits)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
