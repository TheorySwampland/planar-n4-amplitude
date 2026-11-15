#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4", "numpy", "scipy"]
# ///
"""One-point cubic-domain diagnostic requested separately from the P split."""

import json
import time
from pathlib import Path

from mpmath import mp

from scan import lower_basis, System, BASE, WORK


def main():
    mp.dps = 90
    x = mp.mpf("0.9")
    system = System(WORK/"three-loop-scan"/"system.json")
    start = time.monotonic()
    center = system.poles[2]
    target = 1j*mp.sqrt(4*x-1)
    series = system.series(center, system.boundary, 80, singular=2)
    values = system.evaluate(series, target-center)
    point = {"point": [str(x)]*3, "digits": mp.dps,
             "basis": [[mp.nstr(mp.re(z), mp.dps), mp.nstr(mp.im(z), mp.dps)] for z in values]}
    alg, centers, basis = lower_basis(point, system, 3, maximum_weight=5)
    kernel_module = __import__("scan").jet_module
    kernel = kernel_module.kernels(alg, centers)
    e3 = dict(system.amplitude[3])
    derivative = alg.constant(0)
    for letter, matrix in system.matrix.items():
        projected = {}
        for i, j, c in matrix:
            if i in e3:
                projected[j] = projected.get(j, 0)+e3[i]*c
        lower = sum((c*basis[j] for j, c in projected.items()), alg.constant(0))
        derivative += lower*kernel[letter]
    amplitude = derivative.inverse_euler(mp.fsum(c*values[i] for i, c in e3.items()))
    triple = -amplitude.c[alg.index[(1, 1, 1)]]/x**3
    result = {
        "point": [str(x)]*3, "scope": "Outside P and S; diagnostic of a cube-wide triple-derivative hypothesis",
        "working_digits": mp.dps, "transport_order": 80, "transport_segments": 1,
        "jet_order": 3, "seconds": time.monotonic()-start,
        "E3": mp.nstr(mp.re(amplitude.c[0]), 50),
        "E3_uvw": mp.nstr(mp.re(triple), 50),
        "E3_uvw_imaginary": mp.nstr(mp.im(triple), 12),
        "last_transport_term_norm": mp.nstr(max(abs(z*(target-center)**80) for z in series[-1]), 12),
        "limitation": "Arbitrary-precision numerical diagnostic, not a rigorous enclosure"
    }
    (BASE/"cube-triple.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
