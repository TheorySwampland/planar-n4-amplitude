# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Targeted test of H_O-H_P/4 using already transported author basis values."""

import argparse
import json
from pathlib import Path
import sys

from mpmath import mp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "three-loop-scan"))
from mixed_jet import Algebra, kernels
from diagonal import System


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", default="diagonal-confirmation.json")
    parser.add_argument("--order", type=int, default=8)
    parser.add_argument("--output", default="comparison.json")
    args = parser.parse_args()
    path = HERE.parent / "three-loop-scan" / args.point
    point = json.loads(path.read_text())
    mp.dps = point["digits"]
    system = System()
    alg = Algebra(args.order)
    values = [mp.mpc(real, imag) for real, imag in point["basis"]]
    kernel = kernels(alg, mp.mpf(point["x"]))
    basis = [alg.constant(z) for z in values]
    offsets = system.raw["offset"]
    for weight in range(1, 6):
        lo, hi = offsets[weight], offsets[weight+1]
        diff = {i: alg.constant(0) for i in range(lo, hi)}
        for letter, matrix in system.matrix.items():
            selected = [(i, j, c) for i, j, c in matrix if lo <= i < hi]
            products = {j: basis[j]*kernel[letter] for j in {e[1] for e in selected}}
            for i, j, c in selected:
                diff[i] += c*products[j]
        for i in range(lo, hi):
            basis[i] = diff[i].inverse_euler(values[i])
    u, v, w = [alg.variable(point["x"], axis) for axis in range(3)]
    root = ((1-u-v-w)**2-4*u*v*w).sqrt()
    p = basis[offsets[5]+48]/root
    o = (-basis[offsets[5]+48]+basis[offsets[5]+52]+basis[offsets[5]+53])/(4*root)
    difference = o-p/4
    record = {
        "function": "H_O-H_P/4=(-2 G[5,49]+G[5,53]+G[5,54])/(4 sqrt(Delta))",
        "source_point": args.point,
        "point": [point["x"]]*3, "order": args.order, "digits": point["digits"],
        "coefficient": [{"degree": key, "value": mp.nstr(mp.re(a), 45)}
                        for key, a in zip(alg.keys, difference.c)],
        "max_imaginary": mp.nstr(max(abs(mp.im(a)) for a in difference.c), 12),
    }
    record["negative"] = [row for row in record["coefficient"] if mp.mpf(row["value"]) < 0]
    (HERE / args.output).write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({k: v for k, v in record.items() if k != "coefficient"}))


if __name__ == "__main__":
    main()
