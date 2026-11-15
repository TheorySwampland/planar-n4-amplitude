#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""One-point full-four-loop cube diagnostic near (1,1,1), outside P and S."""

import argparse
import importlib.util
import json
import time
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
spec = importlib.util.spec_from_file_location("cube_four_loop_system", WORK/"four-loop-scan"/"diagonal.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits", type=int, default=90)
    parser.add_argument("--order", type=int, default=80)
    parser.add_argument("--output", type=Path, default=BASE/"point.json")
    args = parser.parse_args()
    mp.dps = args.digits
    x = mp.mpf("0.9")
    system_path = WORK/"four-loop-scan"/"system.json"
    system = module.System(system_path)
    center = system.poles[2]
    target = 1j*mp.sqrt(4*x-1)
    step = target-center
    radius = min(abs(center-pole) for i, pole in enumerate(system.poles) if i != 2)
    if abs(step) >= radius/10:
        raise ValueError("This bounded diagnostic expects one short near-boundary Taylor step.")
    start = time.monotonic()
    coefficients = system.series(center, system.boundary, args.order, singular=2)
    value = system.evaluate(coefficients, step)
    amplitude = system.amplitudes(value)
    result = {
        "point": [str(x)]*3, "digits": args.digits, "transport_order": args.order,
        "transport_segments": 1, "system_file": str(system_path),
        "scope": "Cube nonzero-derivative diagnostic; this point is outside original P and simplex S",
        "in_original_target_P": False, "in_simplex_S": False,
        "discriminant": mp.nstr((1-3*x)**2-4*x**3, 30),
        "sqrt_delta_branch": "positive imaginary",
        "t_start": ["0", mp.nstr(mp.sqrt(3), args.digits)],
        "t_end": ["0", mp.nstr(mp.sqrt(4*x-1), args.digits)],
        "last_term_norm": mp.nstr(max(abs(z*step**args.order) for z in coefficients[-1]), 12),
        "seconds": time.monotonic()-start,
        "amplitude": {loop: [mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), 12)]
                      for loop, z in amplitude.items()},
        "basis": [[mp.nstr(mp.re(z), args.digits), mp.nstr(mp.im(z), args.digits)] for z in value],
        "limitation": "Arbitrary-precision numerical transport, not a rigorous enclosure"
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({key: value for key, value in result.items() if key != "basis"}), flush=True)


if __name__ == "__main__":
    main()
