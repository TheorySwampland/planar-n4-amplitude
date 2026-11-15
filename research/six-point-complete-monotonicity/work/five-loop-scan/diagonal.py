#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Evaluate full non-cosmic hexagon basis along the Euclidean diagonal.

The rational coordinate t satisfies x=(1-t²)/4 and u=v=w=x.
The weight-graded system is Fuchsian with four poles. Taylor propagation
uses the supplied boundary at (1,1,1), including its regular-singular start.
No asymptotic boundary approximation is made. Numerical, not interval certified.
"""

import argparse
import json
import sys
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from mathematica_number import mathematica_real


def rational(value):
    pieces = value.split("/")
    return mp.mpf(pieces[0])/mp.mpf(pieces[1]) if len(pieces) == 2 else mp.mpf(value)


class System:
    def __init__(self, path=BASE/"system.json"):
        self.raw = json.loads(path.read_text())
        self.size = sum(self.raw["dimension"])
        self.matrix = {
            letter: [(i, j, rational(c)) for i, j, c in triples]
            for letter, triples in self.raw["matrix"].items()
        }
        self.boundary = [mathematica_real(item["numeric"])
                         for item in self.raw["boundary"]]
        self.amplitude = {int(loop): [(i, rational(c)) for i, c in terms]
                          for loop, terms in self.raw["amplitude"].items()}
        ordinary = self.combine({"u": 1, "v": 1, "w": 1})
        complement = self.combine({"1-u": 1, "1-v": 1, "1-w": 1})
        odd = self.combine({"yu": 1, "yv": 1, "yw": 1})
        self.poles = [mp.mpf(1), mp.mpf(-1), 1j*mp.sqrt(3), -1j*mp.sqrt(3)]
        self.residue = [self.add(ordinary, odd), self.add(ordinary, odd, -1),
                        complement, complement]

    def combine(self, coefficients):
        values = {}
        for letter, scale in coefficients.items():
            for i, j, c in self.matrix[letter]:
                values[i, j] = values.get((i, j), 0)+scale*c
        return [(i, j, c) for (i, j), c in values.items() if c]

    @staticmethod
    def add(first, second, factor=1):
        values = {(i, j): c for i, j, c in first}
        for i, j, c in second:
            values[i, j] = values.get((i, j), 0)+factor*c
        return [(i, j, c) for (i, j), c in values.items() if c]

    def apply(self, matrix, vector):
        result = [mp.mpf(0)]*self.size
        for i, j, c in matrix:
            result[i] += c*vector[j]
        return result

    def series(self, center, value, order, singular=None):
        """Return Taylor coefficients; singular selects a pole at the center."""
        active = [p for p in range(4) if p != singular]
        convolution = {p: [mp.mpf(0)]*self.size for p in active}
        coefficients = [value]
        for degree in range(1, order+1):
            rhs = [mp.mpf(0)]*self.size
            for p in active:
                convolution[p] = [(a-b)/(center-self.poles[p])
                                  for a, b in zip(coefficients[-1], convolution[p])]
                term = self.apply(self.residue[p], convolution[p])
                rhs = [a+b for a, b in zip(rhs, term)]
            next_coefficient = [a/degree for a in rhs]
            if singular is not None:
                power = next_coefficient
                # Every residue lowers weight, hence its eleventh power vanishes.
                for _ in range(10):
                    power = [a/degree for a in self.apply(self.residue[singular], power)]
                    next_coefficient = [a+b for a, b in zip(next_coefficient, power)]
            coefficients.append(next_coefficient)
        return coefficients

    @staticmethod
    def evaluate(coefficients, step):
        result = coefficients[-1]
        for coefficient in reversed(coefficients[:-1]):
            result = [a+step*b for a, b in zip(coefficient, result)]
        return result

    def amplitudes(self, value):
        return {loop: mp.fsum(c*value[i] for i, c in terms)
                for loop, terms in self.amplitude.items()}

    def transport(self, target, order=80, fraction="0.3", initial=None):
        fraction = mp.mpf(fraction)
        if initial is None:
            center = self.poles[2]
            value = self.boundary
            residue_error = max(abs(z) for z in self.apply(self.residue[2], value))
            record = [{"regular_singular_residual": mp.nstr(residue_error, 8)}]
            singular = 2
            endpoints = [mp.mpf(0), target]
        else:
            center = mp.sqrt(1-4*mp.mpf(initial["x"]))
            value = [mp.mpc(real, imag) for real, imag in initial["basis"]]
            record = [{"continued_from_x": initial["x"]}]
            singular = None
            endpoints = [target]
        for endpoint in endpoints:
            while abs(endpoint-center) > mp.eps*10:
                radius = min(abs(center-p) for i, p in enumerate(self.poles) if i != singular)
                distance = min(abs(endpoint-center), fraction*radius)
                step = (endpoint-center)/abs(endpoint-center)*distance
                start = time.monotonic()
                series = self.series(center, value, order, singular)
                value = self.evaluate(series, step)
                final_term = max(abs(v*step**order) for v in series[-1])
                center += step
                record.append({"center": [mp.nstr(mp.re(center), 30), mp.nstr(mp.im(center), 30)],
                               "last_term_norm": mp.nstr(final_term, 8),
                               "seconds": time.monotonic()-start})
                print(json.dumps(record[-1]), flush=True)
                singular = None
        return value, record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--x", default="0.1")
    parser.add_argument("--digits", type=int, default=80)
    parser.add_argument("--order", type=int, default=100)
    parser.add_argument("--start", type=Path)
    parser.add_argument("--output", type=Path, default=BASE/"diagonal-point.json")
    args = parser.parse_args()
    mp.dps = args.digits
    system = System()
    x = mp.mpf(args.x)
    if not 0 < x < mp.mpf("0.25"):
        raise ValueError("The endpoint x must lie in (0, 1/4).")
    t = mp.sqrt(1-4*x)
    initial = json.loads(args.start.read_text()) if args.start else None
    if initial and args.digits > initial["digits"]:
        raise ValueError("Cannot increase the precision of an already transported starting value.")
    value, transport = system.transport(t, args.order, initial=initial)
    amplitudes = system.amplitudes(value)
    result = {
        "x": args.x, "t": mp.nstr(t, args.digits),
        "digits": args.digits, "order": args.order, "transport": transport,
        "starting_point_file": str(args.start) if args.start else None,
        "max_imaginary_part": mp.nstr(max(abs(mp.im(z)) for z in value), 12),
        "amplitude": {loop: [mp.nstr(mp.re(v), args.digits), mp.nstr(mp.im(v), 12)]
                      for loop, v in amplitudes.items()},
        "basis": [[mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), args.digits)] for z in value]
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("basis", "transport")}), flush=True)


if __name__ == "__main__":
    main()
