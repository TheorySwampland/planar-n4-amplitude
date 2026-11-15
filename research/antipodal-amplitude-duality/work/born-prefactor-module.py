# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact rational channel module for the highest-length scalar Born evolution."""

from pathlib import Path
import json

import sympy as sp


def main():
    u,v,x,y = sp.symbols("u v x y")
    d = u+v-1
    rational = [1/d,1/(u*u*d),1/((1-u)**2*d),1/(v*v*d),1/((1-v)**2*d)]
    row = sp.Matrix([rational])
    p10,p11,p20,p21 = [sp.zeros(5) for _ in range(4)]
    p10[1,1],p10[4,1] = 1,-1
    p11[2,2],p11[3,2] = 1,-1
    p20[3,3],p20[2,3] = 1,-1
    p21[4,4],p21[1,4] = 1,-1
    operators = {
        "first":{0:p10,1:p11,1-v:sp.eye(5)-p10-p11},
        "second":{0:p20,1:p21,1-u:sp.eye(5)-p20-p21},
    }
    # Residues are rational functions, and equality is checked identically.
    for coordinate,mapping in operators.items():
        variable,external = (u,v) if coordinate=="first" else (v,u)
        for pole,matrix in mapping.items():
            expected = row*matrix
            for index,r in enumerate(rational):
                function = r.subs(variable,x)/(variable-x)
                actual = sp.residue(function,x,pole)
                assert sp.cancel(actual-expected[index]) == 0,(coordinate,pole,index)
            assert matrix*matrix == matrix
        values = list(mapping.values())
        assert sum(values,sp.zeros(5)) == sp.eye(5)
        for a in range(3):
            for b in range(3):
                if a!=b: assert values[a]*values[b] == sp.zeros(5)

    # Physical top seed and the invariant four-dimensional sum-zero space.
    embedding = sp.Matrix.vstack(-sp.ones(1,4),sp.eye(4))
    physical = row*embedding
    reduced = {}
    for name,mapping in operators.items():
        reduced[name] = {}
        for pole,matrix in mapping.items():
            image = matrix*embedding
            coefficient = image[1:,:]
            assert image == embedding*coefficient
            reduced[name][str(pole)] = coefficient
    # Every physical basis function has a unique boundary double pole.
    for i,(variable,pole) in enumerate(((u,0),(u,1),(v,0),(v,1))):
        residue_vector = [sp.factor(sp.limit((variable-pole)**2*physical[j],variable,pole)) for j in range(4)]
        assert residue_vector[i] != 0 and all(value==0 for j,value in enumerate(residue_vector) if j!=i)

    integrands = [-(y-y*y/2)/(2*(1-u+u*y)*(v+(1-v)*y)),
                  -(y-y*y/2)/(2*(u+(1-u)*y)*(1-v+v*y))]
    poles = ((u-1)/u,-v/(1-v),-u/(1-u),(v-1)/v)
    # These four endpoint logarithms are respectively -log(1-u), -log(v),
    # -log(u), and -log(1-v).
    log_index = (1,2,0,3)
    seed_coeff = [sp.Integer(0)]*4
    constant_part = sp.Integer(0)
    for integrand in integrands:
        for pole,index in zip(poles,log_index):
            seed_coeff[index] -= sp.residue(integrand,y,pole)
        constant_part += sp.limit(integrand,y,sp.oo)
    expected_seed = [physical[1]/4,-physical[0]/4,physical[3]/4,-physical[2]/4]
    assert all(sp.cancel(a-b)==0 for a,b in zip(seed_coeff,expected_seed))
    assert sp.cancel(constant_part-1/(4*u*(1-v))-1/(4*v*(1-u)))==0

    # The two invariant lines have complementary boundary characters.
    lines = sp.Matrix([[1,0],[0,1],[0,-1],[-1,0]])
    line_characters = {}
    for coordinate,mapping in reduced.items():
        line_characters[coordinate] = {}
        for pole,matrix in mapping.items():
            image = matrix*lines
            coefficients = image[:2,:]
            assert image == lines*coefficients
            line_characters[coordinate][pole] = coefficients
    # The quotient is represented by q_c and q_v; collision acts identically
    # and endpoint projectors have image in the two lines.
    quotient = sp.Matrix([[1,0,0,1],[0,1,1,0]])
    assert quotient*lines == sp.zeros(2)
    for coordinate,mapping in reduced.items():
        for pole,matrix in mapping.items():
            expected = sp.zeros(2,4) if pole in ("0","1") else quotient
            assert quotient*matrix == expected
    triangular_basis = sp.Matrix([[1,0,sp.Rational(1,2),0],
                                  [0,1,0,sp.Rational(1,2)],
                                  [0,-1,0,sp.Rational(1,2)],
                                  [-1,0,sp.Rational(1,2),0]])
    triangular = {name:{pole:triangular_basis.inv()*matrix*triangular_basis
                       for pole,matrix in mapping.items()} for name,mapping in reduced.items()}
    for mapping in triangular.values():
        for matrix in mapping.values():
            assert matrix[2:,:2] == sp.zeros(2)

    # The special physical scalar orbit is a Green convolution of unit orbits.
    a,r = sp.symbols("A r")
    green_positive = -sp.exp(-y)/2+sp.exp(-2*y)/4
    assert sp.simplify(sp.diff(green_positive,y,4)-5*sp.diff(green_positive,y,2)+4*green_positive)==0
    assert sp.diff(green_positive,y).subs(y,0)==0
    assert 2*sp.diff(green_positive,y,3).subs(y,0)==-3
    diagonal_kernel = -4*y*(1-y/2)/((y+a)*(y+1/a))
    cp = -2*a*a*(a+2)/(a*a-1)
    cm = 2*(2*a+1)/(a*(a*a-1))
    assert sp.cancel(diagonal_kernel-2-cp/(y+a)-cm/(y+1/a))==0
    energy_remainder = {}
    for mode in (1,2):
        values = [sp.Rational(1-mode,2)+j for j in range(mode)]
        correction = sp.cancel(sum(1/(j+sp.I*r)+1/(j-sp.I*r) for j in values))
        assert correction==0
        energy_remainder[str(mode)] = str(correction)

    def strings(matrix):
        return [[str(value) for value in line] for line in matrix.tolist()]
    result = {
        "scope":"Exact associated-graded rational prefactor module; no physical intertwiner assumed",
        "variables":["u1=u","u2=v"],
        "ambient_basis":[str(sp.factor(value)) for value in rational],
        "physical_basis":[str(sp.factor(value)) for value in physical],
        "ambient_dimension":5,"physical_dimension":4,
        "physical_embedding":strings(embedding),
        "seed_pure_vector":["-log(1-u)/4","log(u)/4","-log(1-v)/4","log(v)/4"],
        "discarded_seed_length_zero":str(sp.factor(constant_part)),
        "residue_matrix":{name:{pole:strings(matrix) for pole,matrix in mapping.items()} for name,mapping in reduced.items()},
        "all_residue_identities_exact":True,
        "each_coordinate_projectors_orthogonal":True,
        "invariant_line_embedding":strings(lines),
        "invariant_line_character":{name:{pole:strings(matrix) for pole,matrix in mapping.items()} for name,mapping in line_characters.items()},
        "quotient_map":strings(quotient),
        "quotient_seed":["(log(v)-log(1-u))/4","(log(u)-log(1-v))/4"],
        "triangular_basis":strings(triangular_basis),
        "triangular_residue_matrix":{name:{pole:strings(matrix) for pole,matrix in mapping.items()} for name,mapping in triangular.items()},
        "triangular_seed":["-(log(1-u)+log(v))/8","(log(u)+log(1-v))/8","(log(v)-log(1-u))/4","(log(u)-log(1-v))/4"],
        "top_operator":"F_next=(L1+L2)F+sum_alpha P1_alpha*T1_alpha(F)+sum_beta P2_beta*T2_beta(F)",
        "T_definition":"T_alpha f=integral_0^1 f(x)/(x-alpha)/2 - integral_0^u f(x)/(x-alpha), with common tangential regularization",
        "higher_pole_scope":"Polynomial and higher rational-pole terms increase iterated length by at most zero, so do not enter this associated-graded operator",
        "caution":"Pure component functions still depend on both coordinates; diagonal restriction does not close the evolution by itself",
        "scalar_Green_kernel":"-exp(-abs(y))/2+exp(-2abs(y))/4",
        "scalar_Green_operator":"(-partial_q²+1)(-partial_q²+4); q=sigma1-sigma2",
        "Green_third_derivative_jump":"-3",
        "special_orbit":"S_phi(t;sigma1,sigma2)=integral_R K(y) F_t(sigma1+y/2) F_t(sigma2-y/2) dy; F_t=exp(t H_1/2) sech",
        "diagonal_top_kernel":{"polynomial_discarded":"2","pole_minus_A":str(cp),"pole_minus_inverse_A":str(cm)},
        "homogeneous_energy_identity":"gamma_1/2(r-ia/2)+gamma_1/2(r+ia/2)=2 gamma_(a+1)/2(r), a=1,2",
        "homogeneous_energy_recurrence_remainder":energy_remainder,
        "homogeneous_domain_caution":"Separate growing homogeneous extensions at moment zero need a matched finite-part or analytic-continuation prescription; the scalar convolution itself is convergent",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:result[key] for key in ("scope","ambient_dimension","physical_dimension",
                                      "all_residue_identities_exact","each_coordinate_projectors_orthogonal")})


if __name__ == "__main__":
    main()
