# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact divisor corner test at the two unsuppressed positive left poles."""

from pathlib import Path
from collections import defaultdict
import json
import sympy as sp

u, v, eps, tau, h, Y, T = sp.symbols("u v eps tau h Y T")


def translated(terms, center, step):
    coefficients = defaultdict(lambda: 0)
    for (m, n), coefficient in terms:
        for k in range(n + 1):
            coefficients[m+n+step*k] += coefficient * sp.binomial(n, k) * center**(n-k) * T**k
    return {power: sp.factor(value) for power, value in coefficients.items() if value != 0}


def external_factor(values):
    return sorted({str(factor) for value in values
                   for half in sp.fraction(sp.factor(sp.sympify(value)))
                   for factor, _ in sp.factor_list(half, u, v)[1]})


def main():
    directory = Path(__file__).resolve().parent
    raw = json.loads((directory / "qbar-nmhv-divisor-balance.json").read_text())
    output = {"physical": [], "spurious": []}
    for index, record in enumerate(raw["divisor"]):
        expression = sp.sympify(record["divisor"])
        terms = sp.Poly(expression, eps, tau).terms()
        physical = translated(terms, (u+v)/v, 0)
        physical = {power: value for power, value in physical.items() if value != 0}
        hp = min(physical)
        yp = min(min(monomial[0] for monomial, _ in sp.Poly(value, T).terms()) for value in physical.values())
        unit = sp.factor(sp.Poly(physical[hp], T).coeff_monomial(T**yp))
        physical_record = {"divisor_index": index+1, "h_order": hp, "Y_order": yp,
                           "corner_unit": str(unit), "leading_factor": str(physical[hp])}
        output["physical"].append(physical_record)
        spurious = translated(terms, 1/(1-u), 1)
        spurious = {power: value for power, value in spurious.items() if value != 0}
        hp = min(spurious)
        unit = sp.factor(spurious[hp].subs(T, (1-u-v)/(1-u)**2))
        output["spurious"].append({"divisor_index": index+1, "h_order": hp,
            "pole_value": str(unit), "leading_factor": str(spurious[hp])})
    output["physical_corner_failure"] = [r for r in output["physical"] if r["corner_unit"] == "0"]
    output["physical_corner_external_unit_factor"] = external_factor(r["corner_unit"] for r in output["physical"])
    output["spurious_leading_collision"] = [r for r in output["spurious"] if r["pole_value"] == "0"]
    collision = {r["divisor_index"]: sp.sympify(raw["divisor"][r["divisor_index"]-1]["divisor"])
                 for r in output["spurious_leading_collision"]}
    series = {}
    for index, expression in collision.items():
        coefficients = []
        path = sp.S(0)
        for power in range(1, 5):
            polynomial = sp.Poly(sp.expand(expression.subs({eps: h, tau: path+h**power*T})), h)
            leading_power = min(m[0] for m, _ in polynomial.terms())
            coefficient = sp.factor(polynomial.coeff_monomial(h**leading_power))
            solution = sp.factor(sp.solve(coefficient, T)[0])
            coefficients.append(str(solution))
            path += h**power*solution
        series[str(index)] = {"tau_coefficient_h1_through_h4": coefficients}
    pole_index = 8
    pole_series = series[str(pole_index)]["tau_coefficient_h1_through_h4"]
    for index, record in series.items():
        if int(index) == pole_index:
            continue
        difference = [sp.factor(sp.sympify(a)-sp.sympify(b))
                      for a, b in zip(record["tau_coefficient_h1_through_h4"], pole_series)]
        power = next(i+1 for i, value in enumerate(difference) if value != 0)
        record["first_separation_power"] = power
        record["first_separation_coefficient"] = str(difference[power-1])
        record["resultant_with_prefactor_pole"] = str(sp.factor(sp.resultant(collision[pole_index], collision[int(index)], tau)))
    output["spurious_collision_root_series"] = series
    truncated_pole = sum(h**(power+1)*sp.sympify(coefficient)
                         for power, coefficient in enumerate(pole_series))
    terminal = []
    for index, record in enumerate(raw["divisor"]):
        if index+1 == pole_index:
            continue
        expression = sp.sympify(record["divisor"])
        polynomial = sp.Poly(sp.expand(expression.subs({eps: h, tau: truncated_pole+h**5*T})), h)
        # Cancel each coefficient before taking a valuation: lower powers may
        # vanish because the pole series solves its defining polynomial.
        coefficients = {power[0]: sp.factor(value) for power, value in polynomial.terms()}
        coefficients = {power: value for power, value in coefficients.items() if value != 0}
        order = min(coefficients)
        coefficient = coefficients[order]
        terminal.append({"divisor_index": index+1, "h_order": order,
                         "leading_factor": str(coefficient),
                         "independent_fifth_order_displacement": not coefficient.has(T)})
    output["spurious_terminal_clearance"] = {
        "substitution": "eps=h,tau=tau_pole_through_h4+h**5*T",
        "prefactor_pole_index": pole_index, "divisor": terminal,
        "all_other_divisors_clear": all(r["independent_fifth_order_displacement"] for r in terminal),
        "external_unit_factor": external_factor(r["leading_factor"] for r in terminal),
    }
    output["scope"] = "All 65 norm/root divisors; physical eps=h,tau=h*((u+v)/v+Y); spurious eps=h,tau=h/(1-u)+h**2*T"
    (directory / "qbar-nmhv-pole-clearance.json").write_text(json.dumps(output, indent=2) + "\n")
    print("Physical corner failure:", output["physical_corner_failure"])
    print("Spurious leading collision:", output["spurious_leading_collision"])
    print("Spurious root separation:", series)
    print("Terminal clearance:", output["spurious_terminal_clearance"]["all_other_divisors_clear"])


if __name__ == "__main__":
    main()
