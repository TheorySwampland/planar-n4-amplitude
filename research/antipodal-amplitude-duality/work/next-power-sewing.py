# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact normalization certificate for the next-power highest-length sewing.

The all-k argument uses the separate bulk-kernel and j=3 contour proofs.
The scalar Born sign remains the one-loop-calibrated conditional input.
"""

from pathlib import Path
import json

import sympy as sp


def main():
    A, u = sp.symbols("A u", positive=True)
    contact = sp.symbols("contact")
    D = lambda f: A*sp.diff(f, A)
    M = (A**2+A**-2+4*A+2)/4
    old_fermion = sp.Integer(1)
    old_gluon = (A+A**-1)/2
    I3 = 2*(A**2+1+A**-2)
    delta_F = -(D(D(old_gluon))+2*D(old_gluon)+old_gluon)/2
    delta_psi = -5*D(D(old_fermion))/16-D(old_fermion)-old_fermion/2
    delta_bound = -D(D(I3))/32
    assert sp.simplify(delta_F+A) == 0
    assert delta_psi == -sp.Rational(1, 2)
    assert sp.simplify(delta_bound+(A**2+A**-2)/4) == 0
    delta_total = sp.factor(delta_F+delta_psi+delta_bound)
    assert sp.simplify(delta_total+M) == 0

    # Endpoint = -contact for every positive moment from the existing theorem.
    word = sp.symbols("completed_word")
    coordinate = -M*(word+contact)
    physical = coordinate-delta_total*contact
    assert sp.simplify(physical+M*word) == 0

    alpha = (A+1)**2/(2*A)
    fixed_jet = sp.factor(-M+alpha-sp.diff(alpha, A))
    target_A = (1-A)*(1+A)**3/(4*A**2)
    assert sp.simplify(fixed_jet-target_A) == 0
    target_u = sp.factor(fixed_jet.subs(A, (1-u)/u))
    assert sp.simplify(target_u-(2*u-1)/(4*u**2*(1-u)**2)) == 0
    relative = sp.factor((fixed_jet/alpha).subs(A, (1-u)/u))
    assert sp.simplify(relative-(2*u-1)/(2*u*(1-u))) == 0

    out = {
        "scope": "All positive moments at highest iterated length; scalar sign calibrated at one loop",
        "M": str(M),
        "coordinate_minus_physical_contact_prefactor": {
            "gluon_attachment": str(sp.factor(delta_F)),
            "fermion_attachment": str(delta_psi),
            "bound_pair": str(sp.factor(delta_bound)),
            "total": str(delta_total),
        },
        "endpoint_cancellation": "physical = -M * completed_word",
        "genuine_T4_moment_prefactor": str(-M),
        "fixed_u_v2_moment_prefactor_in_A": str(fixed_jet),
        "fixed_u_v2_moment_prefactor_in_u": str(target_u),
        "ratio_to_first_power_highest_length": str(relative),
        "exact_assertion_count": 8,
        "separate_proof": ["next-power-scalar-kernel.md", "next-power-bound-kernel.md",
                           "leading-log-sewing.md", "bfkl-endpoint-contact.md"],
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"certificate": str(target), "checks": "passed",
                      "fixed_u_v2": str(target_u)}))


if __name__ == "__main__":
    main()
