"""Continuous compact-interval certificate for the actual W11 density.

Two exact HPL representations use r and q=1-r, each at arguments at most 1/2.
Every accepted record encloses the entire closed interval, with series tails.
"""

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import time

from flint import arb, ctx

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("density_interval_tools", HERE / "density-sign-evaluate.py")
evaluate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluate)


def interval(left, right):
    middle, radius = (left + right) / 2, (right - left) / 2
    return arb(arb(middle.numerator) / middle.denominator,
               arb(radius.numerator) / radius.denominator)


def compile_group(expression):
    grouped = evaluate.group(expression)
    coefficients = {}
    for (power, log_power, word), coefficient in grouped.items():
        coefficients.setdefault((log_power, word), {})[power] = evaluate.arb_coefficient(coefficient)
    return coefficients


def bound(coefficients, left, right, order):
    r = interval(left, right)
    log = -r.log()
    words = {word for _, word in coefficients if word}
    hpl, tail = evaluate.end_one_values(words, r, order)
    result = arb(0)
    for (log_power, word), polynomial in coefficients.items():
        value = arb(0)
        for power in range(max(polynomial), -1, -1):
            value = value * r + polynomial.get(power, arb(0))
        result += value * log**log_power * hpl[word]
    return result, tail


def cover(expression, cutoff, order, limit, name):
    coefficients = compile_group(expression)
    pending = [(cutoff, Q(1, 2), 0)]
    accepted, unresolved = [], []
    evaluations = 0
    while pending:
        left, right, depth = pending.pop()
        value, tail = bound(coefficients, left, right, order)
        evaluations += 1
        if value > 0:
            accepted.append({"left": str(left), "right": str(right), "depth": depth,
                             "density_interval": str(value), "lower": str(value.lower()),
                             "hpl_tail_bound": str(tail)})
        elif evaluations + len(pending) >= limit or depth >= 24:
            unresolved.append({"left": str(left), "right": str(right), "depth": depth,
                               "density_interval": str(value)})
        else:
            middle = (left + right) / 2
            pending.extend([(middle, right, depth + 1), (left, middle, depth + 1)])
    accepted.sort(key=lambda record: Q(record["left"]))
    if not unresolved:
        assert accepted[0]["left"] == str(cutoff)
        assert accepted[-1]["right"] == "1/2"
        assert all(a["right"] == b["left"] for a, b in zip(accepted, accepted[1:]))
        assert sum(Q(item["right"]) - Q(item["left"]) for item in accepted) == Q(1, 2) - cutoff
    print(name, "accepted", len(accepted), "unresolved", len(unresolved), "evaluations", evaluations, flush=True)
    return {"representation": name, "domain": [str(cutoff), "1/2"],
            "accepted": accepted, "unresolved": unresolved, "evaluations": evaluations,
            "coverage_exact": not unresolved}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reflected", type=Path, default=HERE / "density-sign-reflected.json")
    parser.add_argument("--cutoff", default="1/4096")
    parser.add_argument("--order", type=int, default=64)
    parser.add_argument("--bits", type=int, default=160)
    parser.add_argument("--limit", type=int, default=4096)
    args = parser.parse_args()
    started = time.monotonic()
    ctx.prec = args.bits
    original_path = HERE / "density/w11.json"
    original = json.loads(original_path.read_text())
    reflected = json.loads(args.reflected.read_text())
    parts = [cover(original["expression"], Q(args.cutoff), args.order, args.limit, "r"),
             cover(reflected["expression"], Q(args.cutoff), args.order, args.limit, "q=1-r")]
    result = {"scope": "Rigorous continuous compact interval cover, combined with separate analytic endpoint bounds.",
              "cutoff": args.cutoff, "series_order": args.order, "bits": args.bits,
              "positive_entire_compact_interval": all(part["coverage_exact"] for part in parts),
              "physical_interval": [args.cutoff, str(1 - Q(args.cutoff))], "part": parts,
              "input_sha256": {str(path.relative_to(HERE)): sha256(path.read_bytes()).hexdigest()
                               for path in (original_path, args.reflected, HERE / "density-sign-evaluate.py")},
              "elapsed_seconds": time.monotonic() - started}
    (HERE / "density-sign-cover.json").write_text(json.dumps(result, indent=2) + "\n")
    print("COMPLETE", result["positive_entire_compact_interval"], "seconds", result["elapsed_seconds"], flush=True)
    if not result["positive_entire_compact_interval"]:
        raise SystemExit("Continuous interval cover has unresolved cells")


if __name__ == "__main__":
    main()
