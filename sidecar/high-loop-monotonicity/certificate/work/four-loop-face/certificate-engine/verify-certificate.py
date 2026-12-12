#!/usr/bin/env -S uv run --script
"""Aggregate the completed interval certificate without recomputing coefficients.

Checks the exact prescribed pair set, duplicate/missing rows, per-column counts,
summary consistency, and strictly positive printed interval lower endpoints.
Decimal interval strings are converted to exact rationals, never float64.
All relevant prepared inputs, analytic domain sources and output bytes are hashed.
"""

import argparse
import hashlib
import json
import re
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
FACE = BASE.parent
WORK = FACE.parent
NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
BALL = re.compile(rf"\[\s*({NUMBER})\s*\+/-\s*({NUMBER})\s*\]")
ZERO_BALL = re.compile(rf"\[\s*\+/-\s*({NUMBER})\s*\]")
PLAIN = re.compile(NUMBER)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lower_endpoint(text):
    match = BALL.fullmatch(text)
    if match:
        center, radius = (Fraction(Decimal(value)) for value in match.groups())
    else:
        zero = ZERO_BALL.fullmatch(text)
        if zero:
            center, radius = Fraction(0), Fraction(Decimal(zero.group(1)))
        elif PLAIN.fullmatch(text):
            center, radius = Fraction(Decimal(text)), Fraction(0)
        else:
            raise ValueError(f"Unsupported or nonfinite printed ball: {text!r}")
    require(radius >= 0, "A printed interval has negative radius.")
    return center-radius


def decimal_string(value):
    with localcontext() as context:
        context.prec = 120
        return str(Decimal(value.numerator)/Decimal(value.denominator))


def verify(certificate_path, coefficient_path, domain_check_path):
    certificate_bytes = certificate_path.read_bytes()
    coefficient_bytes = coefficient_path.read_bytes()
    check_bytes = domain_check_path.read_bytes()
    certificate, domain_check = json.loads(certificate_bytes), json.loads(check_bytes)
    require(domain_check["success"] is True, "The independent domain check did not pass.")
    expected_count = domain_check["expected_target_count"]
    expected_cells = domain_check["expected_envelope_cell_count"]
    expected_columns = {row["j"]: row for row in domain_check["column"]}
    require(len(expected_columns) == len(domain_check["column"]), "Duplicate columns in the domain check.")
    expected_pairs = {(i, j) for j, row in expected_columns.items() if j >= 3
                      for i in range(j, row["target_height"])}
    require(len(expected_pairs) == expected_count, "The domain-check pair set and total disagree.")
    require(certificate["mode"] == "complete prescribed complement", "The result is a calibration subset.")
    require(certificate["cells"] == expected_cells, "The engine did not traverse the prescribed envelope.")
    require(certificate["checked"] == certificate["positive"] == expected_count,
            "The engine summary does not certify every expected target positive.")
    require(certificate["negative"] == certificate["uncertain"] == 0,
            "The engine reports a negative or unresolved coefficient.")
    require(certificate["reference_33_checked"] is True and certificate["reference_33_overlap"] is True,
            "The engine's prior exact-reference overlap check is not recorded as passed.")

    records, counts = {}, Counter()
    minimum_pair, minimum_lower = None, None
    for line_number, line in enumerate(coefficient_bytes.splitlines(), start=1):
        require(bool(line.strip()), f"Empty coefficient record on line {line_number}.")
        row = json.loads(line)
        require(type(row["i"]) is int and type(row["j"]) is int,
                "Coefficient indices must be integers.")
        pair = row["i"], row["j"]
        require(pair not in records, f"Repeated coefficient pair {pair}.")
        require(pair in expected_pairs, f"Unexpected coefficient pair {pair}.")
        require(row["positive"] is True, f"The engine did not mark coefficient {pair} positive.")
        lower = lower_endpoint(row["ball"])
        require(lower > 0, f"Printed interval lower endpoint is not positive at {pair}.")
        records[pair] = row
        counts[pair[1]] += 1
        if minimum_lower is None or lower < minimum_lower:
            minimum_pair, minimum_lower = pair, lower
    missing = expected_pairs-records.keys()
    require(not missing, f"Missing {len(missing)} prescribed pairs; first: {sorted(missing)[:5]}.")
    require(len(records) == expected_count, "Coefficient record count differs from the required pair set.")

    summary_columns = {}
    for row in certificate["column"]:
        j = row["j"]
        require(j not in summary_columns, f"Duplicate summary column {j}.")
        require(j in expected_columns and expected_columns[j]["expected_target_count"] > 0,
                f"Unexpected nonempty summary column {j}.")
        require(row["count"] == counts[j] == expected_columns[j]["expected_target_count"],
                f"Summary, JSONL and domain counts disagree in column {j}.")
        pair = row["minimum_i"], j
        require(pair in records and row["minimum_ball"] == records[pair]["ball"],
                f"Column {j}'s minimum ball is not the corresponding coefficient record.")
        require(lower_endpoint(row["minimum_ball"]) > 0,
                f"Column {j}'s displayed minimum interval is not positive.")
        summary_columns[j] = row
    required_columns = {j for j, row in expected_columns.items() if row["expected_target_count"]}
    require(summary_columns.keys() == required_columns, "The summary omits a target column.")
    require(certificate["minimum_relative_accuracy_bits"] ==
            min(row["minimum_accuracy_bits"] for row in summary_columns.values()),
            "The reported global accuracy does not equal the minimum reported column accuracy.")
    reported_minimum = tuple(certificate["minimum_lower_endpoint_index"])
    require(reported_minimum in records and certificate["minimum_ball"] == records[reported_minimum]["ball"],
            "The global minimum ball is not the corresponding coefficient record.")

    bound_paths = {
        "principal_band": FACE/"principal-band.json",
        "bulk": FACE/"principal-residual-bulk-64.json",
        "domain": FACE/"core-domain.txt",
        "count_record": FACE/"certificate-engine-principal-core.json",
        "prepared_manifest": BASE/"manifest.json",
        "prepared_data": BASE/"data.txt",
    }
    hashes, inputs = {}, {}
    for key, path in bound_paths.items():
        inputs[key] = path.read_bytes()
        hashes[key] = sha(inputs[key])
        require(hashes[key] == domain_check["hash_binding"][key],
                f"Previously checked binding changed: {key}.")
    manifest = json.loads(inputs["prepared_manifest"])
    require(hashes["prepared_data"] == manifest["data_sha256"], "Prepared data no longer match the manifest.")
    require(certificate["states"] == manifest["state_count"] and
            certificate["sparse_terms_per_cell"] == manifest["sparse_term_count"],
            "Engine state/sparsity metadata disagree with the prepared data manifest.")
    source_hashes = {}
    for relative, expected_hash in manifest["source_sha256"].items():
        actual_hash = sha((WORK/relative).read_bytes())
        require(actual_hash == expected_hash, f"Prepared source changed: {relative}.")
        source_hashes[relative] = actual_hash
    hashes.update({
        "engine_cpp": sha((BASE/"engine.cpp").read_bytes()),
        "prepare_py": sha((BASE/"prepare.py").read_bytes()),
        "check_domain_py": sha((BASE/"check-domain.py").read_bytes()),
        "check_domain_json": sha(check_bytes),
        "certificate_json": sha(certificate_bytes),
        "coefficient_jsonl": sha(coefficient_bytes),
        "verification_script": sha(Path(__file__).read_bytes()),
    })
    return {
        "success": True,
        "claim_scope": "Every prescribed finite-complement face coefficient c_ij is positive. Analytic tails and the first two normal families are separate inputs; no off-face or function-value claim is made here.",
        "method": "Exact pair-set/count aggregation plus rational parsing of every printed interval's center-minus-radius; no coefficient recomputation.",
        "expected_target_count": expected_count, "verified_record_count": len(records),
        "expected_envelope_cells": expected_cells, "reported_envelope_cells": certificate["cells"],
        "duplicate_count": 0, "missing_count": 0, "unexpected_count": 0,
        "all_engine_positive_flags": True, "all_printed_lower_endpoints_positive": True,
        "minimum_printed_lower_endpoint_index": minimum_pair,
        "minimum_printed_ball": records[minimum_pair]["ball"],
        "minimum_printed_lower_endpoint_exact": str(minimum_lower),
        "minimum_printed_lower_endpoint_decimal": decimal_string(minimum_lower),
        "reported_minimum_index_matches_printed_minimum": reported_minimum == minimum_pair,
        "reported_minimum_relative_accuracy_bits": certificate["minimum_relative_accuracy_bits"],
        "reported_reference_33_overlap": True,
        "engine_precision_bits": certificate["precision_bits"],
        "engine_flint_version": certificate["flint_version"],
        "engine_seconds": certificate["seconds"],
        "column": [{"j": j, "expected_count": row["expected_target_count"],
                    "verified_count": counts[j],
                    "summary_count": summary_columns[j]["count"] if j in summary_columns else 0}
                   for j, row in sorted(expected_columns.items())],
        "sha256": hashes, "prepared_source_sha256": source_hashes,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=BASE/"certificate.json")
    parser.add_argument("--coefficient", type=Path, default=BASE/"certificate-coefficient.jsonl")
    parser.add_argument("--domain-check", type=Path, default=BASE/"check-domain.json")
    parser.add_argument("--output", type=Path, default=BASE/"verification.json")
    args = parser.parse_args()
    report = verify(args.certificate, args.coefficient, args.domain_check)
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({key: report[key] for key in (
        "success", "verified_record_count", "expected_envelope_cells", "duplicate_count",
        "missing_count", "all_printed_lower_endpoints_positive",
        "minimum_printed_lower_endpoint_index", "minimum_printed_lower_endpoint_decimal",
        "reported_minimum_relative_accuracy_bits"
    )}, indent=2))


if __name__ == "__main__":
    main()
