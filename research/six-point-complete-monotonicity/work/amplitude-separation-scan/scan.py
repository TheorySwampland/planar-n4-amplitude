#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4", "numpy", "scipy"]
# ///
"""Low-order CM diagnostic for I_eta and -C_eff in the exact E3 split.

Author-basis jets supply C and F=∂uvw E3. Univariate classical-polylog jets
supply Cb and N. Positive bivariate moments supply I_W in G=I_W+3N/(1-u-v).
The two-dimensional quadrature is floating point, not a rigorous enclosure.
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
sys.path.insert(0, str(WORK))

spec = importlib.util.spec_from_file_location("separation_jet", WORK/"asymmetric-scan"/"mixed_jet.py")
jet_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jet_module)
Algebra, Jet, System = jet_module.Algebra, jet_module.Jet, jet_module.System

from iw_moment import moments

POINTS = {
    "symmetric01": (WORK/"three-loop-scan"/"diagonal-confirmation.json",
                    WORK/"three-loop-scan"/"system.json"),
    "symmetric024": (WORK/"three-loop-scan"/"diagonal-near-boundary.json",
                     WORK/"three-loop-scan"/"system.json"),
    "asymmetric": (WORK/"asymmetric-scan"/"point.json", WORK/"asymmetric-scan"/"system.json")
}


def lower_basis(point, system, order, maximum_weight=3):
    centers = [mp.mpf(x) for x in point.get("point", [point.get("x")]*3)]
    alg = Algebra(order)
    constant = [mp.mpc(real, imag) for real, imag in point["basis"]]
    basis = [alg.constant(value) for value in constant]
    kernel = jet_module.kernels(alg, centers)
    offsets = system.raw["offset"]
    for weight in range(1, maximum_weight+1):
        low, high = offsets[weight], offsets[weight+1]
        differentiated = {i: alg.constant(0) for i in range(low, high)}
        for letter, matrix in system.matrix.items():
            entries = [(i, j, c) for i, j, c in matrix if low <= i < high]
            products = {j: basis[j]*kernel[letter] for j in {entry[1] for entry in entries}}
            for i, j, c in entries:
                differentiated[i] += c*products[j]
        for i in range(low, high):
            basis[i] = differentiated[i].inverse_euler(constant[i])
    return alg, centers, basis


def partial(function, axis, center):
    coefficients = []
    for key in function.alg.keys:
        shifted = tuple(k+int(i == axis) for i, k in enumerate(key))
        index = function.alg.index.get(shifted)
        coefficients.append(-(key[axis]+1)/center*function.c[index] if index is not None else mp.mpf(0))
    return Jet(function.alg, coefficients)


def phi_line(x):
    """Phi6(1,1,x), using H011(1-x) in classical polylogarithms."""
    logx = x.log()
    px = x.polylogs(3)
    pz = (1-x).polylogs(2)
    h011 = mp.zeta(3)+logx**2*(1-x).log()/2+logx*px[2]-px[3]
    h101 = -logx*pz[2]-2*h011
    return (-2*mp.zeta(2)*logx-h101)/(1-x)


def calculate(name, nodes, extent, target_order=3):
    mp.dps = 70
    point_path, system_path = POINTS[name]
    point = json.loads(point_path.read_text())
    system = System(system_path)
    alg, centers, basis = lower_basis(point, system, target_order+1)
    xyz = [alg.variable(x, i) for i, x in enumerate(centers)]
    u, v, w = xyz
    epsilon = 1-u-v-w
    root = (epsilon**2-4*u*v*w).sqrt()
    offset3 = system.raw["offset"][3]
    phi = basis[offset3+12]/root
    k = [basis[offset3+start]-basis[offset3+start+2]+4*basis[offset3+start+3]
         for start in (0, 4, 8)]
    c = (sum((ku/(1-x) for ku, x in zip(k, xyz)), alg.constant(0))+epsilon*phi)/(16*u*v*w)
    cb = alg.constant(0)
    cr_numerator = alg.constant(0)
    quadrature = []
    for i, j, remaining in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        x, y, z = xyz[i], xyz[j], xyz[remaining]
        d = (x/y).log()
        cb += mp.mpf(3)/16*((-z.log()/(1-z))*d**2/2+phi_line(z))/(x*y)
        n = -(1-1/x).polylogs(4)[4]-(1-1/y).polylogs(4)[4]
        n -= d**4/24+mp.zeta(2)*d**2/2+mp.mpf(7)*mp.zeta(4)/4
        # iw_moment returns the signed scaled bivariate coefficients directly.
        record = moments(float(centers[i]), float(centers[j]), order=target_order+1,
                         nodes=nodes, extent=extent)
        moment_map = {tuple(row["degree"]): mp.mpf(str(row["value"])) for row in record["coefficient"]}
        iw = alg.constant(0)
        for index, key in enumerate(alg.keys):
            if key[remaining] == 0:
                iw.c[index] = moment_map[key[i], key[j]]
        g = iw+3*n/(1-x-y)
        cr_numerator += x*(1-x)*partial(g, i, centers[i])
        cr_numerator += y*(1-y)*partial(g, j, centers[j])-(x+y)*g
        quadrature.append(record)
    cr = cr_numerator/(16*u*v*w)
    ceff = c+cb+cr
    f_record = next(row for row in json.loads((WORK/"counterterm-scan"/"full-derivative.json").read_text())
                    if all(mp.mpf(x) == y for x, y in zip(row["point"], centers)))
    f_map = {tuple(row["degree"]): mp.mpf(row["F"]) for row in f_record["coefficient"]}
    rows = []
    for key, index in alg.index.items():
        if sum(key) <= target_order:
            f = f_map[key]
            ce = mp.re(ceff.c[index])
            rows.append({"degree": key, "F": mp.nstr(f, 35),
                         "minus_C_eff": mp.nstr(-ce, 35), "I_eta": mp.nstr(f+ce, 35),
                         "C": mp.nstr(mp.re(c.c[index]), 35),
                         "C_b": mp.nstr(mp.re(cb.c[index]), 35),
                         "C_R": mp.nstr(mp.re(cr.c[index]), 35)})
    return {
        "name": name, "point": [str(x) for x in centers], "order": target_order,
        "analytic_working_digits": mp.dps, "nodes": nodes, "extent": extent,
        "coefficient_count": len(rows),
        "negative_minus_C_eff": [row for row in rows if mp.mpf(row["minus_C_eff"]) < 0],
        "negative_I_eta": [row for row in rows if mp.mpf(row["I_eta"]) < 0],
        "quadrature": quadrature, "coefficient": rows,
        "limitation": "I_W quadrature uses floating-point Gauss integration; no rigorous enclosure"
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", choices=list(POINTS), action="append")
    parser.add_argument("--nodes", type=int, default=240)
    parser.add_argument("--extent", type=float, default=35)
    parser.add_argument("--order", type=int, default=3)
    parser.add_argument("--output", type=Path, default=BASE/"scan.json")
    args = parser.parse_args()
    if args.order > 4:
        raise ValueError("The retained F source jet supports additional orders only through four.")
    result = []
    for name in args.point or list(POINTS):
        record = calculate(name, args.nodes, args.extent, args.order)
        result.append(record)
        args.output.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps({"name": name, "value": record["coefficient"][0],
                          "negative_minus_C_eff": record["negative_minus_C_eff"],
                          "negative_I_eta": record["negative_I_eta"]}), flush=True)


if __name__ == "__main__":
    main()
