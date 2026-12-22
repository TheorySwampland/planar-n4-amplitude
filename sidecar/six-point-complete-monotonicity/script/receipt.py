"""Read an existing two-loop replay. No Lean/Lake invocation and no writes."""
from __future__ import annotations

import argparse
import csv
import gzip
from contextlib import redirect_stdout
import json
from pathlib import Path
import re
import sys

from stage import AXIOMS, BASE, EVIDENCE, PROOF, REPO, TREE, UNIT, VERIFY, assemble, check, digest, git

INDEX = "ffb09cbb1354da0678b4251f4f37e50efa2ebf7e"
NAMESPACE = BASE.replace(".", "/")
STAGES = ("resolve_dependencies", "build_challenge", "build_solution",
          "export_challenge", "export_solution", "compare_statements", "check_axioms")


def audit_entries(source, output, count=47):
    requested = re.findall(r"^#print axioms (\S+)", source.decode(), re.M)
    results = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]+)\]", output.decode())
    check(len(results) == len(requested) == count, "Incomplete recorded audit")
    for name, (full, items) in zip(requested, results):
        check(full in {name, BASE + "." + name}, f"Wrong audit entry {name}")
        check({s.strip() for s in items.split(",")} == AXIOMS, f"Unexpected axioms for {name}")
    return {"sha256": digest(output), "lists_checked": len(results), "each_uses": sorted(AXIOMS)}


def comparator(data, expected):
    result = json.loads(data)
    report = result["report"]
    check(result["judgement"] == "accepted", "Two-loop acceptance has not been established")
    for key, target in expected.items():
        value = report["config"].get(key)
        if key == "permitted_axioms":
            check(set(value) == set(target), "Axiom whitelist mismatch")
        else:
            check(value == target, f"Configuration mismatch for {key}")
    stages = {key: report[key]["judgement"] for key in STAGES}
    kernels = {key: info["judgement"] for key, info in report["kernel_reports"].items()}
    check("Lean default" in kernels, "Missing Lean kernel report")
    check(all(v == "success" for v in [*stages.values(), *kernels.values()]), "Comparator step failed")
    text = report["build_solution"]["output"]["proc"]["stdout"]
    rebuilt = sorted(set(re.findall(r"Built " + re.escape(BASE) + r"\.([A-Za-z0-9.]+) ", text)))
    return {"sha256": digest(data), "judgement": result["judgement"],
            "new_local_modules_built_by_comparator": rebuilt,
            "sandboxed": result["sandboxed"], "config": expected, "steps": stages,
            "kernel_reports": kernels}


def verify_index(package, files, built):
    table = git("show", f"{INDEX}:{UNIT}/{VERIFY}module.tsv")
    rows = list(csv.DictReader(table.decode().splitlines(), delimiter="\t"))
    check(sorted(r["module"] for r in rows) == sorted(files), "Module index differs from source")
    successful = []
    for row in rows:
        module = row["module"]
        data = package["output/" + module.replace(".", "/") + ".lean"]
        check(digest(data) == row["source_sha256"], module)
        check(len(data.splitlines()) == int(row["physical_lines"]), module)
        if row["rebuilt_before_queue_change"] == "yes":
            successful.append(module)
    check(set(successful) <= set(built), "Missing successful individual module log")
    return {"commit": INDEX, "sha256": digest(table), "matching_source_hashes": len(rows),
            "incremental_entries_with_timestamp": sum(r["incremental_success_utc"] != "-" for r in rows),
            "successful_separate_rebuilds_at_snapshot": len(successful)}


def inspect(replay, package):
    project, record = replay / "project", replay / "record"
    config = json.loads(package[VERIFY + "two.json"])
    files, built, products = [], [], []
    for path, data in sorted(package.items()):
        if not path.startswith("output/"):
            continue
        rel = path[len("output/"):]
        if rel.startswith("vendor/"):
            continue
        check((project / rel).read_bytes() == data, f"Replay mismatch {rel}")
        if not rel.endswith(".lean"):
            continue
        mod = rel[:-5].replace("/", ".")
        files.append(mod)
        log = record / (mod + ".log")
        if log.is_file() and "Build completed successfully" in log.read_text():
            built.append(mod)
        olean = project / ".lake/build/lib/lean" / Path(rel).with_suffix(".olean")
        if olean.is_file() and olean.stat().st_size:
            products.append(mod)
    check(len(files) == 48, "Unexpected source inventory")
    challenge = project / NAMESPACE / "TwoLoop/Challenge.lean"
    check(challenge.read_bytes() == package["input/TwoLoop.lean"], "Changed challenge")
    extra = {p.relative_to(project).as_posix() for p in (project / "ResearchAtlas").rglob("*.lean")}
    extra -= {name.replace(".", "/") + ".lean" for name in files}
    check(extra <= {NAMESPACE + f"/{loop}/Challenge.lean" for loop in ("OneLoop", "TwoLoop")},
          "Unexpected source in replay")
    for name in extra:
        loop = Path(name).parent.name
        check((project / name).read_bytes() == package[f"input/{loop}.lean"], name)
    version = (record / "version.log").read_text().strip()
    check("4.37.0-rc1" in version and "0b77e12952ad39077d80d8bd6b66d601f225c321" in version,
          "Lean toolchain mismatch")
    audit = package[VERIFY + "audit.log"]
    check(git("show", f"{EVIDENCE}:{UNIT}/{VERIFY}Audit.lean") == package[VERIFY + "Audit.lean"],
          "Unexpected change to the audit")
    for key in ["one.json", "two.json"]:
        check(git("show", f"{EVIDENCE}:{UNIT}/{VERIFY}{key}") == package[VERIFY + key], key)
    saved = package[VERIFY + "build.log.json.gz"]
    logs = json.loads(gzip.decompress(saved))
    check(sorted(logs) == sorted(built), "Archived rebuild logs differ from successful module set")
    for label, lines in logs.items():
        check(lines.encode() == (record / (label + ".log")).read_bytes(), label)
    shorten = lambda rows: [m.removeprefix(BASE + ".") for m in rows]
    return {
        "proof_commit": PROOF, "proof_tree": TREE, "evidence_commit": EVIDENCE,
        "toolchain": version, "challenge_sha256": digest(challenge.read_bytes()),
        "original_build_audit": audit_entries(package[VERIFY + "Audit.lean"], audit),
        "module_index": verify_index(package, files, built),
        "replay": {
            "matching_local_sources": len(files),
            "successful_individual_module_logs": len(built),
            "archived_individual_builds_gzip_sha256": digest(saved),
            "modules_without_individual_success_log": shorten(sorted(set(files) - set(built))),
            "local_proof_oleans_observed": len(products),
            "modules_without_olean": shorten(sorted(set(files) - set(products))),
            "additional_project_wide_build_recorded": (record / "build.log").is_file() and
                "Build completed successfully" in (record / "build.log").read_text(),
        }
    }, config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path, help="directory with project/ and record/")
    parser.add_argument("--inputs-only", action="store_true", help="do not inspect a comparator report")
    parser.add_argument("--report", type=Path, help="use a preserved full Comparator report")
    args = parser.parse_args()
    with redirect_stdout(sys.stderr):
        package = assemble()
    facts, expected = inspect(args.replay, package)
    if not args.inputs_only:
        report = args.report or args.replay / "record/two.report.json"
        check(report.is_file() and report.stat().st_size > 0, "No complete two-loop report yet")
        raw = report.read_bytes()
        if report.suffix == ".gz":
            raw = gzip.decompress(raw)
        fixed = package[VERIFY + "two.report.json.gz"]
        check(raw == gzip.decompress(fixed), "Live and archived reports differ")
        checked = comparator(raw, expected)
        check(checked["new_local_modules_built_by_comparator"] ==
              facts["replay"]["modules_without_individual_success_log"],
              "Not all missing local modules were built by Comparator")
        check(not facts["replay"]["modules_without_olean"], "Missing local proof product")
        checked["gzip_sha256"] = digest(fixed)
        facts["two_loop_comparator"] = checked
        for tag, source, log, count in [
            ("target_audit", "Target.lean", "target.log", 4),
            ("one_loop_and_scalar_audit", "ScalarAudit.lean", "scalar.log", 9),
        ]:
            facts[tag] = audit_entries(package[VERIFY + source], package[VERIFY + log], count)
    print(json.dumps(facts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
