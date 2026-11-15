# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Exact Li22 lift of the full finite-source (2,2) cobracket.

Constructs explicit functions from the fourteen fitted dilogarithm factors,
then subtracts their complete symbols. It does not integrate the finite source.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fit = module("dilog_factor", "qbar-dilog-factor.py")
lift = module("dilog_lift", "qbar-dilog-wedge-lift.py")
u, v, x, tau = fit.u, fit.v, fit.x, fit.t
w = 1-u-v
tau_x = (v*x-u*w)*(x+1)/((w-v*x)*(x+u))


def clean(tensor):
    return {word: value for word, value in tensor.items() if value}


def substitute(symbol, images):
    result = defaultdict(F)
    for word, value in symbol.items():
        for term in product(*(images[letter].items() for letter in word)):
            coefficient = value
            for _, exponent in term:
                coefficient *= exponent
            result[tuple(letter for letter, _ in term)] += coefficient
    return clean(result)


def exterior_wedge(left, right):
    result = defaultdict(F)
    for a, ca in left.items():
        for b, cb in right.items():
            if a != b:
                result[tuple(sorted((a, b)))] += ca*cb*(1 if a < b else -1)
    return clean(result)


def add_to(destination, source, coefficient=F(1)):
    for word, value in source.items():
        destination[word] += coefficient*value


def main():
    data = json.loads((HERE / "qbar-dilog-factor.json").read_text())
    candidates = data["candidate"]
    factors = data["factor"]
    if not all(item["complete"] for item in factors.values()):
        raise ValueError("Cannot lift incomplete dilogarithm factorization")
    blocks = defaultdict(F)
    for i in range(1, 8):
        for a in factors[f"{i}_left"]["term"]:
            for b in factors[f"{i}_right"]["term"]:
                j, k = a["candidate"], b["candidate"]
                if j != k:
                    blocks[tuple(sorted((j, k)))] += F(a["coefficient"])*F(b["coefficient"])*(1 if j < k else -1)
    blocks = dict(sorted(clean(blocks).items()))
    used = sorted({index for pair in blocks for index in pair})
    arguments = {index: sp.cancel(sp.sympify(candidates[index]["argument"],
                 locals={"u": u, "v": v, "x": x, "tau": tau}).subs(tau, tau_x)) for index in used}
    wedge = {index: {tuple(pair): F(value) for pair, value in candidates[index]["wedge"]} for index in used}
    expected = {tuple(map(tuple, pair)): F(value) for pair, value in json.loads(
        (HERE / "qbar-finite-cobracket.json").read_text())["sector"]["full"]["cobracket"]}
    reconstructed = defaultdict(F)
    for (j, k), coefficient in blocks.items():
        add_to(reconstructed, exterior_wedge(wedge[j], wedge[k]), coefficient)
    if clean(reconstructed) != expected:
        raise ValueError("Li22 coefficient matrix does not reconstruct target cobracket")
    extra = {}

    @cache
    def factor_log(expression):
        expression = sp.cancel(expression)
        if expression == 0:
            raise ValueError("Coincident arguments must be simplified first")
        result = defaultdict(F)
        for sign, polynomial in ((1, sp.numer(expression)), (-1, sp.denom(expression))):
            for factor, power in sp.factor_list(polynomial, u, v, x)[1]:
                canonical = sp.Poly(factor, u, v, x).monic().as_expr()
                if canonical in fit.old_canonical:
                    add_to(result, fit.old_image[fit.old_canonical[canonical]], F(sign*power))
                else:
                    if canonical not in extra:
                        extra[canonical] = f"mixed{len(extra)+1:02d}"
                    result[extra[canonical]] += sign*power
        return clean(result)

    # Independently check the stored logarithmic substitutions after tau pullback.
    for index in used:
        item = candidates[index]
        for expression, key in ((arguments[index], "log_argument"), (1-arguments[index], "log_one_minus_argument")):
            if factor_log(expression) != {letter: F(value) for letter, value in item[key].items()}:
                raise ValueError(f"Candidate {index} has an incorrect logarithmic substitution")
    if extra:
        raise ValueError("A fitted dilogarithm unexpectedly enlarged its symbol alphabet")

    mixed = defaultdict(F)
    template = lift.compact_symbol()
    for counter, ((j, k), coefficient) in enumerate(blocks.items(), 1):
        if arguments[j] == arguments[k]:
            continue
        a, b = candidates[j], candidates[k]
        images = {"A": {name: F(value) for name, value in a["log_argument"].items()},
                  "B": {name: F(value) for name, value in b["log_argument"].items()},
                  "1-A": {name: F(value) for name, value in a["log_one_minus_argument"].items()},
                  "1-B": {name: F(value) for name, value in b["log_one_minus_argument"].items()},
                  "A-B": factor_log(arguments[j]-arguments[k])}
        add_to(mixed, substitute(template, images), coefficient)
        if counter % 20 == 0:
            print("Mixed block", counter, "of", len(blocks), "current words", len(clean(mixed)), "extra letters", len(extra), flush=True)
    mixed = clean(mixed)
    actual = lift.delta22(mixed)
    if actual != expected:
        raise ValueError("The fully expanded mixed symbol has incorrect cobracket")
    original = {tuple(word): F(value) for word, value in json.loads(
        (HERE / "qbar-finite-gram.json").read_text())["even_sum_gram_free"]["symbol"]}
    source = substitute(original, fit.old_image)
    remainder = defaultdict(F, source)
    add_to(remainder, mixed, F(-1))
    remainder = clean(remainder)
    if lift.delta22(remainder):
        raise ValueError("Nonclassical cobracket survived the subtraction")
    reconstructed_symbol = defaultdict(F, mixed)
    add_to(reconstructed_symbol, remainder)
    if clean(reconstructed_symbol) != source:
        raise ValueError("Full-symbol source reconstruction failed")

    used_alphabet = {letter for word in mixed for letter in word}
    result = {
        "scope": "Explicit mixed Li22 lift of E1_0+E4_0-2W4; no cyclic physical projection and no finite-source integration",
        "block": "L(A,B)=[Li22(B,A/B)-Li22(A,B/A)]/2",
        "Li22_convention": "Li22(x,y)=sum_{N>j>0}x^N*y^j/(N^2*j^2)",
        "function": "F_mixed=sum_{j<k} coefficient[j,k]*L(argument[j],argument[k])",
        "seven_bilinear_blocks": "Use the seven left/right Li2 combinations in qbar-dilog-factor.json and extend L bilinearly",
        "minimal_weight_two_wedge_count": 7,
        "expanded_L_block_count": len(blocks),
        "dilog_argument_count": len(used),
        "tau": str(tau_x),
        "argument": {str(i): candidates[i]["argument"] for i in used},
        "coefficient": [[list(pair), str(value)] for pair, value in blocks.items()],
        "extra_letter": {name: str(expression) for expression, name in extra.items() if name in used_alphabet},
        "alphabet": sorted(used_alphabet | {letter for word in source for letter in word}),
        "source_word_count": len(source),
        "mixed_word_count": len(mixed),
        "remainder_word_count": len(remainder),
        "mixed_symbol": [[list(word), str(value)] for word, value in sorted(mixed.items())],
        "zero_cobracket_remainder_symbol": [[list(word), str(value)] for word, value in sorted(remainder.items())],
        "check": {"factor_argument_logarithms_verified_directly": True,
                  "coefficient_matrix_cobracket_reconstruction": True,
                  "full_mixed_symbol_cobracket_reconstruction": True,
                  "remainder_delta22_zero": True,
                  "source_equals_mixed_plus_remainder": True,
                  "mixed_symbol_integrable": "Pullback and finite linear sum of the universally verified integrable L symbol",
                  "remainder_integrable": "Difference of the integrable source and integrable mixed lift"},
        "limitation": "Seven is minimal for wedges of general weight-two factors, not for individual rational-argument Li22 terms. The explicit remainder has zero delta22 but has not been reconstructed as classical functions. Branch constants and beyond-symbol terms are not fixed.",
    }
    (HERE / "qbar-finite-mixed-lift.json").write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print({key: result[key] for key in ("expanded_L_block_count", "dilog_argument_count", "source_word_count", "mixed_word_count", "remainder_word_count", "check")}, flush=True)
    print("Final extra letter count", len(result["extra_letter"]), flush=True)


if __name__ == "__main__":
    main()
