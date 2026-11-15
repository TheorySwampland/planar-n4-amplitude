# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""A genuine elliptic heptacut fiber and its physical residue divisor."""
from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json
import re
import sympy as sp


def finite_group_certificate(polynomial, variable, points, weights, prime):
    modulus = prime
    def evaluate(value):
        value = Fraction(value)
        return value.numerator*pow(value.denominator,-1,modulus)%modulus
    def value(x):
        return int(polynomial.subs(variable,x))%modulus
    def character(x):
        if x%modulus == 0:
            return 0
        return 1 if pow(x%modulus,(modulus-1)//2,modulus)==1 else -1
    leading = int(sp.Poly(polynomial,variable).LC())
    cardinality = sum(1+character(value(x)) for x in range(modulus))+1+character(leading)
    roots = [x for x in range(modulus) if value(x)==0 and all(evaluate(t)!=x for t,y in points)]
    if not roots:
        return {"prime":prime,"cardinality":cardinality,"branch_root":None}
    root = roots[0]
    A = int(sp.diff(polynomial,variable).subs(variable,root))%modulus
    B = int((sp.diff(polynomial,variable,2)/2).subs(variable,root))%modulus
    C = int((sp.diff(polynomial,variable,3)/6).subs(variable,root))%modulus
    a2,a4,a6 = B,A*C%modulus,A*A*leading%modulus
    def valid(point):
        if point is None:
            return True
        x,y = point
        return (y*y-x*x*x-a2*x*x-a4*x-a6)%modulus == 0
    def add(first,second):
        if first is None:
            return second
        if second is None:
            return first
        x,y = first
        u,v = second
        if x==u and (y+v)%modulus==0:
            return None
        if first == second:
            slope=(3*x*x+2*a2*x+a4)*pow(2*y,-1,modulus)%modulus
        else:
            slope=(v-y)*pow((u-x)%modulus,-1,modulus)%modulus
        xx=(slope*slope-a2-x-u)%modulus
        result=(xx,(-y+slope*(x-xx))%modulus)
        assert valid(result)
        return result
    def multiply(integer,point):
        if point is None:
            return None
        if integer < 0:
            return multiply(-integer,(point[0],-point[1]%modulus))
        result=None
        while integer:
            if integer%2:
                result=add(result,point)
            point=add(point,point)
            integer//=2
        return result
    transformed=[]
    divisor=None
    principal_reference=None
    for (t,y),weight in zip(points,weights):
        X=pow((evaluate(t)-root)%modulus,-1,modulus)
        Y=evaluate(y)*X*X%modulus
        point=(A*X%modulus,A*Y%modulus)
        assert valid(point)
        transformed.append(list(point))
        divisor=add(divisor,multiply(2*weight,point))
        principal_reference=add(principal_reference,multiply(2,point))
    assert principal_reference is None
    order=next(n for n in range(1,cardinality+1) if multiply(n,divisor) is None)
    return {"prime":prime,"cardinality":cardinality,"branch_root":root,
            "weierstrass_a2_a4_a6":[a2,a4,a6],"pole_point":transformed,
            "divisor_point":None if divisor is None else list(divisor),"divisor_order":order,
            "known_principal_reference_zero":True}


def main():
    directory=Path(__file__).resolve().parent
    z,t,X,Y,B=sp.symbols("z t X Y B")
    p1=sp.Matrix([[1,0],[0,0]])
    p2=sp.Matrix([[0,0],[0,1]])
    p3=sp.Matrix([[B,3],[B,3]])
    q=p1+p2+p3
    b=sp.Matrix([[1,2],[3,5]])
    d=sp.Matrix([[2,1],[4,5]])
    def triple(P,Q,parameter):
        momentum=sp.Matrix([[X,Y],[parameter*X,parameter*Y]])
        equations=[sp.expand((momentum+shift).det()) for shift in (P,Q)]
        solution=sp.solve(equations,[X,Y],simplify=False)
        jacobian=sp.factor(sp.Matrix([[sp.diff(eq,var) for var in (X,Y)] for eq in equations]).det())
        return momentum.subs(solution).applyfunc(sp.factor),jacobian
    a,Ja=triple(b,b-q,z)
    shifted_c,Jc=triple(-p2-p3,-d,t)
    c=shifted_c+p1
    F=sp.factor((a-c).det()*Ja*Jc)
    assert sp.Poly(F,z,t).degree(z)==sp.Poly(F,z,t).degree(t)==2
    chosen=sp.factor(F.subs(B,2))
    F0=sp.factor(chosen/-2)
    quartic=sp.factor(sp.discriminant(F0,z))
    assert quartic==3856*t**4-9064*t**3+8569*t**2-3468*t+324
    discriminant=sp.discriminant(quartic,t)
    assert discriminant != 0
    def j_invariant(f):
        a4,b4,c4,d4,e4=sp.Poly(f,t).all_coeffs()
        I=12*a4*e4-3*b4*d4+c4*c4
        J=72*a4*c4*e4+9*b4*c4*d4-27*a4*d4*d4-27*b4*b4*e4-2*c4**3
        return sp.factor(6912*I**3/(4*I**3-J**2))
    family_discriminant=sp.factor(sp.discriminant(F,z))
    family_j=j_invariant(family_discriminant)
    assert sp.diff(family_j,B) != 0
    assert family_j.subs(B,2)!=family_j.subs(B,4)

    R=144*(2*t*t-4*t+3)*(6*t*t+5*t-7)/(t*(8*t-7)*(t+1)*(4*t-5))
    numerator_record=json.loads((directory/"four-loop-graph94-numerator.json").read_text())
    physical_record=numerator_record["rational_spectator_point"]
    recorded_R=sp.sympify(physical_record["R_numerator_over_active_denominators"],locals={"t":t})
    assert sp.cancel(recorded_R-R)==0
    points=[(Fraction(0),Fraction(18)),(Fraction(7,8),Fraction(99,16)),
            (Fraction(-1),Fraction(159)),(Fraction(5,4),Fraction(33))]
    residues=[]
    for tt,yy in points:
        assert sp.Rational(yy.numerator,yy.denominator)**2==quartic.subs(t,sp.Rational(tt.numerator,tt.denominator))
        residues.append(Fraction(sp.residue(R,t,sp.Rational(tt.numerator,tt.denominator)))/yy)
    common=lcm(*(value.denominator for value in residues))
    integer=[int(value*common) for value in residues]
    divisor=reduce(gcd,(abs(value) for value in integer))
    weights=[value//divisor for value in integer]
    certificates=[]
    for prime in (7,11,13,17,19,23,29,31,37,41,43):
        if int(discriminant)%prime==0:
            continue
        certificates.append(finite_group_certificate(quartic,t,points,weights,prime))
    # Prime-to-p torsion injects into good reduction. Bound each possible
    # torsion prime using only reductions in different residue characteristic.
    first=certificates[0]
    possible=set(sp.factorint(first["cardinality"]))|{first["prime"]}
    torsion_bound=1
    for ell in possible:
        valuations=[]
        for record in certificates:
            if record["prime"]==ell:
                continue
            cardinality=record["cardinality"]
            power=0
            while cardinality%ell==0:
                cardinality//=ell
                power+=1
            valuations.append(power)
        torsion_bound*=int(ell)**min(valuations)
    witness=next((record for record in certificates if record.get("divisor_order",1)>torsion_bound),None)
    assert torsion_bound==1 and witness is not None
    # The total heptacut admits a different rational fibration. This exact
    # routing mixes the previously fixed spectators with the active loops.
    routing=sp.Matrix([[1,0,0,0],[-1,1,0,0],[0,0,1,0],[0,0,1,1]])
    assert routing.det()==1
    inventory=json.loads((directory/"four-loop-ff-cut-inventory.json").read_text())
    graph=inventory["graph"]["94"]
    old_name=sp.symbols("la lb lc ld p1 p2 p3")
    la,lb,lc,ld,P1,P2,P3=old_name
    aa,hh,yy,kk=sp.symbols("a_new h_new y_new k_new")
    replacement={la:aa,lb:hh-aa,lc:P1+yy,ld:kk+yy}
    old_forms=[sp.sympify(item,locals=dict(zip((str(v) for v in old_name),old_name)))
               for item in graph["propagator_momenta_wolfram"].strip("{}").split(",")]
    routed=[sp.expand(form.subs(replacement,simultaneous=True)) for form in old_forms]
    expected=[aa,hh-aa,aa-P1-yy,P1+yy,aa+P2+P3-hh-yy,kk,
              yy-P2-P3,-yy,kk+yy,kk+yy-P2-P3,P2-kk-yy,hh,P1+P2+P3-hh]
    assert all(sp.expand(first-second)==0 for first,second in zip(routed,expected))
    source=(directory/"source/arxiv-2112.09123v2/3_FormFactor_All_CK_Factors.m").read_text()
    symmetry=int(re.search(r"symmetryfactors\s*=\s*\{([^}]+)\}",source).group(1).split(",")[93])
    assert symmetry==2 and graph["leading_color_coefficient"]==-2
    output={
        "scope":"Genuine graph94 heptacut family with fixed generic spectator momenta; not an observable-level non-MPL proof",
        "external":{"s12":"1","s13":"3","s23":"B","q2":"B+4"},
        "spectator":{"b":[[1,2],[3,5]],"d":[[2,1],[4,5]]},
        "active_momentum":{"a":[[str(v) for v in row] for row in a.tolist()],
                           "c":[[str(v) for v in row] for row in c.tolist()]},
        "triple_Jacobian":[str(Ja),str(Jc)],"family_curve":str(F),
        "sample_B":2,"sample_curve_F0":str(F0),"quartic":str(quartic),
        "quartic_discriminant":str(sp.factor(discriminant)),"smooth_genus":1,
        "j_invariant_family":str(family_j),"nonisotrivial":True,
        "physical_differential_coefficient_R":str(R),
        "residue_point":[{"t":str(tt),"Y":str(yy),"residue":str(value),"integer_weight":weight}
                         for (tt,yy),value,weight in zip(points,residues,weights)],
        "residue_divisor_normalization":str(Fraction(common,divisor)),
        "finite_reduction":certificates,"rational_torsion_order_bound":torsion_bound,
        "non_torsion_witness":witness,
        "residue_divisor_non_torsion":True,
        "no_algebraic_exact_plus_logs":True,
        "physical_normalization":{"leading_color":-2,"symmetry_factor":2,
                                  "passive_denominator_product":-96,
                                  "oriented_fiber_form":"R(t)*dt/(192*Y), up to common loop/cut normalization"},
        "alternative_routing":{"new_variable":["a","h=a+b","y=c-p1","k=d+p1-c"],
                               "constant_loop_Jacobian":1,
                               "all13_routed_propagators_verified":True,
                               "cut":["a^2","(a-p1-y)^2","h^2","(q-h)^2","y^2","(y-p2-p3)^2","k^2"],
                               "remaining":["(h-a)^2","(p1+y)^2","(a+p2+p3-h-y)^2","(k+y)^2","(k+y-p2-p3)^2","(k+y-p2)^2"],
                               "a_subintegrand":"two-cut one-mass box",
                               "k_subintegrand":"one-cut zero-mass box",
                               "caution":"Elliptic fixed-spectator fiber does not prove a non-MPL full pushforward"},
    }
    (directory/"four-loop-graph94-elliptic.json").write_text(json.dumps(output,indent=2)+"\n")
    print({key:value for key,value in output.items() if key not in ("active_momentum","j_invariant_family","finite_reduction")})
    print("finite_reduction",certificates)


if __name__=="__main__":
    main()
