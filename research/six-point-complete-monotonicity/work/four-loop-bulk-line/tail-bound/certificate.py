#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact analytic tail certificate for c_(1,1,n), with n>=100000.

Combines polynomial prefactors at t=1 before applying coefficientwise endpoint
bounds. A separate controlled shift error restores their actual t^p factors.
No amplitude Taylor coefficients or finite-core signs are evaluated.
"""

import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import sympy as sp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent.parent
sys.path.insert(0, str(WORK/"hpl-certificate"))
from common import ZBOUNDS, interval

N0 = 100000
H0 = sp.Integer(12)
h, hplus, x = sp.symbols("h hplus x")
z2, z3, z5 = sp.symbols("z2 z3 z5")


def certified_sign(expression):
    expression = sp.expand(expression)
    if expression == 0:
        return 0
    lower, upper = interval(expression)
    if lower > 0:
        return 1
    if upper < 0:
        return -1
    raise ArithmeticError(f"The available rational zeta bounds do not resolve {expression}.")


def endpoint_upper(weight):
    return {2: z2, 3: z3, 4: 2*z2**2/5, 5: z5, 6: 8*z2**3/35}[weight]


def harmonic_gate():
    scale = 10**40
    lower, snapshots = 0, {}
    for n in range(1, N0+2):
        lower += scale//n
        if n in (N0-1, N0+1):
            snapshots[n] = {"lower_numerator": str(lower), "upper_numerator": str(lower+n),
                            "denominator": str(scale)}
    assert int(snapshots[N0-1]["lower_numerator"]) > 12*scale
    assert int(snapshots[N0+1]["upper_numerator"]) < 13*scale
    return {"method": "Streamed floor sums with scale 10^40; no amplitude coefficients.",
            "snapshot": {str(n): data for n, data in snapshots.items()},
            "H_N0_minus_1_gt_12": True, "H_N0_plus_1_lt_13": True}


def main():
    source = BASE.parent/"hpl.json"
    raw = source.read_bytes()
    expression = json.loads(raw)["expression"]
    grouped = defaultdict(lambda: sp.S.Zero)
    for row in expression:
        assert row["power"] in (0, 1, 2)
        grouped[row["word"]] += sp.sympify(row["coefficient"])

    elementary = defaultdict(lambda: sp.S.Zero)
    replacements = []
    for word, coefficient in sorted(grouped.items()):
        coefficient = sp.expand(coefficient)
        if not word or coefficient == 0:
            continue
        assert set(word) <= {"0", "1"} and word[-1] == "1"
        sign = certified_sign(coefficient)
        leading_ones = len(word)-len(word.lstrip("1"))
        record = {"word": word, "coefficient_at_t1": str(coefficient), "sign": sign}
        if leading_ones == len(word):
            elementary[leading_ones-1] += coefficient
            record.update({"operation": "exact all-ones coefficient", "elementary_degree": leading_ones-1})
        elif sign > 0:
            record["operation"] = "drop nonnegative coefficient contribution"
        elif leading_ones == 0:
            elementary[0] += coefficient
            record["operation"] = "upper bound n*[t^n]H_word by 1"
        else:
            weight = len(word)-leading_ones
            bound = endpoint_upper(weight)
            elementary[leading_ones-1] += coefficient*bound
            record.update({"operation": "convergent-tail endpoint upper bound",
                           "tail": word[leading_ones:], "endpoint_upper": str(bound),
                           "elementary_degree": leading_ones-1})
        replacements.append(record)
    a = [sp.expand(elementary[degree]) for degree in range(5)]
    assert max(elementary) == 4
    assert certified_sign(a[2]) > 0 and certified_sign(a[3]) < 0 and certified_sign(a[4]) > 0
    e2_lower = (h**2-z2)/2
    e4_lower = (h**4-6*z2*h**2+8*h+3-12*z2**2/5)/24
    unshifted = sp.expand(a[0]+a[1]*h+a[2]*e2_lower+a[3]*h**3/6+a[4]*e4_lower)

    shift_polynomial = sp.S.Zero
    shift_terms = []
    for row in expression:
        word, shift = row["word"], 2-row["power"]
        if not word or shift == 0:
            continue
        coefficient = sp.sympify(row["coefficient"])
        sign = certified_sign(coefficient)
        absolute = sp.expand(sign*coefficient)
        depth = word.count("1")
        leading_index = len(word)-len(word.lstrip("0"))+1
        bound = leading_index*hplus**(depth-1)/sp.factorial(depth-1)
        if depth >= 2:
            bound += hplus**(depth-2)/sp.factorial(depth-2)
        shift_polynomial += shift*absolute*bound
        shift_terms.append({"power": row["power"], "word": word, "shift": shift,
                            "absolute_coefficient": str(absolute),
                            "leading_index": leading_index, "depth": depth})
    shift_polynomial = sp.Poly(sp.expand(shift_polynomial), hplus)
    assert shift_polynomial.degree() <= 5
    d = [sp.expand(shift_polynomial.nth(degree)) for degree in range(6)]
    assert all(certified_sign(value) >= 0 for value in d)
    h_upper = h+sp.Rational(2, N0)
    error = sp.expand((sum(d[k]*h_upper**k for k in range(5))+13*d[5]*h_upper**4)/N0)
    final = sp.expand(unshifted-error)
    shifted = sp.Poly(sp.expand(final.subs(h, H0+x)), x)
    certificate = []
    for (power,), coefficient in shifted.terms():
        lower, upper = interval(coefficient)
        assert lower > 0
        certificate.append({"power": power, "coefficient": str(coefficient),
                            "lower": str(lower), "upper": str(upper)})
    result = {
        "success": True, "scope": "c_(1,1,n)>0 for every integer n>=100000; no finite-core or full-domain claim.",
        "target": "c_(1,1,n)=[t^(n+2)]B(t)",
        "source": str(source), "source_sha256": hashlib.sha256(raw).hexdigest(),
        "interval_helper_sha256": hashlib.sha256((WORK/"hpl-certificate/common.py").read_bytes()).hexdigest(),
        "cutoff_n": N0, "harmonic_variable": "h=H_(n-1)", "harmonic_threshold": str(H0),
        "original_term_count": len(expression), "grouped_word_count": len(grouped),
        "elementary_lower_coefficient": [{"degree": k, "coefficient": str(value)} for k, value in enumerate(a)],
        "grouped_word_replacement": replacements,
        "unshifted_lower_polynomial": str(unshifted),
        "shift_error_raw_polynomial": str(shift_polynomial.as_expr()),
        "shift_error_coefficient": [{"degree": k, "coefficient": str(value), "lower": str(interval(value)[0])}
                                    for k, value in enumerate(d)],
        "shift_term": shift_terms,
        "shift_error_final_polynomial": str(error),
        "final_lower_polynomial": str(final),
        "shifted_positive_coefficient": certificate,
        "constant_lower_at_h12": str(interval(final.subs(h, H0))[0]),
        "harmonic_gate": harmonic_gate(),
        "zeta_bound": {str(symbol): {"lower": str(bounds[0]), "upper": str(bounds[1])}
                       for symbol, bounds in ZBOUNDS.items()},
        "remaining_finite_indices": [1, N0-1],
        "numerical_coefficient_scan_performed": False,
        "sympy_version": sp.__version__,
    }
    (BASE/"certificate.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"success": True, "cutoff_n": N0,
                      "positive_shifted_coefficient_lower": [float(interval(shifted.nth(k))[0]) for k in range(5)],
                      "finite_core_not_evaluated": [1, N0-1]}, indent=2))


if __name__ == "__main__":
    main()
