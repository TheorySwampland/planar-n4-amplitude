# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Certify the mixed lift with alphabet-preserving blocks prioritized."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("finite_mixed_lift", HERE / "qbar-finite-mixed-lift.py")
m = module_from_spec(spec)
spec.loader.exec_module(m)
u, v, x = m.u, m.v, m.x


def main():
    fitted = json.loads((HERE / "qbar-mixed-alphabet-fit.json").read_text())["hybrid"]
    candidate = json.loads((HERE / "qbar-dilog-factor.json").read_text())["candidate"]
    argument = {i: sp.cancel(sp.sympify(item["argument"], locals={"u": u, "v": v, "x": x, "tau": m.tau}).subs(m.tau, m.tau_x))
                for i, item in enumerate(candidate)}
    transform = {"z": lambda z: z, "1-z": lambda z: 1-z, "1/z": lambda z: 1/z,
                 "1/(1-z)": lambda z: 1/(1-z), "1-1/z": lambda z: 1-1/z,
                 "z/(z-1)": lambda z: z/(z-1)}
    extra = {}

    @cache
    def factor_log(expression):
        expression = sp.cancel(expression)
        result = defaultdict(F)
        for sign, polynomial in ((1, sp.numer(expression)), (-1, sp.denom(expression))):
            for factor, power in sp.factor_list(polynomial, u, v, x)[1]:
                canonical = sp.Poly(factor, u, v, x).monic().as_expr()
                if canonical in m.fit.old_canonical:
                    m.add_to(result, m.fit.old_image[m.fit.old_canonical[canonical]], F(sign*power))
                else:
                    if canonical not in extra:
                        extra[canonical] = f"hybrid{len(extra)+1:02d}"
                    result[extra[canonical]] += sign*power
        return m.clean(result)

    mixed = defaultdict(F)
    for count, item in enumerate(fitted["block"], 1):
        a = argument[item["first_candidate"]]
        b = sp.cancel(transform[item["second_transform"]](argument[item["second_candidate"]]))
        m.add_to(mixed, m.lift.specialize_symbol(a, b, factor_log), F(item["coefficient"]))
        if count % 25 == 0:
            print("Hybrid block", count, "of", fitted["block_count"], "words", len(m.clean(mixed)), "extra factors", len(extra), flush=True)
    mixed = m.clean(mixed)
    expected = {tuple(map(tuple, pair)): F(value) for pair, value in json.loads(
        (HERE / "qbar-finite-cobracket.json").read_text())["sector"]["full"]["cobracket"]}
    if m.lift.delta22(mixed) != expected:
        raise ValueError("Expanded hybrid cobracket reconstruction failed")
    original = {tuple(word): F(value) for word, value in json.loads(
        (HERE / "qbar-finite-gram.json").read_text())["even_sum_gram_free"]["symbol"]}
    source = m.substitute(original, m.fit.old_image)
    remainder = defaultdict(F, source)
    m.add_to(remainder, mixed, F(-1))
    remainder = m.clean(remainder)
    if m.lift.delta22(remainder):
        raise ValueError("Hybrid remainder has a nonzero cobracket")
    check = defaultdict(F, mixed)
    m.add_to(check, remainder)
    if m.clean(check) != source:
        raise ValueError("Hybrid source reconstruction failed")
    source_alphabet = {letter for word in source for letter in word}
    mixed_alphabet = {letter for word in mixed for letter in word}
    used_extra = {name: str(expression) for expression, name in extra.items() if name in mixed_alphabet}
    result = {"scope": "Exact mixed Li22 lift with source-alphabet-preserving blocks prioritized; no integration of the finite source",
              "function": "Use L(A,B)=[Li22(B,A/B)-Li22(A,B/A)]/2 and the exact hybrid block list in qbar-mixed-alphabet-fit.json",
              "block_count": fitted["block_count"],
              "alphabet_enlarging_block_count": fitted["alphabet_enlarging_block_count"],
              "source_word_count": len(source), "mixed_word_count": len(mixed), "remainder_word_count": len(remainder),
              "extra_letter": used_extra,
              "source_alphabet": sorted(source_alphabet), "mixed_alphabet": sorted(mixed_alphabet),
              "additional_alphabet_letter_count": len(mixed_alphabet-source_alphabet),
              "mixed_symbol": [[list(word), str(value)] for word, value in sorted(mixed.items())],
              "zero_cobracket_remainder_symbol": [[list(word), str(value)] for word, value in sorted(remainder.items())],
              "check": {"full_mixed_symbol_cobracket_reconstruction": True,
                        "remainder_delta22_zero": True, "source_equals_mixed_plus_remainder": True,
                        "integrability": "Exact finite sum of rational pullbacks of the independently verified L symbol; remainder is the difference of integrable symbols"},
              "limitation": "No claim of minimal Li22-term count or smallest alphabet. The remainder is an explicit zero-cobracket tensor, not a completed classical function reconstruction. Branch constants remain unfixed."}
    (HERE / "qbar-finite-mixed-hybrid.json").write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print({key: value for key, value in result.items() if key not in ("mixed_symbol", "zero_cobracket_remainder_symbol", "extra_letter", "source_alphabet", "mixed_alphabet")}, flush=True)


if __name__ == "__main__":
    main()
