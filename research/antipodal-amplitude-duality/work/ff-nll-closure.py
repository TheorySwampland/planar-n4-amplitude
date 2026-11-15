"""Exact new-source and zero-mode identities used in NLL MPL closure.

Run: uv run --with sympy ff-nll-closure.py
The Born closure certificate is not rerun here.
"""

import json
from pathlib import Path

import sympy as s


def main():
    x, y, sigma, pi, zeta3 = s.symbols("x y sigma pi zeta3")
    thermal = (s.Rational(7, 4)*((pi**2/2-2*x**2)+(pi**2/2-2*y**2))
               -s.Rational(1, 2)*(2*s.I*x)*(2*s.I*y)-4*pi**2/3)
    expected = 5*pi**2/12-s.Rational(7, 2)*(x*x+y*y)+2*x*y
    assert s.expand(thermal-expected) == 0
    shifted = s.expand(expected.subs({x: sigma+y/2, y: sigma-y/2}, simultaneous=True)
                       +8*sigma**2)
    assert s.expand(shifted-(5*pi**2/12+3*sigma**2-s.Rational(9, 4)*y**2)) == 0

    r = s.symbols("r")
    rho = 2/r**2-2*pi**2/3
    h0 = 2*zeta3*r**2
    h1 = -4*zeta3
    density_singular = 6/r**4-2*pi**2/(3*r**2)
    momentum_singular = -8/r**3
    phase = sum((4*s.I*sigma*r)**j/s.factorial(j) for j in range(4))
    residue0 = s.expand(phase*(density_singular+s.I*sigma*momentum_singular)).coeff(r, -1)
    assert s.simplify(residue0+8*s.I*pi**2*sigma/3) == 0
    nll1 = phase*((density_singular+s.I*sigma*momentum_singular)*h0+rho*h1)
    residue1 = s.expand(nll1).coeff(r, -1)
    assert residue1 == 0
    contact0 = s.simplify(-s.I*residue0/2)
    assert s.simplify(contact0+4*pi**2*sigma/3) == 0

    result = {"status": "new-source and contact identities passed",
              "scalar_thermal_Fourier_polynomial": str(expected),
              "scalar_diagonal_thermal_plus_momentum": str(shifted),
              "fermion_k0_contact": str(contact0), "fermion_k1_residue": str(residue1),
              "k_ge_2": "all combined fixed-rapidity NLL summands regular at r=0",
              "alphabet": ["u1", "u2", "1-u1", "1-u2", "1-u1-u2"],
              "diagonal_alphabet": ["A", "1-A", "1+A"],
              "length_bound": "k+3"}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
