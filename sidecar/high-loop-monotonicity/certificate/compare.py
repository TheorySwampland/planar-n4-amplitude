"""Compare rebuilt proof data with an untouched copy of the review evidence.

This checks equality of data, not authorship of a computation or validity of an
interval inclusion. Run FROM the reference copy with the rebuilt directory as
argument. Timing and historical serialization fields are excluded from JSON
comparisons. Expected digests for regenerated input tables are fixed below.
"""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXED = {
    "work/four-loop-scan/system-exact.json": "29665b63776adb07cd20d7250151227ca91d9698e21e42f1a0c3a6d92274ceb6",
    "work/five-loop-scan/system-exact.json": "a13c8015ec7ab65995295f49ade3006fb06828974b2d4dffecbad26740c1f0e3",
    "work/four-loop-scan/system.json": "b30385bc258d74c8a6905b18e88e39df53641208d0caf3668a006e55d083b91d",
    "fifth/face.json": "16840b3eb5a7dbd8cdffdcf57082594455493fd1356b04dcbacb463c15fee5b9",
    "fifth/bulk.json": "ac7f58c45ee9941f41da705257c20734081ad3629b8dee747363b4e8dab0df83",
    "fifth/face.dat": "d2865d620d42594b2e9b4103d9737dd1295a8619b0bbdaa97923c1cdae7b39a1",
    "fifth/bulk.dat": "2feef74f76328e9a4732fed6f8c784f828cd290ab2586cd7e4bafe2aaf69ea54",
}


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fields(path):
    d = json.loads(path.read_bytes())
    d.pop("source_sha256", None)
    d.pop("seconds", None)
    for row in d.get("weight_stat", []):
        row.pop("seconds", None)
    return d


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("rebuild",type=Path,help="rebuilt certificate directory")
    opts = cli.parse_args()
    root = opts.rebuild.resolve()
    if root == HERE:
        raise ValueError("Please compare separate directories.")
    for name,expected in FIXED.items():
        if digest(root/name) != expected:
            raise ValueError("Fixed public-input reconstruction failed at "+name)
    print("portable exact systems, projected differential, five-loop reductions and binary tables match")
    for name in ("bulk/system.txt", "bulk/log.txt", "fifth/line.json", "fifth/cols.json",
                 "fifth/harmonic.json", "work/four-loop-face/core-domain.txt",
                 "work/four-loop-face/certificate-engine/data.txt"):
        if digest(HERE/name) != digest(root/name):
            raise ValueError("Changed fixed data at "+name)
    print("cut, line and finite-domain data agree")
    count = 0
    for ref in sorted((HERE/"work").glob("four-loop-*/*.json")):
        if ref.name == "certificate-engine-principal-core.json":
            # Time and historical source bindings can change. The exact domain
            # is compared above and check-domain.py re-derives its coverage.
            continue
        other = root/ref.relative_to(HERE)
        if fields(ref) != fields(other):
            raise ValueError("Changed mathematical fields at "+str(ref.relative_to(HERE)))
        count += 1
    print(count,"boundary JSON documents agree after omitting timing and source-hash fields")
    print("Equality alone cannot establish that unchanged files were regenerated.")


if __name__ == "__main__":
    main()
