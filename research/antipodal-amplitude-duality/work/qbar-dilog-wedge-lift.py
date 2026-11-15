# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact generic Li22 lift of a wedge of two dilogarithm cobrackets.

This concerns the raw symbol cobracket used in qbar-finite-cobracket.py.
It does not integrate the finite source or fix any beyond-symbol constant.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

import sympy as sp

from qbar_linear_integration import (
    EndpointIntegrator, add, clean, delta, shuffle_words, u, v,
)


HERE = Path(__file__).resolve().parent
GENERIC_LETTER = {u: "A", v: "B", u - 1: "1-A", v - 1: "1-B", u - v: "A-B"}


def delta22(symbol):
    """Canonical pairs; coefficients have no hidden factorials."""
    result = defaultdict(F)
    for (a, b, c, d), value in symbol.items():
        if a == b or c == d:
            continue
        first, second = tuple(sorted((a, b))), tuple(sorted((c, d)))
        if first == second:
            continue
        sign = (1 if (a, b) == first else -1) * (1 if (c, d) == second else -1)
        sign *= 1 if first < second else -1
        result[tuple(sorted((first, second)))] += sign * value
    return clean(result)


def tensor_product(*tensors):
    result = defaultdict(F)
    for terms in product(*(tensor.items() for tensor in tensors)):
        word = tuple(letter for partial, _ in terms for letter in partial)
        coefficient = F(1)
        for _, value in terms:
            coefficient *= value
        result[word] += coefficient
    return clean(result)


def letter(name):
    return {(name,): F(1)}


def compact_symbol():
    """The 24-word template; constant signs in logarithmic letters disappear."""
    a, b, p, q, c = map(letter, ("A", "B", "1-A", "1-B", "A-B"))
    difference = add((1, a), (-1, b))
    first = add(
        (1, tensor_product(p, add((1, c), (-1, a)))),
        (1, tensor_product(q, add((1, b), (-1, c)))),
    )
    return add(
        (1, tensor_product(first, difference, difference)),
        (F(1, 2), tensor_product(p, a, q, b)),
        (-F(1, 2), tensor_product(q, b, p, a)),
        (F(1, 2), tensor_product(
            add((1, tensor_product(p, q)), (-1, tensor_product(q, p))),
            add((1, tensor_product(a, b)), (1, tensor_product(b, a))),
        )),
        (-1, tensor_product(p, q, b, b)),
        (1, tensor_product(q, p, a, a)),
    )


def specialize_symbol(a, b, factor_log):
    """Pull back the generic block using a caller-supplied exact log factorizer.

    factor_log(expression) returns {alphabet_letter: rational_exponent}.
    Handle singular constant or coincident arguments by function limits first.
    """
    images = {
        "A": factor_log(a), "B": factor_log(b),
        "1-A": factor_log(1-a), "1-B": factor_log(1-b),
        "A-B": factor_log(a-b),
    }
    result = defaultdict(F)
    for word, value in compact_symbol().items():
        for terms in product(*(images[name].items() for name in word)):
            coefficient = value
            for _, exponent in terms:
                coefficient *= exponent
            result[tuple(name for name, _ in terms)] += coefficient
    return clean(result)


def integrability_failure(symbol):
    expressions = {"A": u, "B": v, "1-A": 1-u, "1-B": 1-v, "A-B": u-v}
    gradients = {name: [sp.diff(value, parameter)/value for parameter in (u, v)]
                 for name, value in expressions.items()}
    failure = []
    for slot in range(3):
        components = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in symbol.items():
            left, right = gradients[word[slot]], gradients[word[slot+1]]
            remainder = word[:slot] + word[slot+2:]
            components[remainder] += coefficient * (left[0]*right[1]-left[1]*right[0])
        failure.append(sum(sp.cancel(value) != 0 for value in components.values()))
    return failure


def main():
    # Li1(z)=-log(1-z), so the two minus signs in Li2*Li1 cancel.
    letters = {"a": (u, 0), "b": (v, 0), "p": (-u, 1/u), "q": (-v, 1/v)}
    integrator = EndpointIntegrator(letters, delta, sp.Integer(1))
    source = add(
        (F(1, 2), shuffle_words(("p", "a"), ("q",))),
        (-F(1, 2), shuffle_words(("q", "b"), ("p",))),
    )
    integrated = integrator.integrate(source, 0)
    cutoff_free = all(delta not in word for word in integrated)
    if not cutoff_free:
        raise ValueError("Convergent radial integral retained a cutoff letter")
    symbol = {tuple(GENERIC_LETTER[name] for name in word): value for word, value in integrated.items()}
    template = compact_symbol()
    if symbol != template:
        raise ValueError("Compact symbol differs from exact radial integration")
    expected = delta22({("1-A", "A", "1-B", "B"): F(1)})
    cobracket = delta22(symbol)
    if cobracket != expected:
        raise ValueError("Unexpected normalization or extra cobracket term")
    swap = {"A": "B", "B": "A", "1-A": "1-B", "1-B": "1-A", "A-B": "A-B"}
    swapped = {tuple(swap[name] for name in word): value for word, value in symbol.items()}
    if add((1, symbol), (1, swapped)):
        raise ValueError("Block is not antisymmetric")
    failure = integrability_failure(symbol)
    if any(failure):
        raise ValueError("Generic symbol is not integrable")
    m, n = sp.symbols("m n", positive=True, integer=True)
    series_identity = sp.cancel(
        1/(m**2*n*(m+n)) - 1/((m+n)**2*m**2)
        - 1/((m+n)**3*m) - 1/((m+n)**3*n)
    ) == 0
    if not series_identity:
        raise ValueError("Nested-sum conversion failed")
    result = {
        "scope": "Universal weight-four mixed block; no finite-source integration or physical projection",
        "function": "L(A,B)=[Li_{2,2}(B,A/B)-Li_{2,2}(A,B/A)]/2",
        "multiple_polylogarithm_convention": "Li_{m,n}(x,y)=sum_{N>j>0} x^N*y^j/(N^m*j^n)",
        "radial_integral": "L(A,B)=integral_0^1 [Li2(t*A)*Li1(t*B)-Li2(t*B)*Li1(t*A)] dt/(2*t)",
        "delta22_convention": "delta22(a b c d)=(a wedge b) wedge (c wedge d)",
        "dilog_convention": "deltaLi2(A)=-[1-A] wedge [A]",
        "result": "delta22 L(A,B)=deltaLi2(A) wedge deltaLi2(B)",
        "word_count": len(symbol),
        "alphabet": sorted({name for word in symbol for name in word}),
        "symbol": [[list(word), str(value)] for word, value in sorted(symbol.items())],
        "cobracket": [[[list(pair) for pair in word], str(value)] for word, value in sorted(cobracket.items())],
        "check": {
            "cutoff_letter_cancellation": cutoff_free,
            "compact_symbol_matches_radial_integral": True,
            "exact_cobracket_match": True,
            "antisymmetric": True,
            "integrability_failure_count": failure,
            "nested_sum_partial_fraction_identity": series_identity,
        },
        "limitation": "Function is defined first in |A|,|B|<1, then by analytic continuation. Generic symbol pullback needs limits at coincident or singular constant arguments. A zero residual delta22 is not an explicit classical remainder reconstruction.",
    }
    (HERE / "qbar-dilog-wedge-lift.json").write_text(json.dumps(result, indent=2) + "\n")
    print({"word_count": len(symbol), "cobracket": result["cobracket"], "check": result["check"]})


if __name__ == "__main__":
    main()
