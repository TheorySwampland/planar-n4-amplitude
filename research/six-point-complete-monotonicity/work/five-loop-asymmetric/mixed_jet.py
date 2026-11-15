#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Independent mixed Taylor jets of full E5 at an asymmetric point in P.

The input stores point=[u0,v0,w0] and the transported projected basis.
The signed coefficient is -[s^i t^j r^k] E5(u0(1-s),v0(1-t),w0(1-r)).
The supplied amplitude vector fixes physical E5 in the prescribed a convention.
Weight dimensions and all basis indices come from the supplied system, allowing
an exactly dependency-pruned basis without hardcoded original state indices.
This computes numerical jets, not rigorous enclosures.
"""

import argparse
import importlib.util
import itertools
import json
import sys
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from two_loop_scan import Jet

_system_path = BASE.parent/"five-loop-scan"/"diagonal.py"
_system_spec = importlib.util.spec_from_file_location("five_loop_asymmetric_system", _system_path)
_system_module = importlib.util.module_from_spec(_system_spec)
_system_spec.loader.exec_module(_system_module)
System = _system_module.System


def compositions(total, dimension):
    if dimension == 1:
        yield (total,)
    else:
        for first in range(total+1):
            for tail in compositions(total-first, dimension-1):
                yield (first,)+tail


class Algebra:
    def __init__(self, order, dimension=3):
        if order < 0:
            raise ValueError("The Taylor order must be nonnegative.")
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
        if self.order:
            key = tuple(int(i == axis) for i in range(self.dimension))
            result.c[self.index[key]] = -mp.mpf(center)
        return result


def kernels(alg, centers):
    u, v, w = [alg.variable(center, axis) for axis, center in enumerate(centers)]
    root = ((1-u-v-w)**2-4*u*v*w).sqrt()
    zp, zm = (u+v+w-1+root)/2, (u+v+w-1-root)/2
    letters = dict(zip(["u", "v", "w"], [u, v, w]))
    letters.update({"1-u": 1-u, "1-v": 1-v, "1-w": 1-w})
    letters.update({label: (x-zp)/(x-zm)
                    for label, x in zip(["yu", "yv", "yw"], [u, v, w])})
    return {label: expression.log().euler() for label, expression in letters.items()}


def evaluate_jets(point, system_path, order):
    mp.dps = point["digits"]
    system = System(system_path)
    dimensions = system.raw["dimension"]
    offsets = system.raw["offset"]
    if len(dimensions) != 11 or offsets != [0]+list(itertools.accumulate(dimensions[:-1])):
        raise ValueError("Expected consistent weight-zero through weight-ten dimensions and offsets.")
    if not system.amplitude.get(5):
        raise ValueError("The system must specify the prescribed physical E5 amplitude vector.")
    if any(not offsets[10] <= i < system.size for i, _ in system.amplitude[5]):
        raise ValueError("The E5 amplitude vector must be supported at weight ten.")
    centers = [mp.mpf(x) for x in point["point"]]
    if len(centers) != 3:
        raise ValueError("The point must have three independent coordinates.")
    delta = (1-sum(centers))**2-4*mp.fprod(centers)
    if not (all(x > 0 for x in centers) and sum(centers) < 1 and delta > 0):
        raise ValueError("The Taylor center must lie in P.")
    constant = [mp.mpc(real, imag) for real, imag in point["basis"]]
    if len(constant) != system.size:
        raise ValueError("The point's basis vector does not match the projected system.")
    alg = Algebra(order)
    kernel = kernels(alg, centers)
    basis = [alg.constant(value) for value in constant]
    start = time.monotonic()
    for weight in range(1, 10):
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
    e5_coeff = dict(system.amplitude[5])
    de5 = alg.constant(0)
    for letter, matrix in system.matrix.items():
        projected = {}
        for i, j, c in matrix:
            if i in e5_coeff:
                projected[j] = projected.get(j, 0)+e5_coeff[i]*c
        lower = sum((c*basis[j] for j, c in projected.items()), alg.constant(0))
        de5 += lower*kernel[letter]
    amplitude5 = de5.inverse_euler(sum(c*constant[i] for i, c in system.amplitude[5]))
    coefficient = [
        {"degree": key, "minus_E5": mp.nstr(-mp.re(value), 45),
         "imaginary": mp.nstr(-mp.im(value), 10)}
        for key, value in zip(alg.keys, amplitude5.c)
    ]
    return {
        "point": [mp.nstr(x, point["digits"]) for x in centers],
        "system_file": str(system_path), "digits": point["digits"], "order": order,
        "system_dimensions": dimensions,
        "scaling": "(-1)^(5+i+j+k) u0^i v0^j w0^k/(i!j!k!) times d_u^i d_v^j d_w^k E5",
        "coefficient_count": len(coefficient), "seconds": time.monotonic()-start,
        "negative_minus_E5": [row for row in coefficient if mp.mpf(row["minus_E5"]) < 0],
        "max_imaginary_E5": mp.nstr(max(abs(mp.im(z)) for z in amplitude5.c), 10),
        "coefficient": coefficient,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", type=Path, default=BASE/"point.json")
    parser.add_argument("--system", type=Path, default=BASE/"system.json")
    parser.add_argument("--order", type=int, default=6)
    parser.add_argument("--output", type=Path, default=BASE/"mixed-jet.json")
    args = parser.parse_args()
    point = json.loads(args.point.read_text())
    result = evaluate_jets(point, args.system, args.order)
    result["source_point_file"] = str(args.point)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    summary = {k: v for k, v in result.items() if k not in ("coefficient", "negative_minus_E5")}
    summary.update({"negative_minus_E5_count": len(result["negative_minus_E5"]),
                    "first_negative_minus_E5": result["negative_minus_E5"][:1]})
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
