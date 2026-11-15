# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact Newton scales and negative-sector fronts of all NMHV divisors."""

from fractions import Fraction
from pathlib import Path
import json
import sympy as sp

u, v, eps, tau, T = sp.symbols("u v eps tau T")


def balances(support):
    candidate = {
        Fraction(p - m, n - q)
        for m, n in support for p, q in support if n != q
    }
    result = []
    for value in sorted(candidate):
        weights = [Fraction(m) + value * n for m, n in support]
        if weights.count(min(weights)) > 1:
            result.append(value)
    return result


def front(terms, scale):
    valuation = min(Fraction(m) + scale * n for (m, n), _ in terms)
    coefficient = sp.factor(sum(
        (-1)**m * c * T**n for (m, n), c in terms
        if Fraction(m) + scale * n == valuation
    ))
    return valuation, coefficient


def corner(terms, first, second):
    powers = [(first(m, n), second(m, n)) for (m, n), _ in terms]
    least = tuple(min(pair[i] for pair in powers) for i in range(2))
    coefficient = sp.factor(sum(
        (-1)**m * c for ((m, n), c), pair in zip(terms, powers) if pair == least
    ))
    return {"monomial_order": list(least), "unit": str(coefficient), "nonzero": coefficient != 0}


def main():
    directory = Path(__file__).resolve().parent
    norm = json.loads((directory / "qbar-nmhv-divisor.json").read_text())
    root = json.loads((directory / "qbar-nmhv-root-divisor.json").read_text())
    incidence = json.loads((directory / "qbar-nmhv-norm.json").read_text())
    active_divisors = {j for row in incidence if row["active_original_letter"] for j in row["divisor_index"]}
    raw = list(dict.fromkeys(norm + root))
    expressions = [sp.sympify(s.replace("^", "**"), locals={
        "u": u, "v": v, "eps": eps, "tau": tau
    }) for s in raw]
    records = []
    all_scale = set()
    for expression in expressions:
        terms = sp.Poly(expression, eps, tau).terms()
        scale = balances([power for power, _ in terms])
        all_scale.update(scale)
        records.append({
            "divisor": str(expression),
            "source": "norm_and_root" if raw[len(records)] in norm and raw[len(records)] in root
                else "norm" if raw[len(records)] in norm else "root",
            "balance": list(map(str, scale)),
            "active_norm": len(records) + 1 in active_divisors,
            "terms": terms,
        })
    fronts = {}
    for scale in sorted(all_scale):
        factors = set()
        table = []
        for row in records:
            valuation, coefficient = front(row["terms"], scale)
            for factor, _ in sp.factor_list(coefficient, T)[1]:
                if factor.has(T):
                    factors.add(str(sp.Poly(factor, T).monic().as_expr()))
            table.append({"valuation": str(valuation), "coefficient": str(coefficient)})
        fronts[str(scale)] = {"longitudinal_factor": sorted(factors), "divisor_front": table}
        print("scale", str(scale), "factors", sorted(factors), flush=True)
    corners = {
        "deep_left": ("eps=-x, tau=x**2*y", lambda m, n: m + 2*n, lambda m, n: n),
        "left_overlap_2_1": ("eps=-x*y, tau=x*y**2", lambda m, n: m + n, lambda m, n: m + 2*n),
        "left_overlap_1_0": ("eps=-x*y, tau=y", lambda m, n: m, lambda m, n: m + n),
        "right_overlap_0_minus1": ("eps=-x*y, tau=1/x", lambda m, n: m - n, lambda m, n: m),
        "deep_right": ("eps=-x, tau=1/(x*y)", lambda m, n: m - n, lambda m, n: -n),
    }
    corner_data = {}
    for name, (substitution, first, second) in corners.items():
        table = [corner(row["terms"], first, second) for row in records]
        unit_factors = sorted({str(factor) for row in table
                               for factor, _ in sp.factor_list(sp.sympify(row["unit"]), u, v)[1]})
        corner_data[name] = {"substitution": substitution, "divisor": table,
                             "all_unit_nonzero": all(row["nonzero"] for row in table),
                             "external_unit_factor": unit_factors}
        print(name, "all_unit_nonzero", corner_data[name]["all_unit_nonzero"], flush=True)
    for row in records:
        del row["terms"]
    output = {
        "scope": "All 88 retained alphabet letters, norms of 124 arguments, five root squares",
        "negative_sector": "eps=-h, tau=h**scale*T, h>0, T>0",
        "norm_divisor_count": len(norm), "root_divisor_count": len(root),
        "union_divisor_count": len(raw), "balance": list(map(str, sorted(all_scale))),
        "active_norm_divisor_count": len(active_divisors),
        "divisor": records, "front": fronts, "corner": corner_data,
    }
    (directory / "qbar-nmhv-divisor-balance.json").write_text(json.dumps(output, indent=2) + "\n")
    print({k: output[k] for k in ("norm_divisor_count", "root_divisor_count", "union_divisor_count", "balance")})


if __name__ == "__main__":
    main()
