# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Bessel/Catalan dispersion and the period-free BCHS spectral coordinate."""

from pathlib import Path
from math import factorial, comb
import json

import mpmath as mp
import sympy as sp


def main():
    r, c, q, x = sp.symbols("r c q x", positive=True)
    d = r*r+c*c
    f1 = -r/d
    f2 = -r*(r*r-3*c*c)/d**3
    assert sp.factor(f1*sp.diff(f1, r)-f2) == -2*r*c*c/d**3
    e0, e1, e2, e3, e4 = sp.symbols("E E_r E_rr E_rrr E_rrrr")
    fixed_nu_e1 = sp.expand((-f1*e1+e2/2)/2)
    fixed_nu_e2 = sp.expand((
        (f1*sp.diff(f1, r)-f2)*e1+f1*f1*e2/2-f1*e3/2+e4/12)/4)
    expected_e1 = e2/4+r*e1/(2*d)
    expected_e2 = e4/48+r*e3/(8*d)+r*r*e2/(8*d*d)-r*c*c*e1/(2*d**3)
    assert sp.simplify(fixed_nu_e1-expected_e1) == 0
    assert sp.simplify(fixed_nu_e2-expected_e2) == 0

    catalan = [comb(2*n, n)//(n+1) for n in range(9)]
    chi = (sp.sqrt(1+4*q*x*x)-1)/(2*q*x)
    chi_series = sp.series(chi, q, 0, 9).removeO()
    assert sp.expand(chi_series-sum((-1)**n*catalan[n]*q**n*x**(2*n+1)
                                    for n in range(9))) == 0
    assert sp.simplify(chi+q*x*chi**2-x) == 0
    for n in range(9):
        assert sp.Rational(factorial(2*n), factorial(n)*factorial(n+1)) == catalan[n]

    mp.mp.dps = 45
    spectral_checks = []
    for n in range(4):
        for s in (mp.mpf("0.5"), mp.mpf(1), mp.mpf("1.5")):
            rv = mp.mpf("0.4")
            integral = mp.quad(
                lambda t: t**(2*n)*(mp.exp(-s*t)*mp.cos(rv*t)-mp.exp(-t))
                /(-mp.expm1(-t)), [0, 1, mp.inf])
            coefficient = -4*(-1)**n*integral/(factorial(n)*factorial(n+1))
            psi = mp.digamma if n == 0 else lambda z: mp.polygamma(2*n, z)
            expected = (mp.mpf(2*(-1)**n)/(factorial(n)*factorial(n+1))) * (
                psi(s+1j*rv)+psi(s-1j*rv)-2*psi(1))
            error = abs(coefficient-expected)
            assert error < mp.mpf("1e-35")
            spectral_checks.append({"n": n, "s": str(s), "error": mp.nstr(error, 8)})

    zhukowski_checks = []
    for gv, cv, rv in (("0.2", "0.5", "0.7"), ("0.3", "1", "0.4"),
                       ("0.15", "1.5", "1.1")):
        gv, cv, rv = map(mp.mpf, (gv, cv, rv))
        integral = 2*rv-2*gv*mp.quad(
            lambda t: mp.besselj(1, 2*gv*t)*mp.sin(rv*t)*mp.exp(-cv*t)/t,
            [0, 1, mp.inf])
        zfun = lambda z: (z+mp.sqrt(z*z-4*gv*gv))/2
        closed = zfun(rv+1j*cv)+zfun(rv-1j*cv)
        error = abs(integral-closed)
        assert error < mp.mpf("1e-35")
        zhukowski_checks.append({
            "g": str(gv), "c": str(cv), "r": str(rv), "error": mp.nstr(error, 8)})

    data = {
        "scope": "Formal period-free one-body dispersion; no measure, terminal, or contour sewing theorem",
        "source": [
            "https://arxiv.org/abs/1010.5237v2",
            "https://arxiv.org/html/1407.3766v2#S4.SS1",
        ],
        "vacuum": "gamma_1=2g, gamma_n=0 for n>1, gamma_-=4g J1(2gt), gamma_+=0",
        "Bessel_operator": "B_g=sum_n g^(2n) partial_r^(2n)/(n!(n+1)!)",
        "energy": "(E_s-bare)/(4g^2) == B_g H0_s modulo explicit positive-weight periods",
        "scalar_momentum": "p-2r=g^2 B_g[-2 pi tanh(pi r)]",
        "large_fermion_momentum": "p-2r=g^2 B_g[2i(psi(1+ir)-psi(1-ir))-2/r]",
        "word_energy": "sum_n (-1)^n Catalan_n g^(2n) L_(2n)",
        "Catalan": catalan,
        "word_time": "Theta=t*(sqrt(1+4g^2 X^2)-1)/(2g^2 X)",
        "word_momentum": "-2i g^2 left((sqrt(1+4g^2 X^2)-1)/(2g^2 X)) on the pure scalar module",
        "chiral_word_map": {
            "plus": "P_(m,+)=(-1)^m m! (L_m-left(X^(m+1))/2)",
            "minus": "P_(m,-)=m! (L_m+left(X^(m+1))/2)",
            "proof": "Common-cutoff Cauchy recursion gives C_w=Xw; spectral commutators supply all derivatives",
            "commutativity": "All L_m and left(X) commute",
        },
        "BFKL_coordinate": "nu_DDP=[x(r+ic)+x(r-ic)]/2, c=|m|/2",
        "Zhukowski": "x(z)=(z+sqrt(z^2-4g^2))/2, branch x(z)~z",
        "BFKL_energy": "-omega=2g^2 B_g E_LO(r,m) modulo explicit periods",
        "E1_fixed_nu": str(expected_e1),
        "E2_fixed_nu": str(expected_e2),
        "exact_inversion_check": True,
        "spectral_coefficient_check": spectral_checks,
        "Zhukowski_Laplace_check": zhukowski_checks,
        "qualification": "The period projection is coefficientwise, not a finite-coupling physical truncation; zero-spin contours and rational-prefactor action remain separate.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    print({"exact_Catalan_and_inversion": True,
           "spectral_checks": len(spectral_checks),
           "Zhukowski_checks": len(zhukowski_checks)})


if __name__ == "__main__":
    main()
