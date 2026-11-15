# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Extract independent FF NLL anchors and compare with the analytic generator."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import hashlib
import importlib.util
import json

import sympy as sp

HERE = Path(__file__).resolve().parent


def serial(tensor):
    return [[list(w), str(c)] for w, c in sorted(tensor.items())]


def main():
    spec = importlib.util.spec_from_file_location(
        "nll", HERE / "bfkl-nll-symbol-generator.py")
    nll = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nll)
    predicted, _, _ = nll.nll_generator(1)
    u = sp.symbols("u")
    two_path = HERE / "physical-collinear-symbol-jet.json"
    two = json.loads(two_path.read_text())
    two_anchor = {
        tuple(w): Fraction(sp.factor(sp.sympify(c)*u*(1-u)))
        for w, c in two["first_v_length_three_symbol"]["form_factor"]
        if 2 not in w
    }
    assert two_anchor == predicted[0]

    three_path = HERE / "three-loop-target.json"
    three = json.loads(three_path.read_text())
    normal = {0: 0, 1: 2, 2: 1, 3: 1, 5: 0}
    kernel = {2: -1/(1-u), 4: -1, 5: 1/u}
    jet = defaultdict(lambda: sp.Integer(0))
    for word, value in three["remainder_three_loop_primitive"]:
        if word[-1] in kernel and all(i in normal for i in word[:-1]):
            jet[tuple(normal[i] for i in word[:-1])] += (
                sp.Rational(value)*kernel[word[-1]])
    scaled = {w: sp.factor(c*u*(1-u)) for w, c in jet.items() if sp.factor(c)}
    assert all(c.is_Rational for c in scaled.values())
    three_anchor = {w[:-1]: Fraction(c) for w, c in scaled.items()
                    if w[-1] == 2 and 2 not in w[:-1]}
    assert three_anchor == {w: 2*c for w, c in predicted[1].items()}
    record = {
        "scope": "Independent two- and three-loop highest-length first-power NLL anchors",
        "input_sha256": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (two_path, three_path)
        },
        "source": three["source"],
        "alphabet": ["u", "1-u"],
        "jet_method": "Regular last-entry derivative; u(1-u) prefactor; trailing log(v) extraction",
        "prediction": "u(1-u) S_(k+3)[v log(v)^k] F3^(k+2)=2^k [t^k] C(P)",
        "two_loop": {
            "ordinary_log_power": 0, "word_count": len(two_anchor),
            "scaled_symbol": serial(two_anchor), "match": True,
        },
        "three_loop": {
            "ordinary_log_power": 1, "full_scaled_jet_word_count": len(scaled),
            "word_count": len(three_anchor),
            "scaled_symbol": serial(three_anchor), "match": True,
        },
        "qualification": "The analytic BFKL generator uses no FF coefficient in its recurrence. These anchors do not prove physical NLL FF sewing.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"two_loop_words": len(two_anchor), "three_loop_words": len(three_anchor),
           "both_exact_matches": True})


if __name__ == "__main__":
    main()
