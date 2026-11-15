# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Normalize the scalar residue shape and check the four-channel seed.

The scalar overall convention sign is explicitly not derived by this script.
The one-loop aggregate distinguishes its two choices; no coefficients are fit.
"""

from pathlib import Path
import hashlib
import json

import mpmath as mp
import sympy as sp


def main():
    r, s, t = sp.symbols("r s t", real=True)
    A = sp.symbols("A", positive=True)
    I = sp.I
    N = -2*(t-r)*(t-s)-sp.Rational(21, 2)
    Q = ((t-r)**2+sp.Rational(9, 4))*((t-s)**2+sp.Rational(9, 4))
    qphi = t**2*N/Q
    poles = [r-3*I/2, s-3*I/2]
    res = I*sum(sp.cancel((t-p)*qphi).subs(t, p) for p in poles)
    Rphi = -sp.Rational(1, 2)-I*(r+s)+5*(r+s)**2/(2*((r-s)**2+9))
    assert sp.cancel(res-Rphi) == 0
    repeated = I*sp.residue(qphi.subs(s, r), t, r-3*I/2)
    assert sp.simplify(repeated-Rphi.subs(s, r)) == 0

    d = sp.symbols("d", real=True)
    relative = -12/((d*d+1)*(d*d+4)*(d*d+9))
    partial = -sp.Rational(1, 2)/(d*d+1)+sp.Rational(4, 5)/(d*d+4)-sp.Rational(3, 10)/(d*d+9)
    assert sp.cancel(relative-partial) == 0

    # Closed formulas for the diagonal relative-Green seed, n = 1, 2, 3.
    la, lp = sp.log(A), sp.log(1+A)
    def jp(n):
        return sum((-A)**j/sp.Rational(n-j) for j in range(n))+(-A)**n*(lp-la)
    def jm(n):
        return sum((-1/A)**j/sp.Rational(n-j) for j in range(n))+(-1/A)**n*lp
    Sn = {n: A*(jp(n)-jm(n))/(n*(1-A*A)) for n in (1, 2, 3)}
    S0 = -4*Sn[1]+4*Sn[2]
    S9 = -Sn[1]/2+sp.Rational(4, 5)*Sn[2]-sp.Rational(3, 10)*Sn[3]
    D = lambda f: A*sp.diff(f, A)
    Dphi = -S0/2-D(S0)-sp.Rational(5, 2)*D(D(S9))
    PF = -2*A*la/(A*A-1)
    Ppsi = -4*la/(A*A-1)
    P2 = A*A*((A*A+1)*la-(A*A-1))/(A*A-1)**3
    DF = 4*P2/A
    Dpsi = -(5*D(D(Ppsi))/16+D(Ppsi)+Ppsi/2)
    C0 = (A*A+4*A+2+A**-2)*lp-(A*A+4*A+2)*la-A-sp.Rational(7, 2)-1/A
    combined = sp.cancel(sp.together(P2+DF+Dpsi+Dphi-C0))
    assert combined == 0
    # The other scalar convention is explicitly tested, not silently discarded.
    opposite = sp.factor(sp.together(P2+DF+Dpsi-Dphi-C0))
    assert sp.cancel(opposite+2*Dphi) == 0

    mp.mp.dps = 40
    scalar_contours = []
    for rv, sv, radius in [(mp.mpf("0.4"), mp.mpf("-0.7"), mp.mpf(4)),
                           (mp.mpf("0.4"), mp.mpf("-0.7"), mp.mpf(8))]:
        eps = mp.mpf("0.1")
        def f(z):
            return z*z*(-2*(z-rv)*(z-sv)-mp.mpf("10.5"))/(((z-rv)**2+mp.mpf("2.25"))*((z-sv)**2+mp.mpf("2.25")))
        # CCW lower half-circle: top right -> top left -> bottom -> top right.
        line = mp.quad(lambda xx: f(xx-1j*eps), [radius, 0, -radius])
        arc = mp.quad(lambda th: f(-1j*eps+radius*mp.exp(1j*th))*1j*radius*mp.exp(1j*th),
                      [-mp.pi, -mp.pi/2, 0])
        value = (line+arc)/(2*mp.pi)
        exact = -mp.mpf("0.5")-1j*(rv+sv)+5*(rv+sv)**2/(2*((rv-sv)**2+9))
        error = abs(value-exact)
        assert error < mp.mpf("1e-32")
        scalar_contours.append({"r": str(rv), "s": str(sv), "radius": str(radius),
                                "absolute_error": str(error)})

    base = Path(__file__).resolve().parent
    sources = ["source/arxiv-2105.13367v2/paperII.tex",
               "source/arxiv-2112.10569v2/paperIII.tex",
               "source/arxiv-1402.3307v1/2pt.tex",
               "source/arxiv-1607.06555v3/tensorP.tex"]
    out = {
        "scope": "Two independently normalized localized seeds; scalar overall creation convention unresolved",
        "scalar_residue_shape": str(Rphi),
        "relative_partial_fraction": str(partial),
        "diagonal_Green_seed": {str(n): str(v) for n, v in Sn.items()},
        "scalar_seed": "-S0/2 - D(S0) - 5 D^2(S9)/2",
        "aggregate_for_scalar_plus_residue": str(combined),
        "aggregate_for_opposite_scalar_sign": "-2 D_phi",
        "scalar_closed_contour": scalar_contours,
        "normalization_at_A1": {"bound_pair": "1/12", "gluon_attachment": "1/3",
                                 "fermion_attachment": "-7/12", "scalar_candidate": "8 log(2)-16/3",
                                 "aggregate": "8 log(2)-11/2"},
        "exact_assertion_count": 5,
        "source": [{"path": n, "sha256": hashlib.sha256((base/n).read_bytes()).hexdigest()} for n in sources],
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"certificate": str(target), "checks": "passed",
                      "scalar_sign": "selected by aggregate check, not independently fixed by this script"}))


if __name__ == "__main__":
    main()
