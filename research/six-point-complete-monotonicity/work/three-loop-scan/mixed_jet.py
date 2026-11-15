#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Mixed Taylor jets of full E3 from interior hexagon-basis values.

The coproduct differential determines every nonconstant Taylor coefficient.
The signed coefficient of E3 is -[s^i t^j r^k] E3(x(1-s),x(1-t),x(1-r)).
"""

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from two_loop_scan import Jet
from diagonal import System


def compositions(total, dimension):
    if dimension == 1:
        yield (total,)
    else:
        for first in range(total+1):
            for tail in compositions(total-first, dimension-1):
                yield (first,)+tail


class Algebra:
    def __init__(self, order, dimension=3):
        self.order, self.dimension = order, dimension
        self.keys = [key for d in range(order+1) for key in compositions(d, dimension)]
        self.index = {key: i for i, key in enumerate(self.keys)}
        self.degree = [sum(key) for key in self.keys]
        self.splits = []
        for key in self.keys:
            self.splits.append([
                (self.index[left], self.index[tuple(a-b for a, b in zip(key, left))])
                for left in itertools.product(*(range(k+1) for k in key))
            ])

    def constant(self, value):
        return Jet(self, [mp.mpc(value)]+[mp.mpf(0)]*(len(self.keys)-1))

    def variable(self, center, axis):
        result = self.constant(center)
        key = tuple(int(i == axis) for i in range(self.dimension))
        result.c[self.index[key]] = -mp.mpf(center)
        return result


def kernels(alg, center):
    u, v, w = [alg.variable(center, axis) for axis in range(3)]
    delta = (1-u-v-w)**2-4*u*v*w
    root = delta.sqrt()
    zp, zm = (u+v+w-1+root)/2, (u+v+w-1-root)/2
    letters = dict(zip(["u", "v", "w"], [u, v, w]))
    letters.update({"1-u": 1-u, "1-v": 1-v, "1-w": 1-w})
    letters.update({label: (x-zp)/(x-zm) for label, x in zip(["yu", "yv", "yw"], [u, v, w])})
    return {label: expression.log().euler() for label, expression in letters.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", type=Path, default=BASE/"diagonal-point.json")
    parser.add_argument("--order", type=int, default=10)
    parser.add_argument("--output", type=Path, default=BASE/"mixed-jet.json")
    args = parser.parse_args()
    point = json.loads(args.point.read_text())
    mp.dps = point["digits"]
    system = System()
    alg = Algebra(args.order)
    constant = [mp.mpc(real, imag) for real, imag in point["basis"]]
    kernel = kernels(alg, mp.mpf(point["x"]))
    basis = [alg.constant(value) for value in constant]
    offsets = system.raw["offset"]
    start = time.monotonic()
    for weight in range(1, 6):
        low, high = offsets[weight], offsets[weight+1]
        differentiated = {i: alg.constant(0) for i in range(low, high)}
        for letter, matrix in system.matrix.items():
            selected = [(i, j, c) for i, j, c in matrix if low <= i < high]
            product = {j: basis[j]*kernel[letter] for j in {entry[1] for entry in selected}}
            for i, j, c in selected:
                differentiated[i] += c*product[j]
        for i in range(low, high):
            basis[i] = differentiated[i].inverse_euler(constant[i])
        print(json.dumps({"weight": weight, "elapsed": time.monotonic()-start}), flush=True)
    amplitude = {
        loop: sum((c*basis[i] for i, c in system.amplitude[loop]), alg.constant(0))
        for loop in (1, 2)
    }
    e3_coeff = dict(system.amplitude[3])
    de3 = alg.constant(0)
    for letter, matrix in system.matrix.items():
        projected = {}
        for i, j, c in matrix:
            if i in e3_coeff:
                projected[j] = projected.get(j, 0)+e3_coeff[i]*c
        lower = sum((c*basis[j] for j, c in projected.items()), alg.constant(0))
        de3 += lower*kernel[letter]
    amplitude[3] = de3.inverse_euler(sum(c*constant[i] for i, c in system.amplitude[3]))
    h3 = amplitude[3]-amplitude[1]*amplitude[2]+amplitude[1]**3/3
    coordinates = [alg.variable(mp.mpf(point["x"]), axis) for axis in range(3)]
    u, v, w = coordinates
    discriminant_root = ((1-u-v-w)**2-4*u*v*w).sqrt()
    g549 = basis[offsets[5]+48]/discriminant_root
    kernel_diagnostic = [
        {"degree": key, "value": mp.nstr(mp.re(value), 45),
         "imaginary": mp.nstr(mp.im(value), 10)}
        for key, value in zip(alg.keys, g549.c)
    ]
    coefficient = [
        {"degree": key, "minus_E3": mp.nstr(-mp.re(e), 45),
         "minus_h3": mp.nstr(-mp.re(h), 45),
         "E3_imaginary": mp.nstr(mp.im(e), 10)}
        for key, e, h in zip(alg.keys, amplitude[3].c, h3.c)
    ]
    result = {
        "point": [point["x"]]*3, "source_point_file": str(args.point),
        "digits": point["digits"], "order": args.order,
        "coefficient_count": len(coefficient), "seconds": time.monotonic()-start,
        "negative_E3": [row for row in coefficient if mp.mpf(row["minus_E3"]) < 0],
        "negative_h3": [row for row in coefficient if mp.mpf(row["minus_h3"]) < 0],
        "max_imaginary_E3": mp.nstr(max(abs(mp.im(z)) for z in amplitude[3].c), 10),
        "kernel_g549_over_sqrt_delta": kernel_diagnostic,
        "coefficient": coefficient
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    summary = {k: v for k, v in result.items()
               if k not in ("coefficient", "kernel_g549_over_sqrt_delta", "negative_E3", "negative_h3")}
    summary.update({"negative_E3_count": len(result["negative_E3"]),
                    "negative_h3_count": len(result["negative_h3"]),
                    "first_negative_h3": result["negative_h3"][:1]})
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
