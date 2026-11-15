# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""NNLL bilocal endpoint from the monotone quotient and an exact annihilator."""

from importlib.util import module_from_spec, spec_from_file_location
from math import factorial
from pathlib import Path
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("nnll", HERE / "bfkl-nnll-symbol-generator.py")
NNLL = module_from_spec(SPEC)
SPEC.loader.exec_module(NNLL)
z, w, t, lam, ell = sp.symbols("z w t lambda ell")


def rational(value):
    return sp.Rational(value.numerator, value.denominator)


def normal_map(poly):
    """Map z^a w^b to (lambda-ell)^a (lambda+ell)^b/(a! b!)."""
    return sp.expand(sum(
        coefficient * (lam-ell)**a * (lam+ell)**b /
        (factorial(a)*factorial(b))
        for (a, b), coefficient in sp.Poly(sp.expand(poly), z, w).terms()
    ))


def raising(poly):
    return z*z*sp.diff(poly, z) + w*w*sp.diff(poly, w) + (z+w)*poly


def main():
    exponential = sp.exp(t*(z+w)/2)
    mixed = 2*z*w*(exponential-1)/(z+w)
    q = sp.Matrix([[z, z+mixed], [0, w]])
    x = sp.Matrix([[-z, -z], [0, w]])

    def evaluate(poly):
        answer = sp.zeros(2)
        for word, coefficient in poly.items():
            term = sp.eye(2)
            for letter in word:
                term = term * (q if letter == "Q" else x)
            answer += rational(coefficient)*term
        return sp.simplify(answer)

    polynomial = NNLL.nnll_polynomial()
    terms = [evaluate(p) for p in polynomial]
    matrix = sum((t**j*p for j, p in enumerate(terms)), sp.zeros(2))
    preimage = z*w*exponential * (
        (3*(z*z+w*w)+4*z*w)/16 + t*(z+w)*(z*z+w*w)/32)
    assert sp.simplify(matrix[0, 1] - raising(preimage)) == 0
    assert matrix[0, 0] == matrix[1, 0] == matrix[1, 1] == 0
    nll_quotient = -z*w*(4*(z+w)+t*(z*z+w*w))*exponential/4
    assert sp.simplify(nll_quotient + raising(z*w*exponential)/2) == 0

    _, words, _ = NNLL.generator(5)
    records = []
    for k in range(6):
        f_k = z*w*(z+w)**k*((k+3)*(z*z+w*w)+4*z*w)/2**(k+4)
        expected = sp.expand(2*lam*normal_map(f_k))
        assert sp.expand(normal_map(raising(f_k)) - expected) == 0
        tensor = NNLL.LLA.physical_substitution(words[k])
        observed = sp.Integer(0)
        for a in range(k+6):
            b = k+5-a
            word = (0,)*a + (1,)*b
            coefficient = rational(tensor.get(word, 0)) if word in tensor else 0
            observed += factorial(k)*coefficient * (
                (lam-ell)**a*(lam+ell)**b/(factorial(a)*factorial(b)))
        assert sp.expand(observed - expected) == 0
        assert expected.subs(lam, 0) == 0
        records.append({
            "k": k,
            "weight": k+5,
            "moment_preimage": str(sp.factor(f_k)),
            "moment_endpoint": str(sp.factor(expected)),
            "finite_part": "0",
        })

    record = {
        "scope": "All-order maximal-length NNLL word endpoint; no physical contour assignment",
        "normalization": "w_k=partial_t^k W(0); ordinary coefficient is w_k/k!",
        "monotone_quotient": "B U=0, U=[[z,z],[0,0]], B=[[0,0],[0,w]]",
        "raising_operator": "R=z^2 partial_z+w^2 partial_w+z+w",
        "normal_map": "E_(lambda,ell)(z^a w^b)=(lambda-ell)^a(lambda+ell)^b/(a! b!)",
        "all_polynomial_identity": "E R=2 lambda E",
        "NNLL_preimage": "z w exp(t(z+w)/2)*[(3(z^2+w^2)+4 z w)/16+t(z+w)(z^2+w^2)/32]",
        "NNLL_quotient": "W_12=R(NNLL_preimage)",
        "moment_preimage": "F_k=2^(-k-4) z w (z+w)^k[(k+3)(z^2+w^2)+4 z w]",
        "complete_endpoint": "T_k=2 lambda E_(lambda,ell)(F_k)",
        "all_order_finite_part": "0 for every k>=0",
        "NLL_companion": "P_12=-R[z w exp(t(z+w)/2)]/2",
        "higher_accuracy": "R-image is an exact endpoint-zero criterion; no uncomputed higher-accuracy generator is asserted to satisfy it",
        "finite_implementation_check": records,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"matrix_factorization": True, "word_checks": len(records),
           "finite_parts": [r["finite_part"] for r in records]})


if __name__ == "__main__":
    main()
