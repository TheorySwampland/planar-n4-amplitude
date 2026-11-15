#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""CM coefficient diagnostic for H=-partial_u partial_v partial_w E4 in the cube.

The input stores point=[u0,v0,w0] and the transported projected basis.
Only H coefficients are reported, not the amplitude value or other sectors.
For negative-displacement amplitude coefficients c_beta, the H coefficient is
prod(alpha_i+1)*c_(alpha+(1,1,1))/(u0*v0*w0). The E4 jet is therefore computed
through total degree extra_order+3. The physical E4 normalization comes from
the unchanged prepared four-loop system. This cube-extension diagnostic may
lie outside both the original target P and its positive-simplex extension S.
For Delta<0 the square-root constant must be positive imaginary, matching the
supplied Euclidean basis continuation. The output is not an interval enclosure.
"""

import argparse
import importlib.util
import itertools
import json
import sys
import time
from math import prod
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent))
from two_loop_scan import Jet

_system_path = BASE.parent/"four-loop-scan"/"diagonal.py"
PREPARED_SYSTEM = BASE.parent/"four-loop-scan"/"system.json"
_system_spec = importlib.util.spec_from_file_location("four_loop_cube_system", _system_path)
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
            raise ArithmeticError("The Delta<0 square-root constant must be positive imaginary.")
    zp, zm = (u+v+w-1+root)/2, (u+v+w-1-root)/2
    letters = dict(zip(["u", "v", "w"], [u, v, w]))
    letters.update({"1-u": 1-u, "1-v": 1-v, "1-w": 1-w})
    letters.update({label: (x-zp)/(x-zm)
                    for label, x in zip(["yu", "yv", "yw"], [u, v, w])})
    return {label: expression.log().euler() for label, expression in letters.items()}


def evaluate_jets(point, system_path, extra_order):
    if not isinstance(extra_order, int) or extra_order < 0:
        raise ValueError("extra_order must be a nonnegative integer.")
    mp.dps = point["digits"]
    system = System(system_path)
    dimensions = system.raw["dimension"]
    offsets = system.raw["offset"]
    if len(dimensions) != 9 or offsets != [0]+list(itertools.accumulate(dimensions[:-1])):
        raise ValueError("Expected consistent weight-zero through weight-eight dimensions and offsets.")
    if not system.amplitude.get(4):
        raise ValueError("The system must specify the prescribed physical E4 amplitude vector.")
    if any(not offsets[8] <= i < system.size for i, _ in system.amplitude[4]):
        raise ValueError("The E4 amplitude vector must be supported at weight eight.")
    centers = [mp.mpf(x) for x in (point["point"] if "point" in point else [point["x"]]*3)]
    if len(centers) != 3:
        raise ValueError("The point must have three independent coordinates.")
    delta = (1-sum(centers))**2-4*mp.fprod(centers)
    if not (all(0 < x < 1 for x in centers) and delta != 0):
        raise ValueError("The Taylor center must lie in the open unit cube with Delta!=0.")
    constant = [mp.mpc(real, imag) for real, imag in point["basis"]]
    if len(constant) != system.size:
        raise ValueError("The point's basis vector does not match the projected system.")
    alg = Algebra(extra_order+3)
    kernel = kernels(alg, centers)
    basis = [alg.constant(value) for value in constant]
    start = time.monotonic()
    for weight in range(1, 8):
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
    e4_coeff = dict(system.amplitude[4])
    de4 = alg.constant(0)
    for letter, matrix in system.matrix.items():
        projected = {}
        for i, j, c in matrix:
            if i in e4_coeff:
                projected[j] = projected.get(j, 0)+e4_coeff[i]*c
        lower = sum((c*basis[j] for j, c in projected.items()), alg.constant(0))
        de4 += lower*kernel[letter]
    amplitude4 = de4.inverse_euler(sum(c*constant[i] for i, c in system.amplitude[4]))
    requested = [key for degree in range(extra_order+1) for key in compositions(degree, 3)]
    coefficient = []
    h_values = []
    for alpha in requested:
        beta = tuple(a+1 for a in alpha)
        value = prod(beta)*amplitude4.c[alg.index[beta]]/mp.fprod(centers)
        h_values.append(value)
        coefficient.append({"degree": alpha, "H": mp.nstr(mp.re(value), 45),
                            "imaginary": mp.nstr(mp.im(value), 10),
                            "amplitude_degree": beta})
    return {
        "point": [mp.nstr(x, point["digits"]) for x in centers],
        "system_file": str(system_path), "digits": point["digits"],
        "extra_order": extra_order, "internal_amplitude_jet_order": extra_order+3,
        "system_dimensions": dimensions,
        "function": "H=-partial_u partial_v partial_w E4",
        "scaling": "H_alpha=prod(alpha_i+1)*c_E4[alpha+(1,1,1)]/(u0*v0*w0)",
        "coefficient_definition": "[s^i t^j r^k] H(u0*(1-s),v0*(1-t),w0*(1-r))",
        "domain": "Open unit cube, excluding Delta=0",
        "in_original_target_P": bool(sum(centers) < 1 and delta > 0),
        "in_simplex_S": bool(sum(centers) < 1),
        "scope": "Cube-extension diagnostic of H only; points outside P or S do not test their amplitude propositions.",
        "discriminant": mp.nstr(delta, point["digits"]),
        "sqrt_delta_branch": "positive imaginary" if delta < 0 else "positive real",
        "coefficient_count": len(coefficient), "seconds": time.monotonic()-start,
        "negative_H": [row for row in coefficient if mp.mpf(row["H"]) < 0],
        "max_imaginary_H": mp.nstr(max(abs(mp.im(z)) for z in h_values), 10),
        "coefficient": coefficient,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", type=Path, default=BASE/"point.json")
    parser.add_argument("--system", type=Path, default=PREPARED_SYSTEM)
    parser.add_argument("--extra-order", type=int, default=2)
    parser.add_argument("--output", type=Path, default=BASE/"mixed-jet.json")
    args = parser.parse_args()
    point = json.loads(args.point.read_text())
    result = evaluate_jets(point, args.system, args.extra_order)
    result["source_point_file"] = str(args.point)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    summary = {k: v for k, v in result.items() if k not in ("coefficient", "negative_H")}
    summary.update({"negative_H_count": len(result["negative_H"]),
                    "first_negative_H": result["negative_H"][:1]})
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
