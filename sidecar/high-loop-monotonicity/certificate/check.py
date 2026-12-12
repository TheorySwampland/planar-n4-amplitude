"""Offline checks of retained evidence. No density evaluation, Arb or C++ replay."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import hashlib
import json
import subprocess
import sys
from simplex import coverage, source, triangle

ROOT = Path(__file__).resolve().parent
FACE = ROOT / "work" / "four-loop-face"


def load(p):
    return json.loads(p.read_bytes())


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def trees(stem, ndim):
    folder = ROOT / "fifth"
    lines = iter((folder/(stem+".tree")).read_text().splitlines())
    reports = iter((folder/(stem+".txt")).read_text().splitlines())
    nodes = leaves = depth = steps = 0
    diagnostic = []
    for perm in permutations("0123"[:ndim+1]):
        name, n = next(lines).split()
        assert name == "".join(perm)
        code = ""
        while len(code) < int(n):
            code += next(lines)
        assert len(code) == int(n)
        # A pair (mask, depth) denotes one still unvisited dyadic box.
        # When entering the upper half, the split axis no longer meets zero.
        masks = [0]*(1 << ndim)
        stack = [((1 << ndim)-1, 0)]
        maximum = 0
        for char in code:
            assert stack and char in "0123"[:ndim+1]
            mask, level = stack.pop()
            maximum = max(maximum, level)
            if char == "0":
                masks[mask] += 1
            else:
                axis = int(char)-1
                stack.append((mask & ~(1 << axis), level+1))
                stack.append((mask, level+1))
        assert not stack and 2*sum(masks)-1 == int(n) and maximum <= 47
        fields = next(reports).split()
        assert fields[:6] == [name, "ok", str(sum(masks)), "depth", str(maximum), "steps"]
        assert fields[7:-4] == ["mask"] + list(map(str, masks))
        assert fields[-4] == "ratio" and fields[-2] == "return"
        diagnostic.append((Q(fields[-3]), name))
        nodes += int(n)
        leaves += sum(masks)
        depth = max(depth, maximum)
        steps += int(fields[6])
    assert not list(lines) and not list(reports)
    totals = nodes, leaves, depth, steps
    assert totals == ((2432, 1219, 27, 1893) if ndim == 2 else (96924, 48474, 42, 81207))
    peak, where = max(diagnostic)
    assert where == ("021" if ndim == 2 else "0132")
    print("five-loop", stem, "tree (nodes, leaves, depth, steps):", totals,
          "largest logged ratio", where, float(peak))


def four_summary():
    reports = (ROOT/"bulk/verification.txt").read_text().splitlines()
    nodes = leaves = depth = steps = 0
    assert len(reports) == 24
    for perm, row in zip(permutations("0123"), reports):
        record = row.split()
        assert record[:3] == ["".join(perm), "ok", "calls"]
        assert record[4:9:2] == ["depth", "steps", "leaves"]
        counts = list(map(int, record[9:]))
        assert len(counts) == 8 and min(counts) >= 0
        assert 2*sum(counts)-1 == int(record[3])
        nodes += int(record[3])
        leaves += sum(counts)
        depth = max(depth, int(record[5]))
        steps += int(record[7])
    assert (nodes, leaves, depth, steps) == (58972, 29498, 25, 53144)
    print("four-loop bulk totals only (no tree):", nodes, leaves, depth, steps)


def boundary():
    # This checks the signs of stored scalar intervals, not their derivation.
    line = source("four-loop-line/certificate.json")
    assert [i for i, lo, hi in line["enclosure"]] == list(range(1, 256))
    for i, lo, hi in line["enclosure"]:
        assert int(lo) <= int(hi)
        assert (int(hi) < 0 if 2 <= i <= 8 else int(lo) > 0)
    first = load(FACE/"first-normal-certificate.json")
    second = load(FACE/"normal-family-certificate.json")
    assert [row["degree"] for row in first["finite_initial"]] == list(range(12))
    assert all(Q(row["lower_bound"]) > 0 for row in first["finite_initial"])
    assert [i for i, lo, hi in second["enclosure"]] == list(range(1, 1536))
    assert all(0 < int(lo) <= int(hi) for i, lo, hi in second["enclosure"])
    bulk = load(FACE/"principal-residual-bulk-64.json")
    shift = bulk["shifted_polynomial_coefficient"]
    assert bulk["success"] and len(shift) == 24 and min(Q(z["lower"]) for z in shift) > 0
    assert Q(bulk["harmonic_threshold"]) == Q(81, 16)
    band = load(FACE/"principal-band.json")["band"]
    domain = (FACE/"core-domain.txt").read_text().splitlines()
    assert int(domain[0]) == 89 and len(domain) == 91
    harm = [Q(0)]
    for i in range(1, 2436):
        harm.append(harm[-1]+Q(1, i))
    assert harm[88] < Q(81, 16) <= harm[89]
    count = cells = 0
    for j, line in enumerate(domain[1:]):
        a, stop, width = map(int, line.split())
        assert a == j and (width == stop if j >= 3 else (stop == 0 and width == 2436))
        cells += width
        if j < 3:
            continue
        [b] = [b for b in band if b["normal_index_band"][0] <= j <= b["normal_index_band"][1]]
        assert b["residual_minimum_index"] <= j and stop >= 8
        assert harm[stop-2] < Q(b["harmonic_threshold"]) <= harm[stop-1]
        assert all(Q(s["lower"]) > 0 for s in b["shifted_coefficient"])
        count += stop-j
    assert (count, cells) == (41391, 52701)
    e = FACE/"certificate-engine"
    inputs = load(e/"manifest.json")
    assert digest(e/"data.txt") == inputs["data_sha256"]
    assert inputs["state_count"] == 429 and inputs["sparse_term_count"] == 18747
    for rel, key in [("principal-band.json", "principal_band"), ("core-domain.txt", "domain"),
                     ("principal-residual-bulk-64.json", "bulk"),
                     ("certificate-engine-principal-core.json", "count_record"),
                     ("certificate-engine/data.txt", "prepared_data"),
                     ("certificate-engine/manifest.json", "prepared_manifest")]:
        assert digest(FACE/rel) == load(e/"check-domain.json")["hash_binding"][key]
    c = load(e/"certificate.json")
    assert c["positive"] == c["checked"] == count and c["cells"] == cells
    assert c["negative"] == c["uncertain"] == 0 and c["precision_bits"] == 128
    assert c["reference_33_overlap"] and c["minimum_relative_accuracy_bits"] >= 107
    coverage()
    print("stored line/normal intervals, harmonic cutoffs and finite domain agree")


def final_tests():
    args = [sys.executable, "-B", str(ROOT/"fifth/harmonic.py")]
    assert subprocess.check_output(args) == (ROOT/"fifth/harmonic.json").read_bytes()
    five = load(ROOT/"fifth/harmonic.json")
    A, B = five["line"], [0]+five["first"]
    assert min((5*A[j]+2*B[j],j) for j in range(2,42)) == (6392,5)
    assert min((5*A[j]+2*B[j]-Q(14000,j),j) for j in range(2,42)) == (3592,5)
    print("five-loop harmonic calculation agrees with stored line.json as input")
    values = [
        (0, 0, 0, [-1212525,233574,-5101,-15941,-13977,-10277,-6596,-3271,-337]),
        (1, 0, 1, [366772,184101,145767,125826,112854,103474,96250,90449]),
        (2, 0, 2, [67624,49829,41842,37050,33755,31304,29383]),
        (1, 1, 1, [240681,136011,108236,92804,82512,74993,69181,64512])]
    tab = {(n,j,k): v for j,k,start,row in values for n,v in enumerate(row, start)}
    assert min(tab[n,1,0]+9*tab[n,0,0] for n in range(2,9)) == 33
    for t in (Q(5,3), Q(2)):
        triangle(tab,t)
    print("four-loop polynomial verified from the printed table; simplex.py derives it")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    four_summary()
    trees("face", 2)
    trees("bulk", 3)
    boundary()
    final_tests()
    print("Structural and rational checks only. No interval kernel or Arb evaluation.")
