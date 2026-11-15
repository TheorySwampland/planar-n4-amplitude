# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact finite certificates for the twist-four Born divisor analysis.

The attachment kernels below are normalization-stripped rational factors.
They certify allowed divisors, not physical relative channel coefficients.
"""

from pathlib import Path
import hashlib
import json

import sympy as sp


def main():
    r, s, t = sp.symbols("r s t", real=True)
    A, q, v, u = sp.symbols("A q v u", positive=True)
    I = sp.I
    kernels = {
        "gluon": t**2 / ((t-r)**2 + sp.Rational(1, 4)),
        "fermion": t**2*(4*(r-t)**2+22)
        / (((r-t)**2+1)*((r-t)**2+4)),
        "scalar": t**2*(-2*(t-r)*(t-s)-sp.Rational(21, 2))
        / (((t-r)**2+sp.Rational(9, 4))*((t-s)**2+sp.Rational(9, 4))),
    }
    poles = {
        "gluon": [r-I/2],
        "fermion": [r-I, r-2*I],
        "scalar": [r-3*I/2, s-3*I/2],
    }
    residue_sums = {}
    for name, f in kernels.items():
        total = 0
        for pole in poles[name]:
            total += sp.cancel((t-pole)*f).subs(t, pole)
        residue_sums[name] = sp.factor(I*total)
    assert sp.simplify(residue_sums["gluon"]+(r-I/2)**2) == 0
    assert sp.simplify(residue_sums["fermion"]+sp.Rational(5, 2)*r**2-4*I*r-1) == 0
    scalar_den = sp.factor(sp.denom(residue_sums["scalar"]))
    assert sp.simplify(scalar_den-2*((r-s)**2+9)) == 0
    inverse_t = sp.symbols("inverse_t")
    infinity_polynomial = {
        name: sp.series(f.subs(t, 1/inverse_t), inverse_t, 0, 2).removeO()
        for name, f in kernels.items()
    }

    # The n=1,2,3 relative propagators all have the same coordinate poles.
    x, y, z = sp.symbols("x y z")
    d1 = 1-x+x*z
    d2 = y+(1-y)*z
    resultant = sp.factor(sp.resultant(d1, d2, z))
    assert resultant == x+y-1
    seed_den = sp.prod(((r-s)**2+n*n) for n in (1, 2, 3))
    assert sp.degree(sp.gcd(seed_den, sp.diff(seed_den, r)), r) == 0

    # Independently expand the one-loop dilogarithm formula.
    # For Li_2(-z(q)), use d/dz Li_2(-z)=-log(1+z)/z.
    w1_prime = 2*(-sp.log(1+A+q)/(A+q)
        -sp.log(1+q+(1+q)**2/A)/(q+(1+q)**2/A)*(1+2*(1+q)/A)
        +sp.log(1+q)/q)
    C2 = 2*(1-sp.log(A)/A-(A+2+1/A)*sp.log(1+1/A))
    C4 = (A**2+4*A+2+A**-2)*sp.log(1+A) \
        -(A**2+4*A+2)*sp.log(A)-A-sp.Rational(7, 2)-1/A
    raw_C2 = sp.limit(w1_prime, q, 0)
    raw_C4 = sp.limit(sp.diff(w1_prime, q), q, 0)/2
    assert sp.simplify(sp.expand_log(raw_C2-C2, force=True)) == 0
    assert sp.simplify(sp.expand_log(raw_C4-C4, force=True)) == 0

    # The fixed-u map, keeping B(A) symbolic, determines twist mixing.
    A0 = (1-u)/u
    Aexact = 1/u-1-v/(1-v)
    assert sp.simplify(Aexact-(1-u-v)/(u*(1-v))) == 0
    map_series = sp.series(Aexact, v, 0, 3).removeO()
    B0, B1, C0 = sp.symbols("B0 B1 C0")
    jet = sp.series(v/(1-v)*(B0+B1*(Aexact-A0))
                    +(v/(1-v))**2*C0, v, 0, 3).removeO().expand()
    assert jet.coeff(v, 2) == B0-B1+C0

    sources = []
    base = Path(__file__).resolve().parent
    for source in (
        "arxiv-2105.13367v2/paperII.tex",
        "arxiv-2112.10569v2/paperIII.tex",
        "arxiv-1402.3307v1/2pt.tex",
        "arxiv-1508.02987v2/Second-paper-v4.tex",
        "arxiv-1606.00423v1/resumhex_final.tex",
    ):
        path = base / "source" / source
        sources.append({"path": str(path.relative_to(base)),
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    out = {
        "scope": "Twist-four Born divisor certificate; attachment normalization is not fixed here",
        "rational_attachment_kernel": {k: str(f) for k, f in kernels.items()},
        "i_times_lower_residue_sum": {k: str(f) for k, f in residue_sums.items()},
        "small_contour_infinity_expansion": {k: str(f) for k, f in infinity_polynomial.items()},
        "scalar_new_relative_divisor": str(scalar_den/2),
        "scalar_seed_relative_rates": [1, 2, 3],
        "coordinate_seed_resultant": str(resultant),
        "one_loop_T2": str(C2),
        "one_loop_T4": str(C4),
        "one_loop_T4_at_A1": str(sp.simplify(C4.subs(A, 1))),
        "fixed_u_A_series": str(map_series),
        "fixed_u_v2_coefficient": str(jet.coeff(v, 2)),
        "assertion_count": 9,
        "source": sources,
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"certificate": str(target), "assertions": "passed",
                      "new_scalar_divisor": str(scalar_den/2)}))


if __name__ == "__main__":
    main()
