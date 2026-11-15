# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Divisor clearance and overlap units for a negative transverse regulator.

Uses the recorded exact divisors; does not recompute the regional symbols.
"""

from pathlib import Path
import json
import sympy as sp


def leading(polynomial, variable):
    data = sp.Poly(sp.expand(polynomial),variable)
    power = min(monomial[0] for monomial,_ in data.terms())
    return power,sp.factor(data.coeff_monomial(variable**power))


def corner_unit(polynomial, first, second):
    data = sp.Poly(sp.expand(polynomial),first,second)
    first_power = min(monomial[0] for monomial,_ in data.terms())
    second_power = min(monomial[1] for monomial,_ in data.terms())
    value = sp.factor(data.coeff_monomial(first**first_power*second**second_power))
    return [first_power,second_power],value


def main():
    directory = Path(__file__).resolve().parent
    eps,tau,u,v,h,T,rho,t,Y = sp.symbols("eps tau u v h T rho t Y")
    names = {str(x):x for x in (eps,tau,u,v)}
    data = json.loads((directory/"qbar-left-remainder-balance.json").read_text())
    results = []
    t_factors = set()
    for record in data["divisor"]:
        divisor = sp.sympify(record["divisor"],locals=names)
        order,coefficient = leading(divisor.subs({eps:-h,tau:h*T}),h)
        for factor,_ in sp.factor_list(coefficient,u,v,T)[1]:
            if factor.has(T):
                t_factors.add(sp.Poly(factor,u,v,T).monic().as_expr())
        left_orders,left_unit = corner_unit(divisor.subs({eps:-h,tau:h*T}),h,T)
        overlap_orders,overlap_unit = corner_unit(divisor.subs({eps:-rho*t,tau:t}),rho,t)
        pole_orders,pole_unit = corner_unit(divisor.subs({eps:h,tau:h*((u+v)/v+Y)}),h,Y)
        if left_unit == 0 or overlap_unit == 0 or pole_unit == 0:
            raise ValueError("An additional corner blowup is needed")
        results.append({
            "divisor":str(divisor),"front_order":order,"front_factor":str(coefficient),
            "left_corner_order":left_orders,"left_corner_unit":str(left_unit),
            "overlap_order":overlap_orders,"overlap_unit":str(overlap_unit),
            "positive_pole_corner_order":pole_orders,"positive_pole_corner_unit":str(pole_unit),
        })
    tree = sp.sympify(json.loads((directory/"qbar-endpoint-geometry.json").read_text())["exact_tree"],locals=names)
    numerator,denominator = sp.fraction(sp.cancel(tree.subs(eps,-h)))
    coefficients = {str(k):str(sp.factor(sp.Poly(numerator,tau).coeff_monomial(tau**k)))
                    for k in range(sp.degree(numerator,tau)+1)}
    denominator_factor = [[str(factor),power] for factor,power in sp.factor_list(denominator,u,v,h,tau)[1]]
    output = {
        "scope":"Exact divisor geometry on eps=-h<0, with h>0 and tau>0",
        "divisor_count":len(results),
        "left_front_T_factor":list(map(str,sorted(t_factors,key=str))),
        "divisor":results,
        "negative_tree_numerator_tau_coefficient":coefficients,
        "negative_tree_denominator_factor":denominator_factor,
    }
    (directory/"qbar-negative-transverse.json").write_text(json.dumps(output,indent=2)+"\n")
    print({"divisors":len(results),"left_front_T_factor":output["left_front_T_factor"],
           "all_left_overlap_and_pole_corner_units_nonzero":True})


if __name__ == "__main__":
    main()
