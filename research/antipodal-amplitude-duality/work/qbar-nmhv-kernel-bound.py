# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Rational-measure inputs to the NMHV uniform endpoint estimate.

This computes the previously unneeded deep-left h**2 measure and enumerates
all finite-regulator longitudinal poles. It does not rerun a source symbol.
"""

import json
from pathlib import Path

import sympy as sp


eps, tau, u, v, h, T = sp.symbols("eps tau u v h T")


def leading(expression):
    expression = sp.cancel(expression)
    if expression == 0:
        return {"power": None, "coefficient": "0"}
    numerator, denominator = sp.fraction(expression)
    pn, pd = sp.Poly(numerator, h), sp.Poly(denominator, h)
    an = min(m[0] for m, _ in pn.terms())
    ad = min(m[0] for m, _ in pd.terms())
    coefficient = sp.factor(pn.coeff_monomial(h**an) / pd.coeff_monomial(h**ad))
    return {"power": an-ad, "coefficient": str(coefficient)}


def main():
    directory = Path(__file__).resolve().parent
    raw = json.loads((directory / "qbar-endpoint-exact.json").read_text())
    data = {key: [sp.sympify(value.replace("^", "**")) for value in values]
            for key, values in raw.items()}
    factors = set()
    for key in ("ordinary", "boundary", "triangle_trace"):
        for value in data[key]:
            for factor, power in sp.factor_list(sp.denom(value), eps, tau, u, v)[1]:
                if factor.has(tau):
                    assert power == 1
                    factors.add(factor)
    even = [sp.factor(eps**2*(a-b)) for a, b in zip(data["ordinary"], data["boundary"])]
    odd = [sp.factor(eps**2*(a+b)) for a, b in zip(data["ordinary"], data["boundary"])]
    # r_2 and r_1 have nonzero left limits; their corrections cannot change
    # the first nonzero h power of the normalized triangle measure.
    triangle = [eps**2*data["triangle_trace"][0]/(1-u),
                eps**2*data["triangle_trace"][1]/(u+v)]
    kernel = {**{f"even{i+1}": item for i, item in enumerate(even)},
              **{f"odd{i+1}": item for i, item in enumerate(odd[:3])},
              **{f"triangle{i+1}": item for i, item in enumerate(triangle)}}
    deep = {name: leading(value.subs({eps: -h, tau: h**2*T})*h**2)
            for name, value in kernel.items()}
    assert all(item["power"] is None or item["power"] >= 1 for item in deep.values())
    poles = []
    for factor in sorted(factors, key=str):
        degree = int(sp.degree(factor, tau))
        item = {"factor": str(factor), "degree_tau": degree}
        if degree == 1:
            root = sp.factor(-factor.subs(tau, 0)/sp.diff(factor, tau))
            item["exact_root"] = str(root)
            item["negative_regulator_root_leading"] = leading(root.subs(eps, -h))
        else:
            # The quadratic has one root at -h/(1-u), one at (1-u)/(hv).
            item["negative_left_front"] = leading(factor.subs({eps: -h, tau: h*T}))
            item["negative_right_front"] = leading(factor.subs({eps: -h, tau: T/h}))
        poles.append(item)
    w = 1-u-v
    collision = [u/(1-v), u+v, sp.Integer(1), 1/(u+v), (1-u)/v]
    gap = [sp.factor(b-a) for a, b in zip(collision, collision[1:])]
    expected = [v*w/(1-v), w, w/(u+v), u*w/(v*(u+v))]
    assert all(sp.cancel(a-b) == 0 for a, b in zip(gap, expected))
    output = {
        "scope": "New rational-measure inputs for the finite-order uniform NMHV estimate",
        "longitudinal_denominator_factor": poles,
        "deep_left_tau_h2_measure": deep,
        "negative_right_ordered_collision": list(map(str, collision)),
        "negative_right_positive_gap": list(map(str, gap)),
        "triangle_root_note": "r1 and r2 stay uniformly nonzero near eps=0 on the compactified positive ray; see qbar-nmhv-uniform.md",
    }
    (directory / "qbar-nmhv-kernel-bound.json").write_text(json.dumps(output, indent=2)+"\n")
    print({"longitudinal_denominator_factors": len(poles),
           "deep_left_nonzero_measure_powers": sorted({item["power"] for item in deep.values() if item["power"] is not None}),
           "right_collision_gaps": list(map(str, gap))})


if __name__ == "__main__":
    main()
