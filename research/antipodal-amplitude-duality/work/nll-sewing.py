"""Exact NLL sewing algebra and the scalar impact insertion.

The all-order algebra is proved in the note.  This finite certificate checks
the normalizations; it does not assert the remaining contour theorem.
"""

from collections import defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

import sympy as s


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("nll", HERE / "bfkl-nll-symbol-generator.py")
NLL = module_from_spec(SPEC)
SPEC.loader.exec_module(NLL)
cat = NLL.concatenate


def add(*terms):
    result = defaultdict(F)
    for coefficient, tensor in terms:
        for word, value in tensor.items():
            result[word] += coefficient * value
    return {word: value for word, value in result.items() if value}


def power(n):
    return {(0,) * n: F(1)}


def derive(tensor):
    """E_X is the concatenation derivation X->XX, Z->ZX."""
    result = defaultdict(F)
    for word, value in tensor.items():
        for i in range(len(word)):
            result[word[:i+1] + (0,) + word[i+1:]] += value
    return dict(result)


def shuffle_x(tensor):
    return add((1, derive(tensor)), (1, cat(power(1), tensor)))


def serialize(tensor):
    return [[list(word), str(value)] for word, value in sorted(tensor.items())]


def main():
    degree = 5
    q = NLL.riccati_series(degree + 2)
    _, p, energy = NLL.nll_generator(degree)
    universal, records = [], []
    for k in range(degree + 1):
        left, right = cat(power(1), q[k]), cat(q[k], power(1))
        sigma = add((1, cat(power(2), q[k])),
                    (1, cat(power(1), cat(q[k], power(1)))),
                    (1, cat(q[k], power(2))))
        direct = add((-F(1, 2), sigma),
                     (F(1, 4), shuffle_x(add((1, left), (1, right)))))
        residual = add((1, derive(q[k])), (-1, right))
        assert direct == add((F(1, 4), cat(power(1), residual)),
                             (F(1, 4), cat(residual, power(1))))
        expected_r = {}
        qxq = {}
        qx2q = {}
        if k:
            qxq = add(*[(1, cat(q[i], cat(power(1), q[k-1-i])))
                       for i in range(k)])
            qx2q = add(*[(1, cat(q[i], cat(power(2), q[k-1-i])))
                        for i in range(k)])
            expected_r = add((F(1, 2), qxq),
                             (-F(1, 2), power(3)) if k == 1 else (0, {}))
        assert residual == expected_r
        energy_only = add((-F(1, 4), qx2q),
                          (F(1, 4), power(4)) if k == 1 else (0, {}))
        assert add((1, direct), (1, energy_only)) == (energy[k-1] if k else {})
        impact = add((-F(3, 8), cat(power(2), q[k])),
                     (F(3, 4), cat(power(1), cat(q[k], power(1)))),
                     (-F(3, 8), cat(q[k], power(2))))
        complete = add((-F((k+1)*(k+2), 2), q[k+2]),
                       (1, impact), (1, direct), (1, energy_only))
        assert complete == p[k]
        universal.append(serialize(direct))
        records.append({"ordinary_t_order": k, "word_count": len(complete),
                        "R_identity": True, "NLL_generator_identity": True})

    a, x = s.symbols("a x", positive=True)
    rphi = -4*a*(x-x*x/2)/((a+x)*(1+a*x))
    residue_a = -2*a*a*(a+2)/(a*a-1)
    residue_inverse = 2*(2*a+1)/(a*(a*a-1))
    assert s.factor(rphi-2-residue_a/(x+a)-residue_inverse/(x+1/a)) == 0
    assert s.factor(residue_a+residue_inverse+2*(a+1)**2/a) == 0

    result = {
        "status": "exact algebra passed; all-NLL physical contour transport remains open",
        "alphabet": ["X=[(1-u)/u]", "Z=[u]"],
        "R": "E_X Q-Q X=t*(Q X Q-X^3)/2",
        "universal_insertion": "t*(X Q X Q+Q X Q X-2 X^4)/8",
        "energy_insertion": "-t*(Q X^2 Q-X^4)/4",
        "scalar_impact_insertion": "-3*[X,[X,Q]]/8",
        "density_energy_square": "-Q''/2",
        "scalar_kernel_residue_sum": "-2*(a+1)^2/a=-2/(u*(1-u))",
        "zeroth_impact": "u*(1-u)*S_3(extra_scalar)=-3*C([X,[X,S]])/8",
        "coefficient_check": records,
        "universal_coefficient": universal,
        "physical_claim": "The k=0 scalar impact integral is proved. Generic-t algebra identifies the needed NLL primitive; its physical endpoint/pinch cancellation is not proved here.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status": result["status"], "order": degree, "scalar_residue": True}))


if __name__ == "__main__":
    main()
