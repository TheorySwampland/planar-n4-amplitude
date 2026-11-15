#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""One full-E3 diagnostic in S outside P, using a direct imaginary-t path."""

import importlib.util
import json
import sys
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
sys.path.insert(0, str(WORK))
from two_loop_scan import Algebra, amplitude2

spec = importlib.util.spec_from_file_location("simplex_diagonal_system", WORK/"three-loop-scan"/"diagonal.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def main():
    mp.dps = 90
    order = 120
    x = mp.mpf("0.32")
    target = 1j*mp.sqrt(4*x-1)
    system = module.System(WORK/"three-loop-scan"/"system.json")
    center, value, singular = system.poles[2], system.boundary, 2
    record = []
    while center != target:
        radius = min(abs(center-p) for i, p in enumerate(system.poles) if i != singular)
        remaining = target-center
        distance = min(abs(remaining), mp.mpf("0.3")*radius)
        step = remaining/abs(remaining)*distance
        start = time.monotonic()
        coefficients = system.series(center, value, order, singular)
        value = system.evaluate(coefficients, step)
        last_term = max(abs(z*step**order) for z in coefficients[-1])
        center = target if distance == abs(remaining) else center+step
        row = {"t": [mp.nstr(mp.re(center), 30), mp.nstr(mp.im(center), 30)],
               "last_term_norm": mp.nstr(last_term, 12),
               "seconds": time.monotonic()-start}
        record.append(row)
        print(json.dumps(row), flush=True)
        singular = None
    amplitude = system.amplitudes(value)
    projected_system = json.loads((WORK/"asymmetric-scan"/"system.json").read_text())
    (BASE/"system.json").write_text(json.dumps(projected_system, indent=2)+"\n")
    projected_value = value[:104]+[amplitude[3]]
    scalar = Algebra(0)
    direct_e2, _, _ = amplitude2(*(scalar.constant(x) for _ in range(3)))
    discriminant = (1-3*x)**2-4*x**3
    result = {
        "point": [str(x)]*3, "digits": mp.dps, "order": order,
        "discriminant": mp.nstr(discriminant, 40),
        "in_original_target_P": False,
        "scope": "One-point diagnostic of extension to positive simplex S; outside original P",
        "sqrt_delta_branch": "positive imaginary",
        "sqrt_delta": ["0", mp.nstr((1-x)*mp.sqrt(4*x-1), mp.dps)],
        "transport": record,
        "max_amplitude_imaginary": mp.nstr(max(abs(mp.im(z)) for z in amplitude.values()), 12),
        "E2_GSVV_difference": mp.nstr(abs(amplitude[2]-direct_e2.c[0]), 12),
        "amplitude": {loop: [mp.nstr(mp.re(z), mp.dps), mp.nstr(mp.im(z), 12)]
                      for loop, z in amplitude.items()},
        "basis": [[mp.nstr(mp.re(z), mp.dps), mp.nstr(mp.im(z), mp.dps)] for z in projected_value]
    }
    (BASE/"point.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("basis", "transport")}), flush=True)


if __name__ == "__main__":
    main()
