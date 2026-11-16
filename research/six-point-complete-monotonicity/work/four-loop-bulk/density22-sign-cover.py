"""Reuse the proved grouped-HPL interval engine for the W22 diagnostic case."""

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import time

from flint import ctx

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("density_continuous_cover", HERE / "density-sign-cover.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--origin-cutoff", default="1/4096")
    parser.add_argument("--threshold-cutoff", default="1/262144")
    parser.add_argument("--order", type=int, default=64)
    parser.add_argument("--bits", type=int, default=160)
    parser.add_argument("--limit", type=int, default=4096)
    args = parser.parse_args()
    started = time.monotonic()
    ctx.prec = args.bits
    original_path = HERE / "density/w22.json"
    reflected_path = HERE / "density22-sign-reflected.json"
    original = json.loads(original_path.read_text())
    reflected = json.loads(reflected_path.read_text())
    parts = [engine.cover(original["expression"], Q(args.origin_cutoff), args.order, args.limit, "r"),
             engine.cover(reflected["expression"], Q(args.threshold_cutoff), args.order, args.limit, "q=1-r")]
    out = {"scope": "Continuous compact-interval W22 certificate; endpoint regions are bounded separately.",
           "origin_cutoff": args.origin_cutoff, "threshold_cutoff": args.threshold_cutoff,
           "series_order": args.order, "bits": args.bits,
           "physical_interval": [args.origin_cutoff, str(1 - Q(args.threshold_cutoff))],
           "positive_entire_compact_interval": all(part["coverage_exact"] for part in parts),
           "part": parts,
           "input_sha256": {str(path.relative_to(HERE)): sha256(path.read_bytes()).hexdigest() for path in
                            (original_path, reflected_path, HERE / "density-sign-cover.py", HERE / "density-sign-evaluate.py")},
           "elapsed_seconds": time.monotonic() - started}
    (HERE / "density22-sign-cover.json").write_text(json.dumps(out, indent=2) + "\n")
    print("W22 COMPACT COMPLETE", out["positive_entire_compact_interval"], "seconds", out["elapsed_seconds"], flush=True)
    if not out["positive_entire_compact_interval"]:
        raise SystemExit("W22 has unresolved compact cells; no global sign conclusion")


if __name__ == "__main__":
    main()
