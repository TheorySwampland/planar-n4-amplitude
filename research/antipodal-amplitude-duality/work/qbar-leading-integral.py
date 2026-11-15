# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.3.0"]
# ///
"""One bounded quadrature check of the highest-regulator-log primitive.

The integrand is the fixed-longitudinal symbol representative, not a complete
finite-regulator QFT source.
"""

import json
from pathlib import Path

import mpmath as mp


def h(z):
    p, q = mp.log(z), mp.log1p(z)
    return p*p - 8*p*q + 8*q*q


def j(z):
    return -mp.log(z)**2 - 4*mp.polylog(2, -z)


def primitive(t):
    # Exact reflection avoids large cancellations for positive t.
    if t > 0:
        return primitive(-t) - 2*mp.pi**2*t/3
    z = mp.exp(t)
    q = mp.log1p(z)
    return (
        2*t*t*q - 8*t*q*q + mp.mpf(16)*q**3/3
        - 4*t*mp.polylog(2, -z) + 8*mp.polylog(3, -z)
    )


def original_log_integrand(t, u, v):
    tau = mp.exp(t)
    w, s = 1-u-v, 1-u
    triangle = 4*(
        -mp.log(u)*t + mp.polylog(2, -tau/u) - mp.polylog(2, -u*tau)
    )
    return (
        (tau-u)/(s*v*(tau+u))*h(tau/u)
        - j(tau/u)/(v*w)
        + (u*tau-1)/(s*w*(1+u*tau))*h(u*tau)
        - triangle/(s*w)
    )


def main():
    mp.mp.dps = 60
    u, v = mp.mpf(1)/5, mp.mpf(1)/3
    w, s = 1-u-v, 1-u
    a, b = mp.mpf("1e-5"), mp.mpf("1e5")
    U = mp.log(u)
    A, B = 1/(s*v), 1/(s*w)
    endpoints = [mp.log(a), U, mp.mpf(0), -U, mp.log(b)]
    direct = mp.quad(lambda t: original_log_integrand(t, u, v), endpoints)
    formula = A*(primitive(mp.log(b)-U)-primitive(mp.log(a)-U))
    formula += B*(primitive(mp.log(b)+U)-primitive(mp.log(a)+U))
    asymptotic = -2*mp.pi**2*(A+B)*mp.log(b)/3 + 2*mp.pi**2*(A-B)*U/3
    error = abs(direct-formula)
    if error > mp.mpf("1e-45"):
        raise ValueError(f"Primitive mismatch: {error}")
    result = {
        "scope": "Chosen maximal-symbol representatives on finite tau cutoffs",
        "u": "1/5", "v": "1/3", "a": "1e-5", "b": "1e5",
        "precision_digits": mp.mp.dps,
        "original_kernel_quadrature": mp.nstr(direct, 50),
        "primitive_endpoint_value": mp.nstr(formula, 50),
        "absolute_difference": mp.nstr(error, 10),
        "asymptotic_polynomial": mp.nstr(asymptotic, 50),
        "finite_cutoff_remainder": mp.nstr(formula-asymptotic, 25),
        "maximal_weight_three_endpoint_symbol": "0",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
