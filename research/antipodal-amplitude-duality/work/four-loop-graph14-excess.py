# /// script
# dependencies = ["sympy==1.14.0", "networkx==3.4.2"]
# ///
"""Actual ten-cut numerator and local excess-component pole structure."""
from functools import cache
from pathlib import Path
import importlib.util
import json
import re
import time

import sympy as sp
from sympy.polys.rings import ring

DIRECTORY = Path(__file__).resolve().parent


def main():
    started = time.monotonic()
    specification = importlib.util.spec_from_file_location("graph14_numerator",DIRECTORY/"four-loop-graph14-numerator.py")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    scalar,masters = module.read_master()
    inventory = json.loads((DIRECTORY/"four-loop-ff-cut-inventory.json").read_text())
    graph = inventory["graph"]["14"]
    algebra,B,C,m,z,r,s,h,D = ring("B,C,m,z,r,s,h,D",sp.QQ)
    momenta = [
        (1,0,0,0),(0,0,0,1),(B,C,B,C),
        (m,m*z,0,0),(B,B*z,B,B*z),(r,s,0,0),(0,h,0,D),
    ]
    momenta = [tuple(algebra(value) for value in vector) for vector in momenta]
    def dot(first,second):
        return (first[0]*second[3]+first[3]*second[0]-first[1]*second[2]-first[2]*second[1])/2
    gram = [[dot(first,second) for second in momenta] for first in momenta]
    formal = sp.symbols(" ".join(module.MOMENTUM))
    local = dict(zip(module.MOMENTUM,formal))
    def vector(expression):
        polynomial = sp.Poly(sp.sympify(expression,locals=local),*formal)
        assert polynomial.total_degree()<=1 and polynomial.coeff_monomial((0,)*7)==0
        return [int(polynomial.coeff_monomial(symbol)) for symbol in formal]
    def image(first,second):
        return sum((gram[i][j]*first[i]*second[j] for i in range(7) for j in range(7)),algebra.zero)
    propagators = graph["propagator_momenta_wolfram"].strip("{}").split(",")
    values = []
    for expression in propagators:
        a = vector(expression)
        values.append(image(a,a))
    assert values[4] == -(m-1)*D
    assert values[5] == (1-r)*D
    assert values[12] == (1-m)*(1+C-B*z)
    assert all(not value for index,value in enumerate(values) if index not in (4,5,12))

    source = graph["numerator_master_combination_wolfram"]
    pattern = re.compile(r"([+-]?)\s*Master([1-4])\[([^\]]+)\]")
    matches = list(pattern.finditer(source))
    assert len(matches)==11
    total = algebra.zero
    component = []
    for entry in matches:
        sign = -1 if entry.group(1)=="-" else 1
        master_index = int(entry.group(2))-1
        arguments = [vector(expression) for expression in entry.group(3).split(",")]
        mapping = dict(zip(module.MOMENTUM,arguments))
        images = [image(mapping[first],mapping[second]) for first,second in scalar]
        @cache
        def power(index,exponent):
            return images[index]**exponent
        reduced = algebra.zero
        for exponents,coefficient in masters[master_index].terms():
            term = algebra(coefficient)
            for index,exponent in enumerate(exponents):
                if exponent:
                    term *= power(index,exponent)
            reduced += term
        total += sign*reduced
        component.append({"master":master_index+1,"sign":sign,"monomials":len(reduced)})
        print("component",len(component),"terms",len(reduced),"total",len(total),flush=True)
    expression = total.as_expr()
    factored = sp.factor(expression)
    sym = dict(zip(("B","C","m","z","r","s","h","D"),sp.symbols("B C m z r s h D")))
    normal = sp.symbols("eta")
    expanded = sp.Poly(sp.expand(expression.subs(sym["m"],1+normal)),sym["D"],normal)
    normal_terms = [{"D_power":powers[0],"eta_power":powers[1],"coefficient":str(sp.factor(coefficient))}
                    for powers,coefficient in expanded.terms()]
    B0,C0,m0,z0,r0,s0,h0,D0 = [sym[name] for name in ("B","C","m","z","r","s","h","D")]
    n0 = sp.symbols("n")
    remaining_I = (1-m0)*(1+C0-B0*z0)
    contact_numerator = sp.cancel(expression.subs(D0,0)/remaining_I)
    assert sp.denom(contact_numerator)==1 or sp.denom(contact_numerator).is_Rational
    reduced_numerator = sp.cancel((expression-expression.subs(D0,0))/(D0*(m0-1)))
    assert sp.denom(reduced_numerator)==1 or sp.denom(reduced_numerator).is_Rational
    # Work in the parent's fixed-n normal chart when taking the higher-pole
    # residue. n=m*z is only used to keep the master substitution polynomial.
    J10 = s0*h0*B0*(B0*n0-C0*m0)*(r0*n0-m0*s0)*(1-D0+h0)
    x0,y0 = sp.symbols("x y")
    G,H = (B0-x0)*(1-D0+h0),m0*y0-n0*x0
    JGH = sp.Matrix([[sp.diff(G,x0),sp.diff(G,y0)],
                     [sp.diff(H,x0),sp.diff(H,y0)]]).det()
    derived_J10 = s0*(-h0)*(B0*y0-C0*x0)*(r0*n0-m0*s0)*JGH
    assert sp.cancel(derived_J10.subs({x0:B0,y0:B0*n0/m0})-J10)==0
    # N contains (m-1), so the first normal derivative evaluates N/(m-1)
    # directly. This avoids expanding derivatives of a large rational quotient.
    first_normal = sp.expand(sp.cancel(factored/(m0-1)).subs(m0,1))
    coefficient_D = sp.diff(first_normal,D0)
    coefficient_0 = first_normal.subs(D0,0)
    denominator_0 = s0*h0*B0*(B0*z0-C0)*(r0*z0-s0)*(1-r0)*(1+C0-B0*z0)
    composite = sp.factor(((h0+1)*coefficient_D+coefficient_0)/(denominator_0*(h0+1)**2))
    common_denominator = B0*h0*s0*(h0+1)**2*(r0-1)*(B0*z0-C0)*(r0*z0-s0)*(B0*z0-C0-1)
    composite_polynomial = sp.cancel(composite*common_denominator)
    assert sp.denom(composite_polynomial).is_Rational
    h_polynomial = sp.Poly(composite_polynomial,h0)
    assert h_polynomial.degree()==1
    alpha = sp.factor(h_polynomial.coeff_monomial(h0))
    beta = sp.factor(h_polynomial.coeff_monomial(1))
    assert sp.cancel((alpha*h0+beta)/(h0*(h0+1)**2)
                     -(beta/h0-beta/(h0+1)+(alpha-beta)/(h0+1)**2))==0
    R = (r0-1)/(r0-s0/z0)
    S = s0/(z0-s0)
    logarithmic_jacobian = sp.factor(sp.Matrix([[sp.diff(value,var)/value for var in (r0,s0)]
                                               for value in (R,S)]).det())
    assert sp.cancel(logarithmic_jacobian/z0-1/(s0*(r0-1)*(r0*z0-s0)))==0
    final_z = sp.cancel(beta/(B0*z0*(B0*z0-C0)*(B0*z0-C0-1)))
    poles = [sp.Integer(0),C0/B0,(C0+1)/B0]
    residues = [sp.factor(beta.subs(z0,0)/(B0*C0*(C0+1))),
                sp.factor(-beta.subs(z0,C0/B0)/(B0*C0)),
                sp.factor(beta.subs(z0,(C0+1)/B0)/(B0*(C0+1)))]
    assert sp.cancel(final_z-sum(value/(z0-pole) for pole,value in zip(poles,residues)))==0
    benchmark = {B0:2,C0:3,z0:5,r0:11,s0:13,h0:7}
    assert composite.subs(benchmark)!=0
    result = {
        "scope":"Actual graph14 numerator on a ten-propagator chiral cut, retaining D and m-1 normal to a rank12 excess component",
        "source":str(module.SOURCE.relative_to(DIRECTORY)),
        "chart":"a=((m,m*z),(0,0)); b=((B,B*z),(B,B*z)); c=((r,s),(0,0)); d=((0,h),(0,D))",
        "external":"p1=((1,0),(0,0));p2=((0,0),(0,1));p3=((B,C),(B,C))",
        "cut_propagator_index_one_based":[1,2,3,4,7,8,9,10,11,12],
        "remaining_propagator":{"5":str(values[4].as_expr()),"6":str(values[5].as_expr()),"13":str(values[12].as_expr())},
        "component":component,"ten_cut_monomials":len(total),"ten_cut_numerator":str(factored),
        "normal_coordinate":"eta=m-1","normal_term":normal_terms,
        "minimum_total_normal_order":min(sum(powers) for powers,_ in expanded.terms()),
        "contact_decomposition":{"identity":"N10=I*P+D*(m-1)*Q",
                                 "P":str(sp.factor(contact_numerator)),
                                 "Q":str(sp.factor(reduced_numerator)),
                                 "caution":"Terms proportional to an uncut propagator can affect this dependent/composite cut"},
        "ten_cut_Jacobian_fixed_n":str(J10),
        "Jacobian_factor":["s","-h","B*y-C*x","r*n-m*s",str(JGH)],
        "exact_Jacobian_product":True,
        "composite_residue_formula":"partial_D partial_m [N10/(J10*(1-r)*(1+C-B*n/m))] at D=0,m=1,n=z",
        "composite_residue":str(composite),
        "residue_numerator_monomials":len(sp.Poly(composite_polynomial,B0,C0,z0,h0).terms()),
        "h_cohomology":{"alpha":str(alpha),"beta":str(beta),
                        "identity":"(alpha*h+beta) dh/[h*(h+1)^2] = beta*dlog[h/(h+1)] - (alpha-beta)*d[1/(h+1)]"},
        "rational_coordinate":{"R":str(R),"S":str(S),"exact_logarithmic_Jacobian":True},
        "z_log_residue":[{"pole":str(pole),"coefficient":str(value)} for pole,value in zip(poles,residues)],
        "cohomology_statement":"Modulo an exact rational4-form, Omega=res_sum_j c_j*dlog[h/(h+1)] wedge dlogR wedge dlogS wedge dlog(z-z_j)",
        "benchmark":{"point":{str(key):str(value) for key,value in benchmark.items()},
                     "composite_residue":str(composite.subs(benchmark))},
        "seconds":time.monotonic()-started,
    }
    (DIRECTORY/"four-loop-graph14-excess.json").write_text(json.dumps(result,indent=2)+"\n")
    print("normal_orders",[(row["D_power"],row["eta_power"]) for row in normal_terms],flush=True)
    print("composite_residue_terms",result["residue_numerator_monomials"],"benchmark",result["benchmark"],flush=True)
    print("dlog_poles",result["z_log_residue"],flush=True)
    print("seconds",result["seconds"],flush=True)


if __name__ == "__main__":
    main()
