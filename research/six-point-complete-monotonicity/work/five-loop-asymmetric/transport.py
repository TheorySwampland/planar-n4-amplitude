#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Coordinatewise full-E5 continuation inside P from a saved interior basis.

Each coordinate segment uses ordinary Taylor series and explicit dlog-letter
kernels. The step is bounded by a fraction of the nearest coordinate-kernel
singularity. This is arbitrary-precision numerical transport, not intervals.
"""

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
sys.path.insert(0, str(WORK))
from two_loop_scan import Jet, Algebra as BivariateAlgebra, amplitude2

spec = importlib.util.spec_from_file_location("five_loop_diagonal_system", WORK/"five-loop-scan"/"diagonal.py")
diagonal_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diagonal_module)
System = diagonal_module.System


class UnivariateAlgebra:
    def __init__(self, order):
        self.order = order
        self.keys = [(i,) for i in range(order+1)]
        self.index = {key: i for i, key in enumerate(self.keys)}
        self.degree = list(range(order+1))
        self.splits = [[(i, n-i) for i in range(n+1)] for n in range(order+1)]

    def constant(self, value):
        return Jet(self, [mp.mpc(value)]+[mp.mpf(0)]*self.order)

    def coordinate(self, value):
        result = self.constant(value)
        result.c[1] = mp.mpf(1)
        return result


def prepare_system():
    raw = json.loads((WORK/"five-loop-scan"/"system.json").read_text())
    dependencies = {}
    for entries in raw["matrix"].values():
        for i, j, c in entries:
            dependencies.setdefault(i, set()).add(j)
    keep = {i for i, c in raw["amplitude"]["5"]}
    while True:
        closure = keep | set().union(*(dependencies.get(i, set()) for i in keep))
        if closure == keep:
            break
        keep = closure
    original_indices = sorted(keep)
    new_index = {old: new for new, old in enumerate(original_indices)}
    raw["matrix"] = {
        letter: [[new_index[i], new_index[j], c] for i, j, c in entries if i in keep]
        for letter, entries in raw["matrix"].items()
    }
    raw["boundary"] = [raw["boundary"][i] for i in original_indices]
    raw["dimension"] = [sum(row["weight"] == weight for row in raw["boundary"])
                        for weight in range(11)]
    raw["offset"] = [sum(raw["dimension"][:weight]) for weight in range(11)]
    raw["amplitude"] = {
        loop: [[new_index[i], c] for i, c in entries]
        for loop, entries in raw["amplitude"].items() if all(i in keep for i, c in entries)
    }
    raw["original_flat_index"] = original_indices
    raw["source_system"] = "../five-loop-scan/system.json"
    raw["mzv73_source"] = "../five-loop-scan/mzv73.json"
    raw["pruning"] = "Exact dependency closure of physical E5 under all nine letter matrices"
    (BASE/"system.json").write_text(json.dumps(raw, indent=2)+"\n")
    return original_indices


def delta(point):
    return (1-sum(point))**2-4*mp.fprod(point)


def inside_p(point):
    return all(x > 0 for x in point) and sum(point) < 1 and delta(point) > 0


def singularities(point, axis):
    b, c = [point[i] for i in range(3) if i != axis]
    midpoint = 1-b-c+2*b*c
    spread = 2*mp.sqrt(b*c*(1-b)*(1-c))
    return [mp.mpf(0), mp.mpf(1), midpoint-spread, midpoint+spread]


def coordinate_kernels(alg, point, axis):
    coordinates = [alg.coordinate(x) if i == axis else alg.constant(x)
                   for i, x in enumerate(point)]
    u, v, w = coordinates
    epsilon = 1-u-v-w
    root = (epsilon**2-4*u*v*w).sqrt()
    x = coordinates[axis]
    other = [i for i in range(3) if i != axis]
    b, c = [coordinates[i] for i in other]
    names, parity = ["u", "v", "w"], ["yu", "yv", "yw"]
    return {
        names[axis]: 1/x,
        "1-"+names[axis]: -1/(1-x),
        parity[axis]: epsilon/(x*root),
        parity[other[0]]: (1-x-b+c)/((1-x)*root),
        parity[other[1]]: (1-x+b-c)/((1-x)*root)
    }


def local_series(system, point, value, axis, order):
    alg = UnivariateAlgebra(order)
    kernel = coordinate_kernels(alg, point, axis)
    basis = [alg.constant(z) for z in value]
    offsets = system.raw["offset"]+[system.size]
    for weight in range(1, 11):
        low, high = offsets[weight], offsets[weight+1]
        derivative = {i: alg.constant(0) for i in range(low, high)}
        for letter, factor in kernel.items():
            entries = [(i, j, c) for i, j, c in system.matrix[letter] if low <= i < high]
            rows = {entry[0] for entry in entries}
            columns = {entry[1] for entry in entries}
            if len(rows) < len(columns):
                combination = {i: alg.constant(0) for i in rows}
                for i, j, c in entries:
                    combination[i] += c*basis[j]
                for i in rows:
                    derivative[i] += combination[i]*factor
            else:
                product = {j: basis[j]*factor for j in columns}
                for i, j, c in entries:
                    derivative[i] += c*product[j]
        for i in range(low, high):
            basis[i] = Jet(alg, [value[i]]+[derivative[i].c[n-1]/n for n in range(1, order+1)])
    return basis


def evaluate(basis, step):
    result = []
    for function in basis:
        value = function.c[-1]
        for coefficient in reversed(function.c[:-1]):
            value = coefficient+step*value
        result.append(value)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=Path, default=WORK/"five-loop-scan"/"diagonal-point.json")
    parser.add_argument("--digits", type=int, default=90)
    parser.add_argument("--order", type=int, default=100)
    parser.add_argument("--fraction", default="0.3")
    parser.add_argument("--output", type=Path, default=BASE/"point.json")
    args = parser.parse_args()
    mp.dps = args.digits
    initial = json.loads(args.start.read_text())
    if args.digits > initial["digits"]:
        raise ValueError("Requested precision exceeds the supplied interior starting record.")
    original_indices = prepare_system()
    system = System(BASE/"system.json")
    original = [mp.mpc(real, imag) for real, imag in initial["basis"]]
    value = [original[i] for i in original_indices]
    point = [mp.mpf(initial["x"])]*3
    fraction = mp.mpf(args.fraction)
    if not 0 < fraction < 1:
        raise ValueError("Step fraction must lie strictly between zero and one.")
    record = []
    for axis, target in [(2, mp.mpf("0.005")), (0, mp.mpf("0.8"))]:
        endpoint = point.copy()
        endpoint[axis] = target
        assert inside_p(point) and inside_p(endpoint)
        while point[axis] != target:
            radius = min(abs(point[axis]-p) for p in singularities(point, axis))
            remaining = target-point[axis]
            step = mp.sign(remaining)*min(abs(remaining), fraction*radius)
            start = time.monotonic()
            basis = local_series(system, point, value, axis, args.order)
            value = evaluate(basis, step)
            last_term = max(abs(function.c[-1]*step**args.order) for function in basis)
            if abs(remaining) <= fraction*radius:
                point[axis] = target
            else:
                point[axis] += step
            assert inside_p(point)
            row = {"axis": "uvw"[axis], "point": [mp.nstr(x, 30) for x in point],
                   "delta": mp.nstr(delta(point), 30), "analytic_radius": mp.nstr(radius, 30),
                   "step": mp.nstr(step, 30), "last_term_norm": mp.nstr(last_term, 12),
                   "seconds": time.monotonic()-start}
            record.append(row)
            print(json.dumps(row), flush=True)
            checkpoint = {
                "point": [mp.nstr(x, 30) for x in point], "digits": args.digits,
                "order": args.order, "transport": record,
                "source_system": "system.json", "starting_point_file": str(args.start),
                "basis": [[mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), args.digits)] for z in value]
            }
            (BASE/"checkpoint.json").write_text(json.dumps(checkpoint, indent=2)+"\n")
    amplitude = system.amplitudes(value)
    # Reconstructed lower-loop values accompany the new L5 calculation.
    scalar_alg = BivariateAlgebra(0)
    direct_e2, _, _ = amplitude2(*(scalar_alg.constant(x) for x in point))
    result = {
        "point": [mp.nstr(x, 30) for x in point], "digits": args.digits,
        "order": args.order, "fraction": args.fraction,
        "starting_point_file": str(args.start), "transport": record,
        "max_imaginary_part": mp.nstr(max(abs(mp.im(z)) for z in value), 12),
        "E2_GSVV_difference": mp.nstr(abs(amplitude[2]-direct_e2.c[0]), 12),
        "amplitude": {loop: [mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), 12)]
                      for loop, z in amplitude.items()},
        "basis": [[mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), args.digits)] for z in value]
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("basis", "transport")}), flush=True)


if __name__ == "__main__":
    main()
