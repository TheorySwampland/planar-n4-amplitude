#!/usr/bin/env -S uv run --script
"""Exact feasibility counts for the unresolved four-loop face certificate.

This performs no amplitude-coefficient evaluations. Harmonic threshold indices
are certified by streamed fixed-integer lower/upper bounds, and region and memory
counts use integer arithmetic. The accepted proof inputs are: normal families
min(i,j)=1,2 are covered; H_min>=7 is covered; and the supplied band thresholds.
"""

import argparse
import hashlib
import json
import time
from decimal import Decimal, localcontext
from pathlib import Path

BASE = Path(__file__).resolve().parent
SQUARE_THRESHOLD = 7
FIRST_UNRESOLVED_NORMAL = 3
LOWER_FUNCTION_STATES = 441
WORD_STATES = 3527


def decimal_ratio(numerator, denominator, digits=60):
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(numerator)/Decimal(denominator))


def harmonic_thresholds(thresholds, scale_digits=40):
    """Certify the least i with H_(i-1)>=T without large rational denominators."""
    scale = 10**scale_digits
    targets = sorted(set(thresholds))
    if not targets or min(targets) <= 0:
        raise ValueError("Thresholds must be positive integers.")
    result = {}
    n, lower = 0, 0
    while targets:
        previous_lower = lower
        n += 1
        lower += scale//n
        target = targets[0]
        target_scaled = target*scale
        upper = lower+n
        if lower >= target_scaled:
            previous_upper = previous_lower+n-1
            if previous_upper >= target_scaled:
                raise ArithmeticError("The chosen fixed-integer precision does not certify minimality.")
            result[target] = {
                "harmonic_threshold": target,
                "least_harmonic_subscript_n": n,
                "least_index_i": n+1,
                "previous_harmonic_subscript": n-1,
                "previous_lower_numerator": str(previous_lower),
                "previous_upper_numerator": str(previous_upper),
                "current_lower_numerator": str(lower),
                "current_upper_numerator": str(upper),
                "common_denominator": str(scale),
                "previous_upper_decimal": decimal_ratio(previous_upper, scale),
                "current_lower_decimal": decimal_ratio(lower, scale),
                "previous_strictly_below_margin_lower": decimal_ratio(target_scaled-previous_upper, scale),
                "current_at_least_threshold_margin_lower": decimal_ratio(lower-target_scaled, scale),
                "minimality_certified": True,
            }
            targets.pop(0)
        elif upper >= target_scaled:
            raise ArithmeticError("A harmonic interval straddles its threshold; increase scale_digits.")
    return result


def grouped_integer_values(values, start=0):
    groups = []
    for index in range(start, len(values)):
        value = values[index]
        if groups and groups[-1]["value"] == value:
            groups[-1]["last"] = index
        else:
            groups.append({"first": index, "last": index, "value": value})
    return groups


def unordered_band_count(first, last, excluded_i):
    last = min(last, excluded_i-1)
    if last < first:
        return 0
    length = last-first+1
    return length*excluded_i-(first+last)*length//2


def memory_record(entries):
    return {
        "entries": entries,
        "payload": [{"bytes_per_entry": width, "bytes": entries*width,
                     "MiB": decimal_ratio(entries*width, 2**20, 30),
                     "GiB": decimal_ratio(entries*width, 2**30, 30)}
                    for width in (32, 48, 64)],
    }


def build_report(scale_digits=40):
    started = time.monotonic()
    tail_path, band_path = BASE/"tail.md", BASE/"banded-threshold.json"
    tail_bytes, band_bytes = tail_path.read_bytes(), band_path.read_bytes()
    band_source = json.loads(band_bytes)
    original_bands = [{"first": row["normal_index_band"][0],
                       "last": row["normal_index_band"][1],
                       "threshold": row["harmonic_threshold"]}
                      for row in band_source["result"]]
    thresholds = harmonic_thresholds(
        [SQUARE_THRESHOLD]+[row["threshold"] for row in original_bands], scale_digits,
    )
    threshold_i = {threshold: record["least_index_i"] for threshold, record in thresholds.items()}
    jmax = threshold_i[SQUARE_THRESHOLD]-1
    normal_threshold = [None]*(jmax+1)
    source_band_counts = []
    for band in original_bands:
        first = max(FIRST_UNRESOLVED_NORMAL, band["first"])
        last = min(jmax, band["last"])
        if first > last:
            continue
        for j in range(first, last+1):
            old = normal_threshold[j]
            normal_threshold[j] = band["threshold"] if old is None else min(old, band["threshold"])
        excluded_i = threshold_i[band["threshold"]]
        source_band_counts.append({
            "source_normal_index_band": [band["first"], band["last"]],
            "effective_normal_index_band": [first, last],
            "harmonic_threshold": band["threshold"],
            "first_excluded_i": excluded_i,
            "maximum_remaining_i": excluded_i-1,
            "unordered_pair_count": unordered_band_count(first, last, excluded_i),
        })
    if any(value is None for value in normal_threshold[FIRST_UNRESOLVED_NORMAL:]):
        raise ArithmeticError("The supplied bands do not cover every unresolved normal index.")
    merged_bands = []
    for band in grouped_integer_values(normal_threshold, FIRST_UNRESOLVED_NORMAL):
        excluded_i = threshold_i[band["value"]]
        merged_bands.append({
            "normal_index_band": [band["first"], band["last"]],
            "harmonic_threshold": band["value"],
            "first_excluded_i": excluded_i,
            "maximum_remaining_i": excluded_i-1,
            "unordered_pair_count": unordered_band_count(band["first"], band["last"], excluded_i),
        })

    # Downward closure: column j needs every source column k>=max(j,3).
    max_i_by_column = [0]*(jmax+1)
    suffix_maximum = -1
    for j in range(jmax, FIRST_UNRESOLVED_NORMAL-1, -1):
        suffix_maximum = max(suffix_maximum, threshold_i[normal_threshold[j]]-1)
        max_i_by_column[j] = suffix_maximum
    for j in range(FIRST_UNRESOLVED_NORMAL):
        max_i_by_column[j] = max_i_by_column[FIRST_UNRESOLVED_NORMAL]
    envelope_bands = [
        {"normal_column_band": [band["first"], band["last"]],
         "retained_i_range": [0, band["value"]],
         "cell_count": (band["last"]-band["first"]+1)*(band["value"]+1)}
        for band in grouped_integer_values(max_i_by_column)
    ]
    envelope_cells = sum(maximum+1 for maximum in max_i_by_column)
    rectangle_cells = (max(max_i_by_column)+1)*(jmax+1)
    total_pairs = sum(band["unordered_pair_count"] for band in merged_bands)
    if envelope_cells != sum(band["cell_count"] for band in envelope_bands):
        raise AssertionError("The envelope partition has inconsistent cell counts.")
    return {
        "scope": "Exact feasibility counts only; no amplitude coefficients or core-certificate grid were evaluated.",
        "proof_input": {
            "tail_file": str(tail_path), "tail_sha256": hashlib.sha256(tail_bytes).hexdigest(),
            "band_file": str(band_path), "band_sha256": hashlib.sha256(band_bytes).hexdigest(),
            "covered_normal_families": [1, 2],
            "square_harmonic_threshold": SQUARE_THRESHOLD,
            "interpretation": "Unordered remaining pairs have i>=j>=3, j<threshold_i(7), and i<threshold_i(T_j).",
        },
        "harmonic_bound_method": {
            "scale_digits": scale_digits, "scale": str(10**scale_digits),
            "lower": "L_n=sum_(k=1)^n floor(scale/k); L_n/scale<=H_n",
            "upper": "H_n<=(L_n+n)/scale",
            "minimality": "The first certified lower crossing is accepted only if the preceding upper bound is strictly below the threshold.",
            "arithmetic": "Streamed integer division/addition; no floating harmonic sum or huge Fraction denominator.",
        },
        "harmonic_threshold": [thresholds[key] for key in sorted(thresholds)],
        "source_band_count": source_band_counts,
        "merged_band_count": merged_bands,
        "remaining_unordered_pair_count": total_pairs,
        "maximum_remaining_i": max(row["maximum_remaining_i"] for row in merged_bands),
        "maximum_remaining_j": jmax,
        "downclosed_envelope": {
            "definition": "Column j=0,...,Jmax retains i=0,...,max_(k>=max(j,3),k<=Jmax)(threshold_i(T_k)-1).",
            "band": envelope_bands,
            "cell_count": envelope_cells,
            "bounding_rectangle_cell_count": rectangle_cells,
        },
        "memory": {
            "lower_function_states": LOWER_FUNCTION_STATES,
            "word_states": WORD_STATES,
            "streamed_one_slice_lower_functions": memory_record(LOWER_FUNCTION_STATES*(jmax+1)),
            "unstreamed_lower_functions_envelope": memory_record(LOWER_FUNCTION_STATES*envelope_cells),
            "unstreamed_words_envelope": memory_record(WORD_STATES*envelope_cells),
            "unstreamed_words_bounding_rectangle": memory_record(WORD_STATES*rectangle_cells),
            "limitation": "Payload estimates only; exclude pointers, allocation overhead, additional recurrence generations, work buffers, and precision-dependent storage beyond the assumed entry size.",
        },
        "seconds": time.monotonic()-started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scale-digits", type=int, default=40)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    if args.scale_digits < 1:
        parser.error("scale-digits must be positive.")
    report = build_report(args.scale_digits)
    args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({
        "threshold_i": {row["harmonic_threshold"]: row["least_index_i"]
                        for row in report["harmonic_threshold"]},
        "remaining_unordered_pair_count": report["remaining_unordered_pair_count"],
        "maximum_remaining_indices": [report["maximum_remaining_i"], report["maximum_remaining_j"]],
        "envelope_cells": report["downclosed_envelope"]["cell_count"],
        "streamed_entries": report["memory"]["streamed_one_slice_lower_functions"]["entries"],
        "seconds": report["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
