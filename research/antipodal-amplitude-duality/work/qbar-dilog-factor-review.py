# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent rational-expression verification of the fourteen dilog factors.

No fit code, stored candidate logarithm, or old-to-tau alphabet substitution
is used to construct the checked dilogarithm cobrackets.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import json

import sympy as sp


HERE = Path(__file__).resolve().parent
u, v, x, tau = sp.symbols("u v x tau")
w = 1-u-v
tau_x = (v*x-u*w)*(x+1)/((w-v*x)*(x+u))


def clean(vector):
    return {key: value for key, value in vector.items() if value}


@cache
def log_factor(expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    result = defaultdict(F)
    for sign, polynomial in ((1, numerator), (-1, denominator)):
        for factor, exponent in sp.factor_list(polynomial, u, v, x)[1]:
            canonical = str(sp.Poly(factor, u, v, x).monic().as_expr())
            result[canonical] += sign*exponent
    return clean(result)


def wedge(left, right):
    result = defaultdict(F)
    for first, a in left.items():
        for second, b in right.items():
            if first == second:
                continue
            pair = tuple(sorted((first, second)))
            result[pair] += a*b*(1 if first < second else -1)
    return clean(result)


def add_scaled(result, vector, scale):
    for key, value in vector.items():
        result[key] += scale*value


def delta_dilog(argument):
    return {pair: -coefficient for pair, coefficient in
            wedge(log_factor(1-argument), log_factor(argument)).items()}


def main():
    data = json.loads((HERE / "qbar-dilog-factor.json").read_text())
    target = json.loads((HERE / "qbar-finite-cobracket.json").read_text())["sector"]["full"]
    alphabet_names = {name for factor in target["wedge_factorization"]
                      for side in ("left", "right") for pair, _ in factor[side] for name in pair}
    special = {"vx-w": v*x-w, "vx-uw": v*x-u*w}
    expressions = {name: special[name] if name in special else
                   sp.sympify(name, locals={"u": u, "v": v, "w": w, "x": x, "tau": tau}).subs(tau, tau_x)
                   for name in alphabet_names}
    alphabet = {name: log_factor(expression) for name, expression in expressions.items()}
    used = sorted({term["candidate"] for factor in data["factor"].values() for term in factor["term"]})
    argument, candidate, candidate_check = {}, {}, {}
    for index in used:
        item = data["candidate"][index]
        argument[index] = sp.cancel(sp.sympify(item["argument"], locals={"u": u, "v": v, "x": x, "tau": tau}).subs(tau, tau_x))
        candidate[index] = delta_dilog(argument[index])
        checks = {}
        for field, expression in (("log_argument", argument[index]), ("log_one_minus_argument", 1-argument[index])):
            stored = defaultdict(F)
            for name, power in item[field].items():
                add_scaled(stored, alphabet[name], F(power))
            checks[field] = clean(stored) == log_factor(expression)
        stored_wedge = defaultdict(F)
        for pair, value in item["wedge"]:
            add_scaled(stored_wedge, wedge(alphabet[pair[0]], alphabet[pair[1]]), F(value))
        checks["stored_wedge"] = clean(stored_wedge) == candidate[index]
        if not all(checks.values()):
            raise ValueError(f"Candidate {index} rational verification failed: {checks}")
        candidate_check[str(index)] = checks

    factor_check, reconstructed_factor = {}, {}
    for number, factor in enumerate(target["wedge_factorization"], 1):
        for side in ("left", "right"):
            name = f"{number}_{side}"
            expected = defaultdict(F)
            for pair, value in factor[side]:
                add_scaled(expected, wedge(alphabet[pair[0]], alphabet[pair[1]]), F(value))
            reconstructed = defaultdict(F)
            for term in data["factor"][name]["term"]:
                add_scaled(reconstructed, candidate[term["candidate"]], F(term["coefficient"]))
            residual = defaultdict(F, reconstructed)
            add_scaled(residual, expected, -1)
            if clean(residual):
                raise ValueError(f"Factor {name} has nonzero rational reconstruction residual")
            reconstructed_factor[name] = clean(reconstructed)
            factor_check[name] = {"rational_pair_count": len(clean(expected)), "residual_count": 0}

    # Compare the seven lifted wedges to the raw original-polynomial source.
    # This avoids depending on the finite-even chart substitution in the final check.
    source = json.loads((HERE / "qbar-source-assembly.json").read_text())
    finite = json.loads((HERE / "qbar-finite-gram.json").read_text())["even_sum_gram_free"]
    used_old = {index for word, _ in finite["symbol"] for index in word}
    old_log = {index: log_factor(sp.sympify(source["basis"][index].replace("^", "**"),
                                         locals={"u": u, "v": v, "x": x})) for index in used_old}
    old_pair = {}
    def get_pair(a, b):
        if (a, b) not in old_pair:
            old_pair[(a, b)] = wedge(old_log[a], old_log[b])
        return old_pair[(a, b)]
    direct_cobracket = defaultdict(F)
    for (a, b, c, d), value in finite["symbol"]:
        add_scaled(direct_cobracket, wedge(get_pair(a, b), get_pair(c, d)), F(value))
    fitted_cobracket = defaultdict(F)
    for number in range(1, 8):
        add_scaled(fitted_cobracket, wedge(reconstructed_factor[f"{number}_left"],
                                         reconstructed_factor[f"{number}_right"]), 1)
    residual = defaultdict(F, fitted_cobracket)
    add_scaled(residual, direct_cobracket, -1)
    if clean(residual):
        raise ValueError("Seven wedges do not reproduce the raw source cobracket")

    a, b = v*(x+1)/(1-u), (v*x-u*w)/((1-u)*x)
    c, d = (a-v)/u, (b-v)/u
    involution = -u*w/(v*x)
    root_identity = {
        "a_maps_to_b": sp.cancel(a.subs(x, involution)-b) == 0,
        "c_maps_to_d": sp.cancel(c.subs(x, involution)-d) == 0,
        "tau_invariant": sp.cancel(tau_x.subs(x, involution)-tau_x) == 0,
        "cd": sp.cancel(c*d+v/(u*(1+tau_x))) == 0,
        "one_minus_c_times_one_minus_d": sp.cancel((1-c)*(1-d)+w*tau_x/(u*(1+tau_x))) == 0,
    }
    def involuted_factor(name):
        result = defaultdict(F)
        for term in data["factor"][name]["term"]:
            image = argument[term["candidate"]].subs(x, involution)
            add_scaled(result, delta_dilog(image), F(term["coefficient"]))
        return clean(result)
    even_residual = defaultdict(F, reconstructed_factor["4_left"])
    add_scaled(even_residual, involuted_factor("4_left"), -1)
    root_identity["delta_F4_involution_even"] = not clean(even_residual)
    odd = defaultdict(F)
    add_scaled(odd, reconstructed_factor["7_left"], F(1, 2))
    add_scaled(odd, involuted_factor("7_left"), -F(1, 2))
    # Half of delta[T2(c,d)-T2(a,b)]; product logarithms have zero delta.
    triangle_difference = defaultdict(F)
    for coefficient, root in ((1, c), (-1, d), (-1, a), (1, b)):
        add_scaled(triangle_difference, delta_dilog(root), coefficient)
    odd_residual = defaultdict(F, odd)
    add_scaled(odd_residual, triangle_difference, -1)
    root_identity["delta_F7_odd_is_half_triangle_difference"] = not clean(odd_residual)
    if not all(root_identity.values()):
        raise ValueError(f"Root identity failed: {root_identity}")
    result = {
        "scope": "Independent verification from Q(u,v,x), without importing the fit or using its alphabet substitution",
        "tau": str(tau_x),
        "normalization": "deltaLi2(z)=-[1-z] wedge[z]; delta22(abcd)=(a wedge b) wedge(c wedge d)",
        "used_argument_count": len(used),
        "candidate_check": candidate_check,
        "factor_check": factor_check,
        "direct_source_check": {
            "source": finite["definition"], "source_word_count": len(finite["symbol"]),
            "rational_cobracket_count": len(clean(direct_cobracket)),
            "seven_wedge_residual_count": 0,
        },
        "argument_in_x": {str(index): str(argument[index]) for index in used},
        "root_identity_check": root_identity,
        "limitation": "Equalities concern exterior weight-two symbols. Product-log terms and branch constants in full weight-two functions are not fixed.",
    }
    (HERE / "qbar-dilog-factor-review.json").write_text(json.dumps(result, indent=2) + "\n")
    print({"used_arguments": len(used), "factor_count": len(factor_check),
           "all_factor_residuals_zero": True, "direct_source_check": result["direct_source_check"]})


if __name__ == "__main__":
    main()
