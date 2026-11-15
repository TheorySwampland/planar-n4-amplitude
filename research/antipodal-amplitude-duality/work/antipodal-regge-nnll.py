# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent FF3 constant-log first jet versus the NNLL BFKL generator."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import hashlib
import importlib.util
import json

import sympy as sp


def main():
    here = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location(
        "nnll", here / "bfkl-nnll-symbol-generator.py")
    nnll = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nnll)
    predicted = nnll.generator(0)[0][0]
    target_path = here / "three-loop-target.json"
    target = json.loads(target_path.read_text())
    u = sp.symbols("u")
    normal = {0: 0, 1: 2, 2: 1, 3: 1, 5: 0}
    kernel = {2: -1/(1-u), 4: -1, 5: 1/u}
    jet = defaultdict(lambda: sp.Integer(0))
    for word, value in target["remainder_three_loop_primitive"]:
        if word[-1] in kernel and all(i in normal for i in word[:-1]):
            jet[tuple(normal[i] for i in word[:-1])] += (
                sp.Rational(value)*kernel[word[-1]])
    coefficient = {
        word: Fraction(sp.factor(value*u*(1-u)))
        for word, value in jet.items() if 2 not in word and sp.factor(value)
    }
    expected = {word: 2*value for word, value in predicted.items()}
    assert coefficient == expected, (coefficient, expected)
    record = {
        "scope": "Independent three-loop maximal-length NNLL first-power anchor",
        "source": target["source"],
        "input_sha256": hashlib.sha256(target_path.read_bytes()).hexdigest(),
        "scaling": "u(1-u) times the ordinary v(log v)^0 coefficient",
        "normalization": "scaled FF3 NNLL = 2 C(W_NNLL(0))",
        "alphabet": ["u", "1-u"],
        "weight": 5,
        "word_count": len(coefficient),
        "scaled_symbol": [[list(w), str(c)] for w, c in sorted(coefficient.items())],
        "exact_match": True,
        "qualification": "The BFKL generator uses no FF data. This finite anchor does not prove all-NNLL physical sewing.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"weight": 5, "word_count": len(coefficient), "exact_match": True})


if __name__ == "__main__":
    main()
