# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Algebraic checks for the coherent odd-spin source transformation."""

import json
from pathlib import Path

import sympy as sp


def main():
    q,e = sp.symbols("q e",positive=True)
    # q=exp(-t/2), e=exp(t)=q^(-2).
    even_kappa = sp.cancel((e-1)/(2*(e-1)))
    odd_tilde = sp.cancel((1-e)/(2*(e-1)))
    assert even_kappa == sp.Rational(1,2)
    assert odd_tilde == -sp.Rational(1,2)
    odd_sum = q/(1-q*q)
    scalar_weight = sp.cancel(1/(q**-1-q))
    assert sp.cancel(odd_sum-scalar_weight)==0

    p,g = sp.symbols("p g",positive=True)
    n = sp.symbols("n",integer=True,positive=True)
    root = sp.sqrt(p*p+4*g*g)
    a = (root-p)/(2*g)
    assert sp.simplify(sp.diff(a,p)+a/root)==0
    # Derivative and the zero limit at p=infinity identify the dt/t
    # Laplace-Bessel transform once the usual J_n transform is supplied.
    transform = a**n/n
    assert sp.simplify(sp.diff(transform,p)+a**n/root)==0

    x,y,c = sp.symbols("x y c")
    mixed = sp.expand(c*(x+y)**2-c*x*x-c*y*y)
    assert mixed == 2*c*x*y
    data = {
        "scope":"Exact linear-source identities using the finite-coupling BFKL and scalar-terminal source definitions",
        "odd_charge_sum":"sum_{m=1,3,5,...} exp(-m*t/2)=1/(2*sinh(t/2))",
        "terminal_even_source_difference":"2*sum_odd_positive_m Delta(kappa_BFKL_m_even)",
        "terminal_odd_tilde_source_difference":"-2*sum_odd_positive_m Delta(tilde_kappa_BFKL_m_odd)",
        "Laplace_Bessel_transform":"int_0^infty exp(-p*t)*J_n(2*g*t)*dt/t=((sqrt(p^2+4*g^2)-p)/(2*g))^n/n",
        "transform_derivative_verified":True,
        "coherent_cross_charge_term":str(mixed),
        "terminal_log_G":"8*(sum_odd Delta eta_B)^T*D*R_oct*(sum_odd Delta eta_B)",
        "missing_physical_step":"This is not the BFKL Fourier-Mellin sum of exponentiated individual impact factors; correlated cross-spin contractions and the octagon precision sewing remain to be derived physically",
    }
    directory = Path(__file__).resolve().parent
    (directory/"bfkl-terminal-sewing.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))


if __name__ == "__main__":
    main()
