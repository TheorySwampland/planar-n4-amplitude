#!/usr/bin/env -S uv run --script
"""Verify the completed bulk-line finite complement and its analytic-tail join.

No amplitude coefficients are recomputed. Each printed Arb interval is parsed
as an exact pair of rational decimal numbers and checked to have positive lower
endpoint. The exact n-set, adjacent tail cutoff and all source hashes are bound.
"""

import argparse
import hashlib
import json
import re
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
BALL = re.compile(rf"\[\s*({NUMBER})\s*\+/-\s*({NUMBER})\s*\]")
PLAIN = re.compile(NUMBER)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def lower_endpoint(text):
    match = BALL.fullmatch(text)
    if match:
        midpoint, radius = (Fraction(Decimal(value)) for value in match.groups())
    elif PLAIN.fullmatch(text):
        midpoint, radius = Fraction(Decimal(text)), Fraction(0)
    else:
        raise ValueError(f"Unsupported, unresolved, or nonfinite printed interval: {text!r}")
    require(radius >= 0, "Negative printed interval radius.")
    return midpoint-radius


def verify():
    filenames = {
        "hpl_source": "hpl.json", "data": "certificate-data.txt",
        "manifest": "certificate-manifest.json", "core_summary": "certificate.json",
        "coefficient_jsonl": "certificate-coefficient.jsonl",
        "tail_certificate": "tail-bound/certificate.json",
        "tail_script": "tail-bound/certificate.py", "tail_proof": "tail-bound/proof.md",
        "engine_cpp": "certificate.cpp", "prepare_script": "prepare-certificate.py",
        "derive_script": "derive.py", "radial_kernel": "kernels.json",
        "radial_kernel_proof": "kernel-proof.md",
    }
    raw = {key: (BASE/name).read_bytes() for key, name in filenames.items()}
    hpl, manifest, core, tail = (json.loads(raw[key]) for key in
                               ("hpl_source", "manifest", "core_summary", "tail_certificate"))
    hashes = {key: digest(data) for key, data in raw.items()}
    require(hashes["hpl_source"] == manifest["source_sha256"] == tail["source_sha256"],
            "The finite recurrence and analytic tail are not bound to the same exact HPL expression.")
    require(hashes["data"] == manifest["data_sha256"], "Recurrence data do not match their preparation manifest.")
    require(tail["success"] is True and tail["cutoff_n"] == 100000,
            "The expected analytic tail certificate is not successful.")
    require(core["first_n"] == 1 and core["last_n"]+1 == tail["cutoff_n"],
            "The finite core and analytic tail leave a gap or do not begin at n=1.")
    require(tail["remaining_finite_indices"] == [core["first_n"], core["last_n"]],
            "The tail certificate requests a different finite complement.")
    expected = set(range(core["first_n"], core["last_n"]+1))
    require(core["count"] == core["positive"] == len(expected) == 99999,
            "The core summary does not certify all 99,999 expected coefficients positive.")
    require(core["negative"] == core["uncertain"] == 0, "The core has a negative or unresolved coefficient.")
    require(core["c111_reference_overlap"] is True, "The reported exact c111 reference check did not pass.")
    require(core["word_states"] == manifest["word_count"] and
            manifest["expression_term_count"] == len(hpl["expression"]),
            "Recurrence dimensions disagree with the prepared HPL expression.")

    seen, minimum_n, minimum_lower, minimum_ball = set(), None, None, None
    reported_minimum_record = None
    for line_number, line in enumerate(raw["coefficient_jsonl"].splitlines(), start=1):
        require(bool(line.strip()), f"Empty output row {line_number}.")
        row = json.loads(line)
        n = row["n"]
        require(type(n) is int and n in expected, f"Unexpected coefficient index {n!r}.")
        require(n not in seen, f"Repeated coefficient index {n}.")
        require(row["positive"] is True, f"Coefficient n={n} is not marked positive.")
        lower = lower_endpoint(row["ball"])
        require(lower > 0, f"The printed lower endpoint is not positive at n={n}.")
        seen.add(n)
        if minimum_lower is None or lower < minimum_lower:
            minimum_n, minimum_lower, minimum_ball = n, lower, row["ball"]
        if n == core["minimum_n"]:
            reported_minimum_record = row["ball"]
    require(seen == expected, f"Missing coefficient indices: {sorted(expected-seen)[:10]}.")
    require(reported_minimum_record == core["minimum_ball"],
            "The summary minimum is not its corresponding JSONL record.")

    # Verify stored rational gates; the analytic inequalities themselves are
    # the separate derivation in tail-bound/proof.md, not recomputed here.
    require(all(Fraction(row["lower"]) > 0 for row in tail["shifted_positive_coefficient"]),
            "The stored shifted tail polynomial lacks a strictly positive coefficient bound.")
    cutoff = tail["cutoff_n"]
    gates = tail["harmonic_gate"]["snapshot"]
    before, after = gates[str(cutoff-1)], gates[str(cutoff+1)]
    require(Fraction(int(before["lower_numerator"]), int(before["denominator"])) > 12 and
            Fraction(int(after["upper_numerator"]), int(after["denominator"])) < 13,
            "The stored rational harmonic gates do not imply the analytic cutoff assumptions.")
    interval_helper = (WORK/"hpl-certificate/common.py").read_bytes()
    require(digest(interval_helper) == tail["interval_helper_sha256"], "The tail interval helper changed.")
    hashes["tail_interval_helper"] = digest(interval_helper)
    prepared_sources = {}
    for name, expected_hash in hpl["source_sha256"].items():
        actual_hash = digest((WORK/name).read_bytes())
        require(actual_hash == expected_hash, f"An exact HPL source changed: {name}.")
        prepared_sources[name] = actual_hash
    hashes["verification_script"] = digest(Path(__file__).read_bytes())
    with localcontext() as context:
        context.prec = 120
        minimum_decimal = str(Decimal(minimum_lower.numerator)/Decimal(minimum_lower.denominator))
    return {
        "success": True,
        "scope": "The finite certificate covers every n=1,...,99999 once, with positive rational lower endpoints; the matching analytic tail begins at n=100000. Together these artifacts cover c_(1,1,n)>0 for every n>=1, not a general four-loop domain theorem.",
        "verification_method": "Exact index-set and rational printed-interval checks, source-hash matching, and core/tail adjacency; no amplitude recomputation or independent rederivation of the tail inequalities.",
        "first_n": core["first_n"], "last_n": core["last_n"],
        "verified_count": len(seen), "tail_first_n": cutoff,
        "duplicate_count": 0, "missing_count": 0, "unexpected_count": 0,
        "all_engine_positive_flags": True, "all_printed_interval_lower_endpoints_positive": True,
        "core_tail_exactly_adjacent": True,
        "minimum_printed_lower_endpoint_n": minimum_n,
        "minimum_printed_ball": minimum_ball,
        "minimum_printed_lower_endpoint_exact": str(minimum_lower),
        "minimum_printed_lower_endpoint_decimal": minimum_decimal,
        "reported_minimum_matches_printed_minimum": minimum_n == core["minimum_n"],
        "reported_minimum_relative_accuracy_bits": core["minimum_relative_accuracy_bits"],
        "engine_precision_bits": core["precision_bits"], "engine_flint_version": core["flint_version"],
        "engine_seconds": core["seconds"], "reported_c111_reference_overlap": True,
        "sha256": hashes, "prepared_hpl_source_sha256": prepared_sources,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=BASE/"verification.json")
    args = parser.parse_args()
    result = verify()
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({key: result[key] for key in (
        "success", "verified_count", "tail_first_n", "core_tail_exactly_adjacent",
        "all_printed_interval_lower_endpoints_positive", "minimum_printed_lower_endpoint_n",
        "minimum_printed_lower_endpoint_decimal", "reported_minimum_relative_accuracy_bits"
    )}, indent=2))


if __name__ == "__main__":
    main()
