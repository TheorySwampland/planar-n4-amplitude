# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Certify the localized charge-two Born seed and its energy evolution."""

from pathlib import Path
import hashlib
import json

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
A = sp.symbols("A", positive=True)
r = sp.symbols("r", real=True)
t = sp.symbols("t", real=True)
seed = A**2 * ((A**2 + 1) * sp.log(A) - (A**2 - 1)) / (A**2 - 1)**3
fermion = -2 * (A**2 + 1) * sp.log(A) / (A**2 - 1)
derived = -A * sp.diff(A * sp.diff(fermion, A), A) / 16
assert sp.simplify(derived - seed) == 0
seed_limit = sp.limit(seed, A, 1)
assert seed_limit == sp.Rational(1, 12)
assert sp.simplify(seed.subs(A, 1/A) - seed) == 0

# Gamma recurrence plus the reflection formulas at half/integer shift.
density_a1 = -sp.pi**2 / sp.cosh(sp.pi*r)**2
density_a2 = sp.pi**2 * r**2 / (2 * sp.sinh(sp.pi*r)**2)
assert sp.simplify(density_a2 / (2*sp.pi**2/sp.sinh(sp.pi*r)**2) - r**2/4) == 0

mp.mp.dps = 45
near_zero = sp.series(sp.csch(t)**2 * (t*sp.coth(t)-1)/4, t, 0, 14).removeO()
series_eval = sp.lambdify(t, near_zero, "mpmath")


def p2(x):
    tx = mp.log(x)
    if abs(tx) < mp.mpf("0.001"):
        return series_eval(tx)
    return (tx*mp.coth(tx)-1)/(4*mp.sinh(tx)**2)


def rho2(x):
    if x == 0:
        return mp.mpf("0.5")
    return mp.pi**2 * x**2/(2*mp.sinh(mp.pi*x)**2)


def energy(x):
    return 2*(mp.digamma(2+1j*x)+mp.digamma(2-1j*x)-2*mp.digamma(1)).real


def moment(x, k):
    return mp.quad(lambda q: rho2(q)*mp.cos(2*q*mp.log(x))*(energy(q)/2)**k/mp.pi,
                   [0, 1, 3, 8, mp.inf])


def evolved(x):
    return mp.quad(lambda z: 4*z/(1-z*z)*(p2(x)-z*z*(p2(x/z)+p2(x*z))/2),
                   [0, mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("0.75"), 1])


samples = []
for value in [mp.mpf("1"), mp.mpf("2"), mp.mpf("3")]:
    direct0, direct1, coordinate1 = moment(value, 0), moment(value, 1), evolved(value)
    error0, error1 = abs(direct0-p2(value)), abs(direct1-coordinate1)
    assert error0 < mp.mpf("1e-35")
    assert error1 < mp.mpf("1e-35")
    samples.append({"A": str(value), "seed": mp.nstr(direct0, 35),
                    "first_moment": mp.nstr(direct1, 35),
                    "seed_error": mp.nstr(error0, 5), "evolution_error": mp.nstr(error1, 5)})

gamma_samples = []
for a in [1, 2]:
    q = mp.mpf("0.37")
    gam = mp.gamma(mp.mpf(a)/2+1j*q)*mp.gamma(mp.mpf(a)/2-1j*q)
    full = (-1)**a*gam**2/(mp.gamma(a)*mp.gamma(a+1))
    expected = -mp.pi**2/mp.cosh(mp.pi*q)**2 if a == 1 else rho2(q)
    err = abs(full-expected)
    assert err < mp.mpf("1e-40")
    gamma_samples.append({"a": a, "r": str(q), "error": mp.nstr(err, 5)})

certificate = {
    "scope": "Conditional Born gluon-bound-state pair sector; not complete twist four",
    "exact_seed_identity": "P2 = -(A d/dA)^2 Ppsi_FP / 16",
    "seed": str(seed), "seed_at_A_1": str(seed_limit),
    "density_a1": str(density_a1), "density_a2": str(density_a2),
    "alphabet": ["A", "1-A", "1+A"],
    "moment_kernel": "J_(1+a/2) P = 4 integral_0^1 z/(1-z^2) [P(A)-z^a(P(A/z)+P(Az))/2] dz",
    "gamma_reduction_samples": gamma_samples, "quadrature_samples": samples,
}
(HERE / "bound-pair-leading-log.json").write_text(json.dumps(certificate, indent=2)+"\n")

source = HERE / "source" / "arxiv-1407.1736v1"
provenance = {
    "source": "https://arxiv.org/src/1407.1736v1",
    "retrieved": "2026-11-15",
    "scope": "Bound-state measure, pentagon, and one-loop energy from Appendix A.3; factorized creation formula",
    "sha256": hashlib.sha256((source/"source.tar").read_bytes()).hexdigest(),
    "extracted": {name: hashlib.sha256((source/name).read_bytes()).hexdigest()
                  for name in ["GluonPaper.tex", "expansions.txt"]},
}
(source / "provenance.json").write_text(json.dumps(provenance, indent=2)+"\n")
print(json.dumps({"exact_identity": True, "regular_limit": str(seed_limit), "samples": samples}, indent=2))
