# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact finite reflection and the transverse-direction obstruction."""

from pathlib import Path
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    u,v,e,tau,rho = sp.symbols("u v eps tau rho")
    w = 1-u-v
    d = 1-e+e*e*rho
    h = 1+e*tau
    base = [sp.Matrix([1,0,0,0]),sp.Matrix([0,1,0,0]),
            sp.Matrix([1,1,u+v,v]),
            sp.Matrix([1+e*tau,1-e+e*e*rho,u+v+e*tau,v+e*e*rho])]
    def z(index):
        point = base[(index-1)%4]
        shift = (index-1)//4
        return point+sp.Matrix([0,0,shift*point[0],shift*point[1]])
    a = sp.diag(1/d,1/h)*sp.Matrix([[0,1],[1,0]])
    matrix = sp.diag(a,-a)
    k = 1+e*e*rho/v
    new_v = w/h
    new_m = (1-v-e)/d
    new_u = new_m-new_v
    denominator = v*tau-e*rho*(u+v)
    new_e = e*denominator/(v*h)
    new_tau = (v+e*rho*(1-v))*h/(d*denominator)
    new_rho = v*rho*w*h/denominator**2
    q = e*(v+e*rho*(1-v))/(v*d)
    b = e*e*rho*w/(v*h)
    assert sp.cancel(new_e*new_tau-q) == 0
    assert sp.cancel(new_e**2*new_rho-b) == 0
    expected = [base[0],base[1],sp.Matrix([1,1,new_m,new_v]),
                sp.Matrix([1+q,1-new_e+b,new_m+q,new_v+b])]
    actual = [d*matrix*z(2),h*matrix*z(1),matrix*z(0),k*matrix*z(-1)]
    for left,right in zip(actual,expected):
        assert all(sp.cancel(value) == 0 for value in left-right)
    normal = {"u":u,"v":w,"eps":e*tau,"tau":1/tau,
              "rho":rho*w/(v*tau**2)}
    for key,expression in (("u",new_u),("v",new_v),("tau",new_tau),("rho",new_rho)):
        assert sp.cancel(expression.subs(e,0)-normal[key]) == 0
    assert sp.cancel(sp.limit(new_e/e,e,0)-tau) == 0

    # Extract the Gram determinant through eps^2 without constructing its
    # unnecessarily large generic rational expression.
    def multiply(first,second):
        return [sum(first[j]*second[k-j] for j in range(k+1)) for k in range(3)]
    def subtract(first,second):
        return [x-y for x,y in zip(first,second)]
    longitudinal = 1+tau
    adjacent1 = [u,-v,-u*rho-v]
    adjacent2 = multiply([tau*v,-rho*(u+v),0],
                         [1/longitudinal,rho/longitudinal**2,rho**2/longitudinal**3])
    adjacent3 = [0,0,rho*w]
    adjacent4 = [w/longitudinal,rho*w/longitudinal**2,rho**2*w/longitudinal**3]
    triple1 = multiply([tau+u,-rho*(u+1)-tau*(v+1)-u-v,
                        rho*tau*v+2*rho*(u+v)],
                       [1/longitudinal,1/longitudinal+rho/longitudinal**2,
                        (1-rho)/longitudinal+rho/longitudinal**2+rho**2/longitudinal**3])
    triple2 = [v,v,v*(1-rho)+rho]
    def angle(first,second):
        return sp.det(sp.Matrix.hstack(z(first)[:2,0],z(second)[:2,0]))
    def bracket(*indices):
        return sp.factor(sp.det(sp.Matrix.hstack(*(z(i) for i in indices))))
    exact_adjacent = [sp.cancel(bracket(i-1,i,i+1,i+2)/(angle(i-1,i)*angle(i+1,i+2)))
                      for i in range(1,5)]
    exact_triple = [sp.cancel(bracket(i-1,i,i+2,i+3)/(angle(i-1,i)*angle(i+2,i+3)))
                   for i in range(1,3)]
    for index,(expression,coefficients) in enumerate(zip(exact_adjacent+exact_triple,
                                       [adjacent1,adjacent2,adjacent3,adjacent4,triple1,triple2])):
        for power,coefficient in enumerate(coefficients):
            derivative = sp.diff(expression,e,power).subs(e,0)/sp.factorial(power)
            assert sp.cancel(derivative-coefficient) == 0, (index,power,sp.factor(derivative-coefficient))
    opposite1 = subtract(subtract(triple1,adjacent1),adjacent2)
    opposite2 = subtract(subtract(triple2,adjacent2),adjacent3)
    p = multiply(adjacent1,adjacent3)
    q = multiply(adjacent2,adjacent4)
    r = multiply(opposite1,opposite2)
    gram = [sp.factor(sum(multiply(x,x)[n] for x in (p,q,r))
                      -2*sum(multiply(x,y)[n] for x,y in ((p,q),(p,r),(q,r))))
            for n in range(3)]
    assert gram[:2] == [0,0]
    assert sp.cancel(gram[2]-w*w*(rho*u-tau*v)**2/(1+tau)**2) == 0
    direction = sp.factor(gram[2]/(rho*w))
    reflection = {v:w,tau:1/tau,rho:rho*w/(v*tau**2)}
    assert sp.cancel(direction.xreplace(reflection)-direction) == 0
    reset = sp.factor(direction.subs(rho,1).xreplace({v:w,tau:1/tau}))
    original = direction.subs(rho,1)
    witness = {u:sp.Rational(1,3),v:sp.Rational(1,5),tau:sp.Rational(2)}
    assert original.subs(witness) != reset.subs(witness)
    scaled = sp.symbols("T", positive=True)
    right = {"eps":sp.factor(sp.limit(new_e.subs(tau,scaled/e),e,0)),
             "tau_over_eps":sp.factor(sp.limit(new_tau.subs(tau,scaled/e)/e,e,0)),
             "rho_over_eps_square":sp.factor(sp.limit(new_rho.subs(tau,scaled/e)/e**2,e,0)),
             "u":sp.factor(sp.limit(new_u.subs(tau,scaled/e),e,0)),
             "v":sp.factor(sp.limit(new_v.subs(tau,scaled/e),e,0))}
    assert sp.cancel(right["eps"]-scaled/(1+scaled)) == 0
    assert sp.cancel(right["tau_over_eps"]-(1+scaled)/scaled) == 0
    assert sp.cancel(right["rho_over_eps_square"]-rho*w*(1+scaled)/(v*scaled**2)) == 0
    output = {
        "scope":"Finite kinematic reflection and normal-direction comparison, not an endpoint-limit theorem",
        "momentum_permutation":[2,1,4,3],
        "twistor_reflection":"Z'_i=diag(I2,-I2) Z_(3-i), followed by a period-preserving canonical frame",
        "finite_map":{"u":str(sp.factor(new_u)),"v":str(new_v),"eps":str(new_e),
                      "tau":str(new_tau),"rho":str(new_rho)},
        "normal_map":{key:str(value) for key,value in normal.items()},
        "leading_u3":"eps^2*rho*w",
        "leading_tr5_square":str(gram[2])+" * eps^2",
        "normal_direction_invariant":str(direction),
        "unit_rho_reset_invariant":str(reset),
        "normal_direction_witness":{"u":"1/3","v":"1/5","tau":"2",
                                    "original":str(original.subs(witness)),
                                    "reset_reflection":str(reset.subs(witness))},
        "coefficient_action":"E1<->E4, O1->O1, T1->T1 on the transported finite path",
        "tail_action":"reflected lower coefficient = -(E1-E4-O1+T1)",
        "right_scaling_tau_T_over_eps":{key:str(value) for key,value in right.items()},
        "remaining_condition":"Transport of leading coefficient asymptotics between the reflected rho path and the fixed rho=1 source path, plus uniform endpoint control",
    }
    (directory/"upper-endpoint-reflection.json").write_text(json.dumps(output,indent=2)+"\n")
    print("Finite reflected frame, generalized insertion, Gram normal direction, and mismatch witness passed.")


if __name__ == "__main__":
    main()
