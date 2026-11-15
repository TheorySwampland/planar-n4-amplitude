"""All-NLL highest-length real-line BFKL symbols from the proved LLA series.

The marked harmonic-sum argument gives a closed operator, not a loop fit.
The two fixed-order anchors below check normalization only.
"""

from collections import defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial
from pathlib import Path
import argparse
import json


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("bfkl_lla", HERE / "bfkl-lla-symbol-generator.py")
LLA = module_from_spec(SPEC)
SPEC.loader.exec_module(LLA)
add_into, clean = LLA.add_into, LLA.clean


def concatenate(left, right):
    result = defaultdict(Fraction)
    for first, a in left.items():
        for second, b in right.items():
            result[first + second] += a * b
    return clean(result)


def riccati_series(degree):
    """Ordinary coefficients of Q'=(Q Q-X X)/2, Q(0)=X+2Z."""
    q = [{(0,): Fraction(1), (1,): Fraction(2)}]
    for n in range(1, degree + 1):
        result = defaultdict(Fraction)
        for i in range(n):
            add_into(result, concatenate(q[i], q[n - 1 - i]), Fraction(1, 2 * n))
        if n == 1:
            result[(0, 0)] -= Fraction(1, 2)
        q.append(clean(result))
    return q


def nll_generator(degree):
    """Return ordinary coefficients of C(P), and pre-completion P and J."""
    q = riccati_series(degree + 2)
    physical, holomorphic, energy = [], [], []
    for k in range(degree + 1):
        j = defaultdict(Fraction)
        for i in range(k + 1):
            for first, a in q[i].items():
                for second, b in q[k - i].items():
                    factor = a * b / 8
                    j[(0,) + first + (0,) + second] += factor
                    j[first + (0,) + second + (0,)] += factor
                    j[first + (0, 0) + second] -= 2 * factor
        energy.append(clean(j))
        p = defaultdict(Fraction)
        add_into(p, q[k + 2], Fraction(-(k + 1) * (k + 2), 2))
        add_into(p, q[k], Fraction(-3, 8), prefix=(0, 0))
        add_into(p, q[k], Fraction(3, 4), prefix=(0,), suffix=(0,))
        add_into(p, q[k], Fraction(-3, 8), suffix=(0, 0))
        if k:
            add_into(p, energy[k - 1])
        p = clean(p)
        assert all(len(word) == k + 3 for word in p)
        holomorphic.append(p)
        completed = defaultdict(Fraction)
        for word, value in p.items():
            add_into(completed, LLA.end_peel(word), value)
        physical.append(LLA.physical_substitution(clean(completed)))
    return physical, holomorphic, energy


def serialize(tensor):
    return [[list(word), str(value)] for word, value in sorted(tensor.items())]


def check_anchor(tensors):
    # rev S_3 I[Phi1] = 8 S_3(Li3(u)+Li3(1-u)).
    two_loop = {(1, 0, 0): Fraction(-8), (0, 1, 1): Fraction(-8)}
    assert tensors[0] == two_loop, (tensors[0], two_loop)
    if len(tensors) > 1:
        # Independent FF3 first-power log(v) tensor supplied by root.
        ff3 = {
            "UUBB": -24, "UBUU": -8, "UBUB": -20, "UBBU": -20,
            "UBBB": -24, "BUUU": -24, "BUUB": -20, "BUBU": -20,
            "BUBB": -8, "BBUU": -24,
        }
        expected = {
            tuple(0 if letter == "U" else 1 for letter in word): Fraction(value, 2)
            for word, value in ff3.items()
        }
        assert tensors[1] == expected, (tensors[1], expected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=4)
    args = parser.parse_args()
    assert args.degree >= 0
    physical, holomorphic, energy = nll_generator(args.degree)
    check_anchor(physical)
    record = {
        "scope": "All-order maximal-length NLL BFKL generator; no full duality claim",
        "source": "https://arxiv.org/html/1512.04963v1#S2 and #S3",
        "normalization": "[t^k] C(P)=rev S_(k+3) I[Phi1 E^k+k E1 E^(k-1)]/k!",
        "energy_variable": "log v (not log(1-hat v))",
        "physical_letter": ["u", "1-u"],
        "P": "-Q''/2-3[X,[X,Q]]/8+t*(XQXQ+QXQX-2QX^2Q)/8",
        "Q": "Q'=(Q^2-X^2)/2; Q(0)=X+2Z",
        "substitution": {"X": "[1-u]-[u]", "Z": "[u]"},
        "zero_mode": "Inherited DDP half residue; NLL primitive at n=0 is period-valued only",
        "anchor": {"two_loop": "passed", "independent_three_loop_FF_jet": "passed"},
        "coefficient": {
            k: {
                "weight": k + 3,
                "words": len(tensor),
                "symbol": serialize(tensor),
                "moment_symbol": serialize({word: factorial(k) * value for word, value in tensor.items()}),
                "holomorphic_symbol": serialize(holomorphic[k]),
                "energy_symbol": serialize(energy[k]),
            }
            for k, tensor in enumerate(physical)
        },
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({k: len(tensor) for k, tensor in enumerate(physical)})


if __name__ == "__main__":
    main()
