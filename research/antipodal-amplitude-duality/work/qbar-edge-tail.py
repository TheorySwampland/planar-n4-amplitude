# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Extract final-entry tails from the two-sector periodic source at any weight."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    u,v,tau = sp.symbols("u v tau")
    w = 1-u-v
    a0,b0,a1,b1,a2,b2,gd,ge,gf = unknown = sp.symbols("A0 B0 A1 B1 A2 B2 Gd Ge Gf")
    k0 = a0/((1-u)*v)+b0/((1-u)*w)
    k1 = a1/((1-v)*w)+b1/((1-v)*u)
    k2 = a2/((1-w)*u)+b2/((1-w)*v)
    actual = [v*(k0+k2)-(u+w)*k1,w*(k0+k1)-(u+v)*k2]
    target = [-gd/(u*(1-u))+gf/(w*(1-w)),gd/(u*(1-u))-ge/(v*(1-v))]
    denominator = u*v*w*(1-u)*(1-v)*(1-w)
    rows = []
    for residual in (actual[i]-target[i] for i in range(2)):
        polynomial = sp.Poly(sp.cancel(denominator*residual),u,v)
        rows.extend([[sp.diff(coefficient,z) for z in unknown] for coefficient in polynomial.coeffs()])
    matrix = sp.Matrix(rows)
    constraints = [gd-(b0-a0),ge-(b1-a1),gf-(b2-a2),
                   a0+b0+ge-gf-(a1+b1+gf-gd),
                   a0+b0+ge-gf-(a2+b2+gd-ge)]
    expected = sp.Matrix([[sp.diff(value,z) for z in unknown] for value in constraints])
    assert matrix.rank() == expected.rank() == sp.Matrix.vstack(matrix,expected).rank() == 5
    # The remaining common quantity Q is twice the ordinary pure-symbol gauge.
    g0,g1,g2 = b0-a0,b1-a1,b2-a2
    q0,q1,q2 = a0+b0+g1-g2,a1+b1+g2-g0,a2+b2+g0-g1
    predicted = [(q0-q1)/(2*w)+(q2-q1)/(2*u),
                 (q0-q2)/(2*v)+(q1-q2)/(2*u)]
    for i in range(2):
        assert sp.cancel(actual[i]-target[i].subs({gd:g0,ge:g1,gf:g2})-predicted[i]) == 0

    first_kernel = -1/tau+2/(tau+u)
    fourth_kernel = -1/tau+2*u/(1+u*tau)
    common_tree = sp.factor((fourth_kernel-first_kernel)/2)
    assert common_tree == (u-1)*(u+1)/((tau+u)*(tau*u+1))
    assert sp.cancel(sp.limit(common_tree,tau,0)-(u*u-1)/u) == 0
    assert sp.cancel(sp.limit(tau*tau*common_tree,tau,sp.oo)-(u*u-1)/u) == 0

    source = json.loads((directory/"qbar-norm-finite.json").read_text())
    physical = {"u":0,"v":1,"u + v - 1":2,"u - 1":3,"v - 1":4,"u + v":5}
    sectors = {name:{tuple(physical[source["factor_basis"][i]] for i in word):Fraction(value)
                    for word,value in source["sector"][name]["symbol"]} for name in ("A","B")}
    independent = json.loads((directory/"three-loop-target.json").read_text())
    tails = {name:{tuple(word):Fraction(value) for word,value in independent["d_e_f_tail_primitive"][name]}
             for name in "def"}
    def combine(*terms):
        result = defaultdict(Fraction)
        for scale,tensor in terms:
            for word,value in tensor.items():
                result[word] += scale*value
        return {word:value for word,value in result.items() if value}
    direct_tail = combine((1,sectors["B"]),(-1,sectors["A"]))
    gauge = combine((1,sectors["A"]),(1,sectors["B"]),(1,tails["e"]),(-1,tails["f"]))
    assert direct_tail == tails["d"]
    assert not gauge
    result = {
        "scope":"Weight-independent algebraic theorem for constant-coefficient tensors in the two-sector source ansatz",
        "physical_assumption":"Periodic equation, common regulator, source prefactor basis, and MPL existence are separate",
        "unknown_order":[str(z) for z in unknown],
        "coefficient_constraint_rank":5,
        "equivalent_constraint":[str(value) for value in constraints],
        "tail":"Gd=B0-A0; Ge=B1-A1; Gf=B2-A2",
        "gauge":"Q=A+B+Ge-Gf must be cyclic invariant; common H shift=Q/2",
        "source_integral_tail":"J4-J1-I(T1)+I(O1)",
        "O1_definition":"f_minus_1+f_minus_4 in the independent odd basis",
        "common_tree_kernel":str(common_tree),
        "common_tree_endpoint":[str(sp.limit(common_tree,tau,0)),str(sp.limit(tau*tau*common_tree,tau,sp.oo))],
        "three_loop":{"tail_words":len(direct_tail),"exact_independent_tail_match":True,"gauge_words":len(gauge)},
    }
    (directory/"qbar-edge-tail.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
