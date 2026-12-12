#!/usr/bin/env -S uv run --script
"""Exact complement/envelope counts for the final principal-band coverage.

This reads the actual rational bulk threshold and band thresholds, proves their
harmonic cutoffs with streamed directed integer bounds, and counts only indices.
No amplitude coefficient or large certificate recurrence is evaluated.
"""

import argparse
import hashlib
import importlib.util
import json
import time
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("face_core_count_common", BASE/"certificate-engine-core.py")
common = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(common)
FIRST_NORMAL = 3
FREE_INDEX_MINIMUM = 8
LOWER_STATES = 428


def rational_harmonic_cutoffs(values, scale_digits=40):
    """Use L_n=sum floor(10^digits/k), with L_n<=scale*H_n<=L_n+n."""
    scale = 10**scale_digits
    pending = sorted(set(Fraction(value) for value in values))
    if not pending or pending[0] <= 0:
        raise ValueError("All harmonic thresholds must be positive.")
    result = {}
    n, lower = 0, 0
    while pending:
        previous_lower = lower
        n += 1
        lower += scale//n
        upper, previous_upper = lower+n, previous_lower+n-1
        while pending:
            threshold = pending[0]
            numerator, denominator = threshold.numerator, threshold.denominator
            if lower*denominator < numerator*scale:
                if upper*denominator >= numerator*scale:
                    raise ArithmeticError("A directed interval straddles a threshold; increase scale_digits.")
                break
            if previous_upper*denominator >= numerator*scale:
                raise ArithmeticError("Minimality is not certified at this precision.")
            result[threshold] = {
                "harmonic_threshold": str(threshold), "least_index_i": n+1,
                "least_harmonic_subscript": n,
                "bound_denominator": str(scale),
                "previous_lower_numerator": str(previous_lower),
                "previous_upper_numerator": str(previous_upper),
                "current_lower_numerator": str(lower),
                "current_upper_numerator": str(upper),
                "previous_upper_decimal": common.decimal_ratio(previous_upper, scale),
                "current_lower_decimal": common.decimal_ratio(lower, scale),
                "previous_strictly_below_margin_lower": common.decimal_ratio(
                    numerator*scale-previous_upper*denominator, scale*denominator),
                "current_at_least_threshold_margin_lower": common.decimal_ratio(
                    lower*denominator-numerator*scale, scale*denominator),
                "minimality_certified": True,
            }
            pending.pop(0)
    return result


def build_report(scale_digits=40):
    start = time.monotonic()
    band_path = BASE/"principal-band.json"
    bulk_path = BASE/"principal-residual-bulk-64.json"
    band_bytes, bulk_bytes = band_path.read_bytes(), bulk_path.read_bytes()
    band_source, bulk_source = json.loads(band_bytes), json.loads(bulk_bytes)
    if bulk_source["success"] is not True:
        raise ArithmeticError("The saved bulk certificate is not marked successful.")
    bulk_threshold = Fraction(bulk_source["harmonic_threshold"])
    bulk_minimum = int(bulk_source["minimum_index_in_residual"])
    bands = [{"first": row["normal_index_band"][0],
              "last": row["normal_index_band"][1],
              "threshold": Fraction(row["harmonic_threshold"]),
              "residual_minimum": row["residual_minimum_index"]}
             for row in band_source["band"]]
    cutoffs = rational_harmonic_cutoffs([bulk_threshold]+[row["threshold"] for row in bands], scale_digits)
    cutoff_i = {threshold: record["least_index_i"] for threshold, record in cutoffs.items()}
    square_cutoff = max(cutoff_i[bulk_threshold], bulk_minimum)
    jmax = square_cutoff-1
    normal_threshold = [None]*(jmax+1)
    for band in bands:
        first, last = max(FIRST_NORMAL, band["first"]), min(jmax, band["last"])
        if first <= last and first < band["residual_minimum"]:
            raise ArithmeticError("A source band starts below its stated residual minimum index.")
        for j in range(first, last+1):
            old = normal_threshold[j]
            normal_threshold[j] = band["threshold"] if old is None else min(old, band["threshold"])
    if any(threshold is None for threshold in normal_threshold[FIRST_NORMAL:]):
        raise ArithmeticError("The source bands do not cover the entire unresolved normal range.")
    column_cutoff = [None if threshold is None else max(FREE_INDEX_MINIMUM, cutoff_i[threshold])
                     for threshold in normal_threshold]
    merged = []
    for band in common.grouped_integer_values(normal_threshold, FIRST_NORMAL):
        excluded_i = max(FREE_INDEX_MINIMUM, cutoff_i[band["value"]])
        merged.append({
            "normal_index_band": [band["first"], band["last"]],
            "harmonic_threshold": str(band["value"]),
            "first_excluded_i": excluded_i,
            "maximum_remaining_i": excluded_i-1,
            "unordered_pair_count": common.unordered_band_count(band["first"], band["last"], excluded_i),
        })
    core_column = [
        {"j": j, "retained_i_range": [j, column_cutoff[j]-1],
         "harmonic_threshold": str(normal_threshold[j]),
         "unordered_pair_count": max(0, column_cutoff[j]-j)}
        for j in range(FIRST_NORMAL, jmax+1)
    ]
    maximum_i = [0]*(jmax+1)
    running = -1
    for j in range(jmax, FIRST_NORMAL-1, -1):
        running = max(running, column_cutoff[j]-1)
        maximum_i[j] = running
    for j in range(FIRST_NORMAL):
        maximum_i[j] = maximum_i[FIRST_NORMAL]
    envelope_band = [
        {"normal_column_band": [band["first"], band["last"]],
         "retained_i_range": [0, band["value"]],
         "cell_count": (band["last"]-band["first"]+1)*(band["value"]+1)}
        for band in common.grouped_integer_values(maximum_i)
    ]
    cells = sum(value+1 for value in maximum_i)
    total_pairs = sum(band["unordered_pair_count"] for band in merged)
    if total_pairs != sum(column["unordered_pair_count"] for column in core_column):
        raise AssertionError("Band and normal-column pair counts disagree.")
    one_slice_entries = LOWER_STATES*(jmax+1)
    return {
        "scope": "Exact finite-complement feasibility counts only; no amplitude coefficients evaluated.",
        "source": {
            "principal_band_file": band_path.name, "principal_band_sha256": hashlib.sha256(band_bytes).hexdigest(),
            "bulk_file": bulk_path.name, "bulk_sha256": hashlib.sha256(bulk_bytes).hexdigest(),
            "bulk_certificate_status": "Saved successful final certificate; not an interim threshold.",
            "band_scope": band_source["scope"],
        },
        "coverage": {
            "proved_normal_families": [1, 2],
            "bulk_harmonic_threshold": str(bulk_threshold),
            "bulk_residual_minimum_index": bulk_minimum,
            "bulk_harmonic_cutoff_i": cutoff_i[bulk_threshold],
            "bulk_minimum_index_automatic": cutoff_i[bulk_threshold] >= bulk_minimum,
            "first_fully_covered_normal_index": square_cutoff,
            "band_free_index_minimum": FREE_INDEX_MINIMUM,
            "all_band_harmonic_cutoffs_meet_free_minimum": all(cutoff_i[band["threshold"]] >= FREE_INDEX_MINIMUM for band in bands),
        },
        "harmonic_bound": {
            "scale_digits": scale_digits, "scale": str(10**scale_digits),
            "method": "L_n=sum floor(scale/k); L_n/scale<=H_n<=(L_n+n)/scale; thresholds compared by integer cross-multiplication.",
            "threshold": [cutoffs[threshold] for threshold in sorted(cutoffs)],
        },
        "merged_band_count": merged,
        "remaining_normal_column": core_column,
        "remaining_unordered_pair_count": total_pairs,
        "maximum_remaining_i": max(maximum_i), "maximum_remaining_j": jmax,
        "downclosed_envelope": {
            "definition": "Column j retains i=0,...,max_(k>=max(j,3),k<=Jmax)(first_excluded_i(k)-1).",
            "band": envelope_band,
            "column": [{"j": j, "maximum_i": value, "height": value+1}
                       for j, value in enumerate(maximum_i)],
            "cell_count": cells,
            "bounding_rectangle_cell_count": (max(maximum_i)+1)*(jmax+1),
        },
        "memory": {
            "dependency_pruned_lower_function_states": LOWER_STATES,
            "one_streamed_array": common.memory_record(one_slice_entries),
            "two_live_streamed_arrays": common.memory_record(2*one_slice_entries),
            "unstreamed_function_envelope": common.memory_record(LOWER_STATES*cells),
            "limitation": "Per-worker payload only. Two arrays are counted explicitly; interpreter objects, dynamic limbs, scratch buffers and additional parallel workers are not included.",
        },
        "seconds": time.monotonic()-start,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scale-digits", type=int, default=40)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--domain-output", type=Path, default=BASE/"core-domain.txt")
    args = parser.parse_args()
    if args.scale_digits < 1:
        parser.error("scale-digits must be positive.")
    report = build_report(args.scale_digits)
    targets = {column["j"]: column["retained_i_range"][1]+1
               for column in report["remaining_normal_column"]}
    domain_lines = [str(report["maximum_remaining_j"])]
    for column in report["downclosed_envelope"]["column"]:
        j = column["j"]
        domain_lines.append(f"{j} {targets.get(j, 0)} {column['height']}")
    domain_text = "\n".join(domain_lines)+"\n"
    args.domain_output.write_text(domain_text)
    report["engine_domain"] = {
        "file": args.domain_output.name,
        "sha256": hashlib.sha256(domain_text.encode()).hexdigest(),
        "format": "First line Jmax; then j targetHeight envelopeHeight for j=0,...,Jmax. Target rows are 0<=i<targetHeight, but only unordered mixed pairs i>=j>=3 require signs; columns 0,1,2 have targetHeight zero.",
    }
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({
        "bulk_harmonic_threshold": report["coverage"]["bulk_harmonic_threshold"],
        "bulk_cutoff_i": report["coverage"]["bulk_harmonic_cutoff_i"],
        "remaining_pairs": report["remaining_unordered_pair_count"],
        "maximum_indices": [report["maximum_remaining_i"], report["maximum_remaining_j"]],
        "envelope_cells": report["downclosed_envelope"]["cell_count"],
        "two_array_entries": report["memory"]["two_live_streamed_arrays"]["entries"],
        "seconds": report["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
