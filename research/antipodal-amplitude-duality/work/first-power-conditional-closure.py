# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Check the new all-order scalar multiplier kernels, not physical terminals."""

import json
from pathlib import Path

import mpmath as mp
import sympy as sp


def main():
    u, x = sp.symbols("u x", positive=True)
    b = 1-u
    yp = u*(1-x)/(b*x)
    ym = b*x/(u*(1-x))
    jacobians = {
        "plus_polygamma": -sp.diff(yp, x)/((1-yp)*(u+b*yp)),
        "minus_polygamma": sp.diff(ym, x)/((1-ym)*(b+u*ym)),
        "plus_rational": -sp.diff(yp, x)/(u+b*yp),
        "minus_rational": sp.diff(ym, x)/(b+u*ym),
    }
    expected = {
        "plus_polygamma": 1/(x-u),
        "minus_polygamma": 1/(u-x),
        "plus_rational": 1/(b*x),
        "minus_rational": 1/(u*(1-x)),
    }
    for name, actual in jacobians.items():
        assert sp.cancel(actual-expected[name]) == 0

    mp.mp.dps = 35
    checks = []
    for scalar_u in (mp.mpf(1)/3, mp.mpf(2)/5):
        sigma = mp.log((1-scalar_u)/scalar_u)/2
        for order in (0, 1, 2):
            for sign in (1, -1):
                def integrand(r):
                    spectral = mp.polygamma(order, mp.mpf("0.5")+sign*1j*r)
                    if order == 0:
                        spectral -= mp.digamma(1)
                    return mp.sech(mp.pi*r)*mp.exp(2j*r*sigma)*spectral
                spectral = mp.quad(integrand, [-mp.inf, -3, 0, 3, mp.inf])/mp.sech(sigma)
                if order == 0:
                    coordinate = mp.log(scalar_u if sign == 1 else 1-scalar_u)
                elif sign == 1:
                    coordinate = (-1)**(order+1)*mp.quad(
                        lambda xx: mp.log((1-scalar_u)*xx/(scalar_u*(1-xx)))**order/(xx-scalar_u),
                        [scalar_u, (scalar_u+1)/2, 1])
                else:
                    coordinate = (-1)**(order+1)*mp.quad(
                        lambda xx: mp.log(scalar_u*(1-xx)/((1-scalar_u)*xx))**order/(scalar_u-xx),
                        [0, scalar_u/2, scalar_u])
                error = abs(spectral-coordinate)
                assert error < mp.mpf("1e-28"), (scalar_u, order, sign, error)
                checks.append({"u": str(scalar_u), "order": order, "sign": sign,
                               "absolute_error": str(error)})
    output = {
        "scope": "Mathematical scalar multiplier kernel certificate; physical terminal assumptions not checked",
        "jacobian": {name: str(expected[name]) for name in expected},
        "spectral_action_check": checks,
        "exact_assertion_count": 4,
        "numerical_assertion_count": len(checks),
        "tolerance": "1e-28",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps({"output": str(target), "checks": "passed",
                      "max_error": str(max(mp.mpf(c["absolute_error"]) for c in checks))}))


if __name__ == "__main__":
    main()
