"""Numerically compare the full NLL source at two loops with the independent jet.

Run: uv run --with scipy --with numpy --with mpmath ff-nll-two-loop.py
The fermion coefficient is integrated above its zero-mode pole.
"""

import json
from pathlib import Path

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import digamma


def main():
    nodes, weights = leggauss(700)
    nodes *= 8
    weights *= 8/(2*np.pi)

    def energy(r, spin):
        return digamma(spin+1j*r)+digamma(spin-1j*r)-2*digamma(1.)

    r, s = nodes[:, None], nodes[None, :]
    tr, ts = np.tanh(np.pi*r), np.tanh(np.pi*s)
    rho = -12*np.pi**2/(np.cosh(np.pi*r)*np.cosh(np.pi*s)
                       *((r-s)**2+1)*((r-s)**2+4))
    h = (energy(r, .5)+energy(s, .5))/2
    bphi = -h*h+np.pi**2*(1.75*(tr*tr+ts*ts)-.5*tr*ts-4/3)
    result = []
    for sigma in (0., .3, .7, 1.1):
        values = {}
        values["scalar"] = np.einsum(
            "i,j,ij->", weights, weights,
            rho*np.exp(2j*(r+s)*sigma)*(bphi-2j*np.pi*sigma*(tr+ts)))
        for name, rapidity, spin, sign, thermal in (
            ("fermion", nodes+.25j, 1, 2, 1/np.tanh(np.pi*(nodes+.25j))),
            ("gluon", nodes, 1.5, -1, np.tanh(np.pi*nodes)),
        ):
            denominator = (np.sinh(np.pi*rapidity)**2 if name == "fermion"
                           else np.cosh(np.pi*rapidity)**2)
            density = sign*np.pi**2/denominator
            correction = -energy(rapidity, spin)**2+3*np.pi**2*thermal**2-4*np.pi**2/3
            values[name] = np.sum(weights*density*np.exp(4j*rapidity*sigma)
                                  *(correction-4j*np.pi*sigma*thermal))

        u = 1/(1+mp.exp(2*sigma))
        b = 1-u
        w1 = 2*(1-2*sigma*mp.exp(-2*sigma)
                -4*mp.cosh(sigma)**2*mp.log(1+mp.exp(-2*sigma)))
        c1 = 4*(mp.log(b)+u)*(mp.log(u)+b)/(u*b)
        remainder = -c1-8+8*mp.zeta(2)+8*(mp.polylog(3, u)+mp.polylog(3, b)-mp.zeta(3))/(u*b)
        expected = float(remainder-mp.pi**2*w1/3)
        total = sum(values.values())
        error = abs(total-expected)
        assert error < 1e-9
        result.append({"sigma": sigma, "channel": {k: float(v.real) for k, v in values.items()},
                       "total": float(total.real), "expected": expected,
                       "absolute_error": float(error)})
    output = {"quadrature": {"nodes": 700, "range": [-8, 8], "fermion_imaginary_shift": .25},
              "status": "four full-function points agree", "result": result,
              "scope": "numerical validation at two loops, not an all-order proof"}
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
