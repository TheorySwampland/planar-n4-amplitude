# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact two-block NLL endpoint and its identically zero finite part."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial
from pathlib import Path
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("nll", HERE / "bfkl-nll-symbol-generator.py")
NLL = module_from_spec(SPEC)
SPEC.loader.exec_module(NLL)


def choose(n, r):
    return comb(n, r) if 0 <= r <= n else 0


def block_coefficient(k, a):
    """Coefficient of U^a B^(k+3-a) in partial_t^k P(0)."""
    term = Fraction(choose(k + 1, a - 1))
    if k:
        term += Fraction(k, 2) * (
            choose(k - 1, a - 3) + choose(k - 1, a - 1))
    return -term / (2 ** k)


def endpoint(k, lam, ell):
    return sp.expand(sum(
        sp.Rational(block_coefficient(k, a)) *
        (lam - ell) ** a * (lam + ell) ** (k + 3 - a) /
        (factorial(a) * factorial(k + 3 - a))
        for a in range(1, k + 3)
    ))


def main():
    z, w, t, lam, ell = sp.symbols("z w t lambda ell")
    f = 2*z*w*(sp.exp(t*(z+w)/2)-1)/(z+w)
    q = sp.Matrix([[z, z+f], [0, w]])
    x = sp.Matrix([[-z, -z], [0, w]])
    ad2 = x*x*q - 2*x*q*x + q*x*x
    energy = (x*q*x*q + q*x*q*x - 2*q*x*x*q)/8
    p = -q.diff(t, 2)/2 - 3*ad2/8 + t*energy
    closed = -z*w*(4*(z+w)+t*(z*z+w*w))*sp.exp(t*(z+w)/2)/4
    assert sp.simplify(p[0, 1] - closed) == 0
    assert p[0, 0] == p[1, 1] == p[1, 0] == 0

    _, raw, _ = NLL.nll_generator(6)
    records = []
    for k in range(7):
        tensor = NLL.LLA.physical_substitution(raw[k])
        expected = {}
        for a in range(1, k + 3):
            word = (0,)*a + (1,)*(k + 3-a)
            expected[word] = block_coefficient(k, a) / factorial(k)
            assert tensor.get(word, 0) == expected[word]
        assert not tensor.get((0,)*(k+3), 0)
        assert not tensor.get((1,)*(k+3), 0)
        polynomial = endpoint(k, lam, ell)
        assert sp.expand(polynomial.subs(lam, 0)) == 0
        records.append({
            "k": k,
            "moment_endpoint_polynomial": str(sp.factor(polynomial)),
            "finite_part": "0",
            "moment_block_coefficient": [
                [a, k+3-a, str(block_coefficient(k, a))]
                for a in range(1, k+3)
            ],
        })

    for m in range(1, 12):
        k = 2*m-1
        s1 = -2*(-1)**m*comb(2*m, m)
        s2 = Fraction(8*(-1)**m*comb(2*m-2, m-1), m)
        assert s1 + Fraction(k, 2)*s2 == 0

    result = {
        "scope": "Maximal-length bilocal NLL primitive endpoint; no physical contour identification is assumed",
        "normalization": "p_k=partial_t^k P(0); ordinary generating coefficient is p_k/k!",
        "monotone_quotient": "B U=0, U=[[z,z],[0,0]], B=[[0,0],[0,w]]",
        "Q_mixed_generator": "2 z w (exp(t(z+w)/2)-1)/(z+w)",
        "P_mixed_generator": "-z w (4(z+w)+t(z^2+w^2)) exp(t(z+w)/2)/4",
        "block_coefficient": "-2^(-k)[binom(k+1,a-1)+(k/2)(binom(k-1,a-3)+binom(k-1,a-1))], a+b=k+3",
        "endpoint": "sum_(a=1)^(k+2) d_(a,k+3-a) (lambda-ell)^a (lambda+ell)^(k+3-a)/(a!(k+3-a)!)",
        "all_order_finite_part": "0 for every k>=0",
        "proof": "Two-block quotient and binomial cancellation in nll-endpoint.md",
        "finite_implementation_check": records,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print({"matrix_identity": True, "word_checks": len(records),
           "finite_parts": [r["finite_part"] for r in records]})


if __name__ == "__main__":
    main()
