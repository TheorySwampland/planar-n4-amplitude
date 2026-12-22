"""Validate fixed Git objects, then optionally stage a self-contained Lean source package.

No network operation or Lean build is performed. By default nothing is written.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
UNIT = "research/six-point-monotonicity-lean"
PREFIX = "../../" + UNIT + "/"
PROOF = "64544727dc22dbb39bee0905a28f69e04e2a22bc"
TOOLS = "7521fcb3cc2d1e1267e2473b31ea569133d281d2"
EVIDENCE = "8e54204359186c424ff05c1df4b54a7cea80c374"
PINNED = f"https://github.com/TheorySwampland/planar-n4-amplitude/blob/{PROOF}/{UNIT}/"
TREE = "8b8d2a9e292e9fad34623bdbd46e405dbd6fdf27"
BASE = "ResearchAtlas.Atlas0038SixPointCompleteMonotonicity"
VERIFY = "work/verification/"
LIB = "output/ResearchAtlas/"
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
TARGETS = {"one": "OneLoop", "two": "TwoLoop"}
TARGET_SHA = {
    "OneLoop": "1b5b5579efa063ba910b30edd3043dc5b029c07773fc044e63f39c706b3abfb7",
    "TwoLoop": "3641081f66e143c757f3bab18196a4b8516668eb2a9f4d152204bce04bf96997",
}


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", REPO, *args])


def archive(revision, paths):
    data = git("archive", "--format=tar", revision, "--", *(UNIT + "/" + p for p in paths))
    result = {}
    with tarfile.open(fileobj=io.BytesIO(data)) as stream:
        for member in stream:
            if member.isdir():
                continue
            check(member.isfile(), f"Unexpected archive entry {member.name}")
            rel = Path(member.name).relative_to(UNIT)
            check(".." not in rel.parts, member.name)
            result[rel.as_posix()] = stream.extractfile(member).read()
    return result


def check_sources(files):
    sources = {path: data.decode() for path, data in files.items() if path.startswith(LIB)}
    check(len(sources) == 48, "Expected all 48 fixed Lean files")
    deps = {}
    for path, text in sources.items():
        check(path.endswith(".lean"), path)
        check(not re.search(r"\b(?:sorry|sorryAx|admit|axiom|native_decide|unsafe|implemented_by)\b"
                            r"|^.*import\b.*\.Challenge\b", text, re.M), f"Review {path}")
        module = path[len("output/"):-len(".lean")].replace("/", ".")
        deps[module] = set(re.findall(r"^(?:public )?import (ResearchAtlas\.[\w.]+)", text, re.M))

    def closure(entry):
        result, pending = set(), [entry]
        while pending:
            module = pending.pop()
            if module not in result:
                check(module in deps, f"Missing dependency {module}")
                result.add(module)
                pending.extend(deps[module])
        return result

    used = set()
    for run, loop in TARGETS.items():
        scope = BASE + "." + loop
        used_here = closure(scope + ".Solution")
        used.update(used_here)
        if run == "two":
            check(not any(".OneLoop." in m for m in used_here), "One-loop theorem imported")
        name = run + "_loop_complete_monotonicity"
        source = files["input/" + loop + ".lean"]
        check(digest(source) == TARGET_SHA[loop], "Changed original statement")
        config = json.loads(files[VERIFY + run + ".json"])
        check(config["challenge_module"] == scope + ".Challenge" and
              config["solution_module"] == scope + ".Solution" and
              config["theorem_names"] == [scope + "." + name] and
              config["definition_names"] == [] and set(config["permitted_axioms"]) == AXIOMS,
              f"Unexpected {run} configuration")
        print(f"{loop}  {len(used_here)} local modules  {name}")
    check(used == set(deps), "Unexpected module outside both closures")

    links = dict(re.findall(r"^\[([^\]]+)\]: (output/ResearchAtlas/.+?#L\d+)$",
                            files["source-map.md"].decode(), re.M))
    mapped = set()
    for key, target in links.items():
        path, number = target.rsplit("#L", 1)
        mapped.add(path)
        line = sources[path].splitlines()[int(number) - 1]
        decl = re.match(r"(?:(?:noncomputable|private|protected) )?(?:theorem|lemma|def|abbrev|structure) (\S+)", line)
        check(decl and key.endswith("-" + decl.group(1).replace(".", "-")), f"Stale anchor {key}")
    check(len(links) == 120 and mapped == set(sources), "Incomplete source map")
    print(f"{len(links)} declaration anchors verified across {len(mapped)} files")


def assemble():
    for rev in [PROOF, TOOLS, EVIDENCE]:
        tree = git("rev-parse", f"{rev}:{UNIT}/output/ResearchAtlas").decode().strip()
        check(tree == TREE, f"Unexpected proof tree at {rev}")
    files = archive(PROOF, ["output", "input/OneLoop.lean", "input/TwoLoop.lean"])
    tools = archive(TOOLS, ["output/vendor/dependency", VERIFY + "Audit.lean",
                            VERIFY + "one.json", VERIFY + "two.json", VERIFY + "replay.py",
                            VERIFY + "size.py", VERIFY + "audit.log", VERIFY + "input.sha256"])
    check(files.keys().isdisjoint(tools), "The tooling layer would replace a proof input")
    files.update(tools)
    names = ["ScalarAudit.lean", "scalar.log", "Target.lean", "target.log",
             "module.tsv", "version.log", "run.log", "build.log.json.gz",
             "two.report.json.gz", "two.summary.json", "evidence.py"]
    logs = archive(EVIDENCE, [VERIFY + name for name in names])
    check(files.keys().isdisjoint(logs) and len(logs) == len(names), "Unexpected evidence inventory")
    files.update(logs)
    check(files[VERIFY + "Target.lean"] == git("show", f"{PROOF}:{UNIT}/{VERIFY}Audit.lean"),
          "The targeted checks differ from the original audit script")
    summary = json.loads(files[VERIFY + "two.summary.json"])
    raw = gzip.decompress(files[VERIFY + "two.report.json.gz"])
    check(digest(raw) == summary["uncompressed_sha256"] ==
          "28c68faf4f7539fa01344843c47cb1600c0eb637aa8190f4db2b0fe728258d07",
          "Unexpected Comparator report")
    check(summary["proof_commit"] == PROOF and summary["exit_code"] == 0 and
          summary["judgement"] == "accepted" and summary["sandboxed"] is False,
          "Unexpected verdict or verification context")
    # The replay validates ten code and lock inputs. Exclude private narrative sources.
    selected = []
    for row in files[VERIFY + "input.sha256"].decode().splitlines():
        expected, path = row.split("  ", 1)
        if path.endswith(".md"):
            continue
        key = path[3:] if path.startswith("../") else "output/" + path
        check(digest(files[key]) == expected, "Input mismatch " + path)
        selected.append(row)
    check(len(selected) == 10, "Unexpected input selection")
    files[VERIFY + "input.sha256"] = ("\n".join(selected) + "\n").encode()
    licenses = json.loads(files["output/vendor/dependency/manifest.json"])
    packages = json.loads(files["output/lake-manifest.json"])["packages"]
    pins = {p["name"]: p["rev"] for p in packages}
    check(len(pins) == 9 and len(licenses) == 10, "Check dependency inventory")
    for row in licenses:
        check(digest(files["output/vendor/dependency/" + row["file"]]) == row["sha256"],
              "Dependency license mismatch")
        if row["package"] in pins:
            check(row["revision"] == pins.pop(row["package"]), "Dependency revision mismatch")
    check(not pins, "Unrecorded dependencies")
    for name in ["source-map.md", "reproduction.md"]:
        text = (HERE / name).read_text().replace("(" + PREFIX + ")", "(./)")
        files[name] = text.replace(PREFIX, "").replace(PINNED, "").encode()
    files["README.md"] = (
        "# The two-loop six-point MHV coefficient\n\n"
        "See the [bilingual proof map](source-map.md) and [reproduction guide](reproduction.md). "
        "The Lean project is in [output](output/). Its proof library imports neither challenge. "
        "The separate inputs preserve the original statements for comparison.\n\n"
        "见[论文与 Lean 对照](source-map.md)及[复现说明](reproduction.md)。"
        "两个原始声明单独置于 input，证明库不导入它们。"
        "各项改编的出处与许可证见 [vendor](output/vendor/)。\n"
    ).encode()
    check_sources(files)
    check(digest(files[VERIFY + "audit.log"]) ==
          "46e8b1ffae1707cb6908dbc76fd1c9ca5fb899ab927dc14ae38f605c4e934e29",
          "Expanded audit digest mismatch")
    for name in ["README.md", "source-map.md", "reproduction.md"]:
        for link in re.findall(r"\]\(([^)]*)\)", files[name].decode()):
            if link.startswith("https://"):
                continue
            file = link.split("#", 1)[0]
            check(file == "./" or file in files or
                  (file.endswith("/") and any(p.startswith(file) for p in files)),
                  f"Unresolved package link {link!r} in {name}")
    for name, data in files.items():
        if name.endswith(".gz"):
            data = gzip.decompress(data)
        check(not re.search(rb"/Users/|/home/|\.codex\d*|hc send|file:/{2,}", data),
              f"Non-portable path or local detail in {name}")
    files["SHA256SUMS"] = "".join(f"{digest(files[k])}  {k}\n" for k in sorted(files)).encode()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="create or verify output/lean")
    parser.add_argument("--test-copy", action="store_true", help="use tmp/lean for a local dry run")
    args = parser.parse_args()
    files = assemble()
    print(f"Package  {len(files)} files  SHA256SUMS digest {digest(files['SHA256SUMS'])}")
    if args.prepare or args.test_copy:
        dest = HERE / ("tmp/lean" if args.test_copy else "output/lean")
        check(dest.resolve() == dest, "Unexpected symlink in package location")
        if not dest.exists():
            dest.mkdir(parents=True)
            for name, data in files.items():
                path = dest / name
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as out:
                    out.write(data)
        check(all(not p.is_symlink() for p in dest.rglob("*")), "Unexpected symlink in package")
        check({p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()} == set(files),
              "Unexpected file set in existing package")
        for name, data in files.items():
            check((dest / name).read_bytes() == data, f"Different staged file {name}")
        print(f"Verified {dest.relative_to(HERE)}")


if __name__ == "__main__":
    main()
