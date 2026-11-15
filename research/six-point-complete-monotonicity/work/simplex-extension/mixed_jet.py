#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Independent mixed E3 jets for a diagnostic on the positive simplex.

The input stores point=[u0,v0,w0] and the transported projected basis.
The signed coefficient is -[s^i t^j r^k] E3(u0(1-s),v0(1-t),w0(1-r)).
The top weight-six state is the physical E3 in the prescribed a convention.
The domain is S={u,v,w>0: u+v+w<1}, excluding Δ=0 from this local engine.
For Δ<0, the square-root constant has positive imaginary part, matching
the parent's supplied Euclidean continuation. Such points lie outside P:
this extension diagnostic does not test the original target there.
The output is numerical evidence, not a rigorous enclosure.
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

_system_path = BASE.parent/"three-loop-scan"/"diagonal.py"
_system_spec = importlib.util.spec_from_file_location("simplex_hexagon_system", _system_path)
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
    discriminant = (1-u-v-w)**2-4*u*v*w
    root = discriminant.sqrt()
    if mp.re(discriminant.c[0]) < 0:
        if not (mp.re(root.c[0]) == 0 and mp.im(root.c[0]) > 0):
            raise ArithmeticError("The Δ<0 square-root constant must be positive imaginary.")
    zp, zm = (u+v+w-1+root)/2, (u+v+w-1-root)/2
    letters = dict(zip(["u", "v", "w"], [u, v, w]))
    letters.update({"1-u": 1-u, "1-v": 1-v, "1-w": 1-w})
    letters.update({label: (x-zp)/(x-zm)
                    for label, x in zip(["yu", "yv", "yw"], [u, v, w])})
    return {label: expression.log().euler() for label, expression in letters.items()}


def evaluate_jets(point, system_path, order):
    mp.dps = point["digits"]
    system = System(system_path)
    if system.raw["dimension"] != [1, 3, 6, 13, 27, 54, 1]:
        raise ValueError("Expected the projected weight-six E3 system with 105 states.")
    if system.amplitude.get(3) != [(104, mp.mpf(1))]:
        raise ValueError("The projected top state must be the prescribed physical E3.")
    centers = [mp.mpf(x) for x in point["point"]]
    if len(centers) != 3:
        raise ValueError("The point must have three independent coordinates.")
    delta = (1-sum(centers))**2-4*mp.fprod(centers)
    if not (all(x > 0 for x in centers) and sum(centers) < 1 and delta != 0):
        raise ValueError("The Taylor center must lie in the positive simplex with Δ!=0.")
    constant = [mp.mpc(real, imag) for real, imag in point["basis"]]
    if len(constant) != system.size:
        raise ValueError("The point's basis vector does not match the projected system.")
    alg = Algebra(order)
    kernel = kernels(alg, centers)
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
    e3_coeff = dict(system.amplitude[3])
    de3 = alg.constant(0)
    for letter, matrix in system.matrix.items():
        projected = {}
        for i, j, c in matrix:
            if i in e3_coeff:
                projected[j] = projected.get(j, 0)+e3_coeff[i]*c
        lower = sum((c*basis[j] for j, c in projected.items()), alg.constant(0))
        de3 += lower*kernel[letter]
    amplitude3 = de3.inverse_euler(sum(c*constant[i] for i, c in system.amplitude[3]))
    coefficient = [
        {"degree": key, "minus_E3": mp.nstr(-mp.re(value), 45),
         "imaginary": mp.nstr(-mp.im(value), 10)}
        for key, value in zip(alg.keys, amplitude3.c)
    ]
    return {
        "point": [mp.nstr(x, point["digits"]) for x in centers],
        "system_file": str(system_path), "digits": point["digits"], "order": order,
        "domain": "S={u,v,w>0: u+v+w<1}, excluding Delta=0",
        "in_original_target_P": bool(delta > 0),
        "scope": "simplex-extension diagnostic; Delta<0 points are outside the original target P",
        "discriminant": mp.nstr(delta, point["digits"]),
        "sqrt_delta_branch": "positive imaginary" if delta < 0 else "positive real",
        "scaling": "(-1)^(3+i+j+k) u0^i v0^j w0^k/(i!j!k!) times d_u^i d_v^j d_w^k E3",
        "coefficient_count": len(coefficient), "seconds": time.monotonic()-start,
        "negative_E3": [row for row in coefficient if mp.mpf(row["minus_E3"]) < 0],
        "max_imaginary_E3": mp.nstr(max(abs(mp.im(z)) for z in amplitude3.c), 10),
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
    summary = {k: v for k, v in result.items() if k not in ("coefficient", "negative_E3")}
    summary.update({"negative_E3_count": len(result["negative_E3"]),
                    "first_negative_E3": result["negative_E3"][:1]})
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
