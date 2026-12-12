"""Compare both edge and first normal expressions with the same radial recursion.

Run after physical.py --extract, with gmpy2 installed. No numerical evaluation.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "fifth"))
from line import compute
from physical import polynomial


def table(rel):
    return json.loads((ROOT / rel).read_bytes())


def split(rows, p):
    return {(p, word, period): q for word, c in rows.items()
            for period, q in polynomial(c).items()}


def check_four():
    pure = table("work/four-loop-line/hpl.json")["HPL"]
    first = table("work/four-loop-face/first-normal.json")
    c, d = compute(4)
    assert c == split(pure, 0)
    assert d == split(first["constant"], 0) | split(first["linear"], 1)
    print("four-loop edge and first normal:", len(c), len(d), "monomials")


def check_five():
    c, d = compute(5)
    assert all(not p and (not w or w.endswith("1")) for p, w, _ in c)
    assert all((p or w) and (not w or w.endswith("1")) for p, w, _ in d)
    data = [[[p, w, z, str(x)] for (p, w, z), x in sorted(y.items())] for y in (c, d)]
    blob = (json.dumps(data, separators=(",", ":")) + "\n").encode()
    assert (ROOT / "fifth" / "line.json").read_bytes() == blob
    print("five-loop edge and first normal:", len(c), len(d), "monomials")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    check_four()
    check_five()
