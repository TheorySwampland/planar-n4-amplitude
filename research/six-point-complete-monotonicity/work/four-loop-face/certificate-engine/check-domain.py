#!/usr/bin/env -S uv run --script
"""Independently read and check the finite certificate's index-domain file.

Reconstructs the complement from the finalized analytic JSON thresholds, using
directed fixed-integer harmonic bounds. It does not import the domain generator,
evaluate amplitude coefficients, or audit the analytic polynomial proofs.
"""

import argparse
import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
FACE = BASE.parent
EXPECTED_TARGETS = 41391
EXPECTED_CELLS = 52701
SCALE = 10**40


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def harmonic_cutoff(threshold):
    numerator, denominator = threshold.numerator, threshold.denominator
    n, lower = 0, 0
    while True:
        old_lower = lower
        n += 1
        lower += SCALE//n
        if lower*denominator >= numerator*SCALE:
            previous_upper = old_lower+n-1
            require(previous_upper*denominator < numerator*SCALE,
                    "Harmonic cutoff minimality is not resolved by the fixed-integer bounds.")
            return {"threshold": str(threshold), "least_i": n+1,
                    "previous_upper_numerator": str(previous_upper),
                    "current_lower_numerator": str(lower), "denominator": str(SCALE)}
        require((lower+n)*denominator < numerator*SCALE,
                "A directed harmonic interval straddles a threshold.")


def verify(domain_path):
    band_bytes = (FACE/"principal-band.json").read_bytes()
    bulk_bytes = (FACE/"principal-residual-bulk-64.json").read_bytes()
    count_bytes = (FACE/"certificate-engine-principal-core.json").read_bytes()
    domain_bytes = domain_path.read_bytes()
    band, bulk, count = map(json.loads, (band_bytes, bulk_bytes, count_bytes))
    require(bulk["success"] is True, "The final bulk certificate is not successful.")
    require(count["coverage"]["proved_normal_families"] == [1, 2],
            "This verifier's finite complement assumes the first two normal families are proved.")
    match = re.search(r"free\s+i\s*>=\s*(\d+)", band["scope"])
    require(match is not None, "The analytic band scope does not specify the free-index minimum.")
    free_minimum = int(match.group(1))
    thresholds = {Fraction(row["harmonic_threshold"]) for row in band["band"]}
    bulk_threshold = Fraction(bulk["harmonic_threshold"])
    thresholds.add(bulk_threshold)
    cutoff = {threshold: harmonic_cutoff(threshold) for threshold in sorted(thresholds)}
    jmax = max(cutoff[bulk_threshold]["least_i"], int(bulk["minimum_index_in_residual"]))-1
    targets = [0]*(jmax+1)
    for j in range(3, jmax+1):
        applicable = [row for row in band["band"]
                      if row["normal_index_band"][0] <= j <= row["normal_index_band"][1]
                      and j >= row["residual_minimum_index"]]
        require(bool(applicable), f"No analytic band covers normal index {j}.")
        targets[j] = min(max(free_minimum, cutoff[Fraction(row["harmonic_threshold"])]["least_i"])
                         for row in applicable)
    envelopes = [0]*(jmax+1)
    suffix = 0
    for j in range(jmax, -1, -1):
        suffix = max(suffix, targets[j])
        envelopes[j] = suffix

    lines = domain_bytes.decode("ascii").splitlines()
    require(bool(lines) and len(lines[0].split()) == 1, "Missing or malformed domain header.")
    require(int(lines[0]) == jmax, "The domain header disagrees with the analytic bulk cutoff.")
    require(len(lines) == jmax+2, "The domain must contain exactly one row per normal column.")
    columns = []
    for expected_j, line in enumerate(lines[1:]):
        fields = line.split()
        require(len(fields) == 3, f"Malformed domain row {expected_j}.")
        j, target, envelope = map(int, fields)
        require(j == expected_j, "Domain columns are missing, duplicated, or out of order.")
        require(target == targets[j], f"Target height disagrees with the analytic band at column {j}.")
        require(envelope == envelopes[j], f"Downward-closure height is incorrect at column {j}.")
        columns.append({"j": j, "target_height": target, "envelope_height": envelope,
                        "expected_target_count": max(0, target-j) if j >= 3 else 0,
                        "expected_cell_count": envelope})
    target_count = sum(row["expected_target_count"] for row in columns)
    cell_count = sum(row["expected_cell_count"] for row in columns)
    require(target_count == EXPECTED_TARGETS == count["remaining_unordered_pair_count"],
            "The total target count is inconsistent with the fixed finite-certificate claim.")
    require(cell_count == EXPECTED_CELLS == count["downclosed_envelope"]["cell_count"],
            "The recurrence-envelope count is inconsistent with the fixed certificate claim.")

    hashes = {"principal_band": digest(band_bytes), "bulk": digest(bulk_bytes),
              "domain": digest(domain_bytes), "count_record": digest(count_bytes)}
    require(hashes["principal_band"] == count["source"]["principal_band_sha256"],
            "The domain count record is not bound to the current analytic band file.")
    require(hashes["bulk"] == count["source"]["bulk_sha256"],
            "The domain count record is not bound to the current final bulk file.")
    require(hashes["domain"] == count["engine_domain"]["sha256"],
            "The engine domain bytes differ from the domain count record's binding.")

    manifest_bytes = (BASE/"manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    data_hash = digest((BASE/"data.txt").read_bytes())
    require(data_hash == manifest["data_sha256"], "Prepared recurrence data do not match their manifest hash.")
    hashes.update({"prepared_manifest": digest(manifest_bytes), "prepared_data": data_hash})
    return {
        "success": True,
        "scope": "Independent domain-file implementation QA only; no amplitude coefficients evaluated.",
        "domain_file": str(domain_path), "Jmax": jmax,
        "expected_target_count": target_count, "expected_envelope_cell_count": cell_count,
        "maximum_target_i": max(targets)-1,
        "hash_binding": hashes,
        "harmonic_cutoff": list(cutoff.values()),
        "column": columns,
        "prepared_state_count": manifest["state_count"],
        "prepared_prefix_state_count": manifest["prefix_state_count"],
        "interpretation": "The target count includes only i>=j>=3 with i<target_height; envelope heights count every required recurrence cell including dependency columns 0,1,2.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--domain", type=Path, default=FACE/"core-domain.txt")
    parser.add_argument("--output", type=Path, default=BASE/"check-domain.json")
    args = parser.parse_args()
    report = verify(args.domain)
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({key: report[key] for key in (
        "success", "Jmax", "expected_target_count", "expected_envelope_cell_count", "hash_binding"
    )}, indent=2))


if __name__ == "__main__":
    main()
