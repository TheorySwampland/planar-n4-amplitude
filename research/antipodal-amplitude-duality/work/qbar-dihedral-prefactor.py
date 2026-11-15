# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact reflected prefactor identities on a generic five-parameter frame."""

from functools import cache
from pathlib import Path
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    u,v,e,tau,rho = sp.symbols("u v eps tau rho")
    chi = sp.symbols("chi1:5")
    base = [sp.Matrix(row) for row in (
        (1,0,0,0), (0,1,0,0), (1,1,u+v,v),
        (1+e*tau,1-e+e**2*rho,u+v+e*tau,v+e**2*rho),
    )]
    reflection = sp.diag(1,1,-1,-1)

    @cache
    def z(index):
        value = base[(index-1)%4]
        shift = (index-1)//4
        return value+sp.Matrix((0,0,shift*value[0],shift*value[1]))

    @cache
    def bracket(indices):
        return sp.factor(sp.det(sp.Matrix.hstack(*(z(i) for i in indices))))

    def five(indices):
        doubled = indices+indices
        minors = [bracket(tuple(doubled[j:j+4])) for j in range(1,6)]
        coefficients = [sp.factor(sum(value for i,value in zip(indices,minors) if (i-1)%4 == k))
                        for k in range(4)]
        return coefficients,sp.prod(minors)

    def ordinary(i,reflected=False):
        indices = [i+1,i+2,i+3,i-1,i]
        if reflected:
            indices = [3-j for j in indices]
        vector,denominator = five(indices)
        return vector,1/denominator

    def boundary(i,reflected=False):
        brackets = [[i,i-2,i-1,i+3],[i,i+2,i+3,i-2],
                    [i+4,i+2,i+3,i],[i+3,i-1,i+2,i-2]]
        indices = [i-2,i-1,i+2,i+3,i]
        if reflected:
            brackets = [[3-j for j in row] for row in brackets]
            indices = [3-j for j in indices]
        vector,denominator = five(indices)
        coefficient = bracket(tuple(brackets[0]))*bracket(tuple(brackets[1]))
        coefficient /= bracket(tuple(brackets[2]))*bracket(tuple(brackets[3]))*denominator
        return vector,coefficient

    identities = []
    for name,function in (("ordinary",ordinary),("boundary",boundary)):
        for i in range(1,5):
            reflected,reflected_scalar = function(i,True)
            target,target_scalar = function(5-i)
            pivot = next(k for k,value in enumerate(target) if value != 0)
            scale = sp.factor(reflected[pivot]/target[pivot])
            assert all(sp.cancel(a-scale*b) == 0 for a,b in zip(reflected,target))
            assert sp.cancel(reflected_scalar*scale**4-target_scalar) == 0
            identities.append({"type":name,"index":i,"image":5-i,"fermion_scale":str(scale),"exact":True})

    def region(index,reflected=False,fermionic=False):
        indices = (index-1,index)
        if reflected:
            twistor = [reflection*z(3-j) for j in indices]
            grassmann = [-chi[(2-j)%4] for j in indices]
        else:
            twistor = [z(j) for j in indices]
            grassmann = [chi[(j-1)%4] for j in indices]
        spinor = sp.Matrix.hstack(*(value[:2,0] for value in twistor))
        if fermionic:
            return sp.Matrix([grassmann])*spinor.inv()
        return sp.Matrix.hstack(*(value[2:,0] for value in twistor))*spinor.inv()

    for fermionic in (False,True):
        # These are the only two differences entering the first triangle.
        indices = (3,5) if fermionic else (5,3)
        actual = region(indices[0],True,fermionic)-region(indices[1],True,fermionic)
        expected = region(indices[0],False,fermionic)-region(indices[1],False,fermionic)
        assert all(sp.cancel(value) == 0 for value in actual-expected)
    def angle(first,second):
        return sp.det(sp.Matrix.hstack(z(first)[:2,0],z(second)[:2,0]))
    numerator = angle(4,5)*angle(2,3)
    reflected_numerator = angle(-1,-2)*angle(1,0)
    assert sp.cancel(numerator-reflected_numerator) == 0
    assert sorted((j-1)%4 for j in (2,3,4,5)) == sorted((j-1)%4 for j in (1,0,-1,-2))
    output = {
        "scope":"Generic finite-regulator dihedral action on physical prefactor basis; no loop coefficients used",
        "frame":"Z4=Z3-eps*Z2+eps*tau*PZ1+eps^2*rho*PZ2",
        "reflection":"Z'_i=diag(1,1,-1,-1)*Z_(3-i), chi'_i=-chi_(3-i)",
        "momentum_order":[2,1,4,3],
        "rational_identity":identities,
        "triangle1":{"cut_separation_invariant":True,"fermionic_difference_invariant":True,
                     "angle_numerator_invariant":True,"denominator_spinor_multiset_invariant":True,
                     "root":"r2^2=lambda(u1,u3,1); r2'=r2 on the transported branch"},
        "coefficient_action":{"E1":"E4","E4":"E1","O1":"O1","T1":"T1"},
        "odd_coefficient":"O1=f_minus_1+f_minus_4 is invariant under the coefficient gauge ambiguity",
        "lower_to_upper":"(E1-E4+O1-T1)'=-(E1-E4-O1+T1)",
        "qualification":"Coefficient action requires physical dihedral symmetry and the stated prefactor decomposition; endpoint limit interchange remains separate",
    }
    (directory/"qbar-dihedral-prefactor.json").write_text(json.dumps(output,indent=2)+"\n")
    print("Eight rational prefactor identities and the full first-triangle reflection passed.")


if __name__ == "__main__":
    main()
