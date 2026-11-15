# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact source and prefactor certificates for free-resolvent pair fusion."""

from pathlib import Path
import json

import sympy as sp


def main():
    z, g = sp.symbols("z g", nonzero=True)
    q, p = sp.symbols("q p", positive=True)
    x, xp, xm, gam, delta = sp.symbols("x xp xm gam delta", nonzero=True)
    averaged_one = (z**2+1)/2
    averaged_two = (z**3+z**-1)/2
    identities = {
        "fermion_extra": (averaged_one-1)/(z*z-1)-sp.Rational(1, 2),
        "gluon_even_extra": (averaged_two-z)/(z*z-1)-(z-z**-1)/2,
        "gluon_odd_extra": (averaged_two-z**-1)/(z*z-1)-(z+z**-1)/2,
        "fermion_elementary": (4*averaged_one-4)/(z*z-1)-2,
        "gluon_elementary": (4*averaged_two-4*z**-1)/(z*z-1)-2*(z+z**-1),
    }
    assert all(sp.simplify(v) == 0 for v in identities.values())

    # The two square-root transition prefactors cancel in mu/P.
    mu_psi = g*g*gam/(x*delta)
    p_psi = x/(gam*delta)
    ratio_psi = sp.simplify(mu_psi/p_psi/(g*g*gam**2/q**2))
    mu_gluon = -g*g*gam/delta
    p_gluon = (xp*xm)**2/(gam*delta)
    ratio_gluon = sp.simplify(mu_gluon/p_gluon/
                              (-g*g*gam**2/(q*q+sp.Rational(1, 4))**2))
    assert ratio_psi == q*q/x**2
    assert sp.simplify(ratio_gluon-(q*q+sp.Rational(1, 4))**2/(xp*xm)**2) == 0

    xq = (q+q*sp.sqrt(1-4*g*g/q**2))/2
    log_integral_series = sum(sp.binomial(2*m, m)*(g/q)**(2*m)/(2*m)
                              for m in range(1, 5))
    assert sp.series(sp.log(q/xq)-log_integral_series, g, 0, 10).removeO().expand() == 0

    # Formal Laplace branch: sqrt(p^2+4g^2)=p sqrt(1+4g^2/p^2).
    laplace = (sp.sqrt(1+4*g*g/p**2)-1)*p/(2*g)
    checks = []
    for n in range(1, 7):
        series = sp.series(laplace**n/n, g, 0, n+8).removeO()
        assert sp.simplify(series.subs(p, -p)-(-1)**n*series) == 0
        checks.append({"mode": n, "terms": 4, "parity": (-1)**n})

    record = {
        "scope": "Formal weak-coupling fusion of normalized localized densities after R=I; away from rapidity cuts and poles; contour contacts not fixed",
        "source": "https://arxiv.org/abs/1402.3307v1",
        "scalar_source_convention": "https://arxiv.org/abs/2112.10569v2",
        "source_mean": {
            "j=1": "K_scalar_mean=kappa_psi; T_scalar_mean=Pi tilde_kappa_psi",
            "j=2": "K_scalar_mean=-kappa_F; T_scalar_mean=Pi tilde_kappa_F",
        },
        "elementary_integrand_identities": {k: True for k in identities},
        "normalized_Zhukowski_prefactor": {
            "fermion": str(ratio_psi), "gluon": str(ratio_gluon)},
        "elementary_log_integral": "FP integral_0^infty (J0(2gt)-1)cos(qt)dt/t=log(q/x(q))",
        "log_integral_checked_through_g_power": 8,
        "Laplace_parity_checks": checks,
        "CDD": "Selected scalar source coefficients are i-periodic; their differences vanish at j=1,2",
        "full_resolvent_limitation": "Parity reflection of tilde source changes QR to Q Pi R Pi; free equality must not be promoted to full function equality",
        "result": "Z_psi(q)=Z_scalar(q+i/2,q-i/2), Z_F(q)=Z_scalar(q+i,q-i), coefficientwise in free-resolvent representation",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    print({"integrand_identities": len(identities), "prefactor_cancellations": 2,
           "Laplace_parity_modes": len(checks), "passed": True})


if __name__ == "__main__":
    main()
