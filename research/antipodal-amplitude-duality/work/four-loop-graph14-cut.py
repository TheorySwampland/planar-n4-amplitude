# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""A regular rational maximal-cut branch of the actual four-loop graph 14."""
from pathlib import Path
import json
import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    B,C,L,M,r = sp.symbols("B C L M r")
    p1 = sp.Matrix([[1,0],[0,0]])
    p2 = sp.Matrix([[0,0],[0,1]])
    p3 = sp.Matrix([[B,C],[B,C]])
    q = p1+p2+p3
    D = 1+L+M
    a = sp.Matrix([[(1+B+M)/D,(C-M)/D],[0,0]])
    b = L*sp.Matrix([[a[0,0],a[0,1]],[a[0,0],a[0,1]]])
    d = sp.Matrix([[0,0],[(L-B)*(1+M)/(D*M),(M-C)*(1+M)/(D*M)]])
    c = sp.Matrix([[r,(M-C)*(r-1)/(L-B)],[0,0]])
    propagators = [a,b,a-c,c,a-d-p1,-c+d+p1,-b-d+p2+p3,
                   -c+p1,d,b-p3,-d+p2,a+b,-a-b+q]
    assert all(sp.cancel(momentum.det())==0 for momentum in propagators)
    dot = lambda x,y: sp.cancel(((x+y).det()-x.det()-y.det())/2)
    numerator_data = json.loads((directory/"four-loop-graph14-numerator.json").read_text())
    symbols = {name:sp.Symbol(name) for name in numerator_data["variable"]}
    numerator = sp.sympify(numerator_data["cut_numerator"],locals=symbols)
    values = [dot(a,p1),dot(a,p2),dot(b,p1),dot(b,p2),dot(c,p2),dot(c,p3),
              dot(d,p1),dot(d,p3),dot(b,c),sp.Integer(1),C,B]
    cut_numerator = sp.factor(numerator.subs(dict(zip(symbols.values(),values))))

    # Derive the transverse Jacobian in a separate intermediate chart.
    m,s,t,x,y = sp.symbols("m s t x y")
    n = s*(1-m)/(1-r)
    dd = -s*t/(1-r)
    aa = sp.Matrix([[m,n],[0,0]])
    bb = sp.Matrix([[x,y],[x,y]])
    cc = sp.Matrix([[r,s],[0,0]])
    ddm = sp.Matrix([[0,0],[t,dd]])
    G = sp.factor((p2+p3-bb-ddm).det())
    Ip = sp.factor(q.det()-2*dot(q,aa)-2*dot(q,bb))
    solution = sp.solve([G,Ip],[x,y],simplify=False)
    H = sp.factor((aa+bb).det().subs(solution))
    assert sp.degree(sp.fraction(H)[0],t)==1
    Jlinear = sp.factor(sp.det(sp.Matrix([[sp.diff(G,x),sp.diff(G,y)],
                                         [sp.diff(Ip,x),sp.diff(Ip,y)]])))
    J = sp.factor(s*(-t)*(B*y-C*x)*(r*n-m*s)*(1-r)*t*Jlinear*sp.diff(H,t))
    mapping = {m:a[0,0],s:c[0,1],t:d[1,0],x:b[0,0],y:b[0,1],r:r}
    Jcut = sp.factor(J.subs(mapping,simultaneous=True))
    coordinate_jacobian = sp.factor(sp.Matrix([[sp.diff(mapping[z],v) for v in (L,M,r)]
                                                for z in (m,r,s)]).det())
    scalar_measure = sp.factor(coordinate_jacobian/Jcut)
    physical_measure = sp.factor(cut_numerator*scalar_measure)
    assert physical_measure != 0
    logarithms = (L,M+1,(r-1)/(r-a[0,0]))
    dlog_coefficient = sp.factor(sp.Matrix([[sp.diff(f,z)/f for z in (L,M,r)]
                                            for f in logarithms]).det())
    assert sp.cancel(physical_measure-dlog_coefficient) == 0
    left,right = sp.diag(1,B/C),sp.diag(1,C/B)
    parity = lambda matrix: left*matrix.T*right
    assert all(parity(matrix)==matrix for matrix in (p1,p2,p3))
    generic_matrix = sp.Matrix(2,2,sp.symbols("j11 j12 j21 j22"))
    assert sp.cancel(parity(generic_matrix).det()-generic_matrix.det())==0

    # Verify regularity and the derived transverse determinant on one exact
    # nonsingular point; the symbolic factorization above proves the chart.
    point = {B:2,C:3,L:5,M:7,r:11}
    loops = {name:sp.Matrix(2,2,sp.symbols(name+"11 "+name+"12 "+name+"21 "+name+"22"))
             for name in "abcd"}
    A0,B0,C0,D0 = [loops[name] for name in "abcd"]
    generic = [A0,B0,A0-C0,C0,A0-D0-p1,-C0+D0+p1,-B0-D0+p2+p3,
               -C0+p1,D0,B0-p3,-D0+p2,A0+B0,-A0-B0+q]
    all_variables = [entry for matrix in loops.values() for entry in matrix]
    eliminated = [loops["c"][1,0],loops["c"][1,1],loops["d"][0,0],loops["d"][0,1],
                  loops["b"][1,0],loops["b"][1,1],loops["a"][1,0],loops["a"][1,1],
                  loops["d"][1,1],loops["a"][0,1],loops["b"][0,0],loops["b"][0,1],loops["d"][1,0]]
    row_order = [3,7,8,10,1,9,0,2,5,4,6,12,11]
    evaluated = dict(point)
    for matrix,chosen in zip(loops.values(),(a,b,c,d)):
        evaluated.update({entry:sp.cancel(value.subs(point)) for entry,value in zip(matrix,chosen)})
    full_jacobian = sp.Matrix([[sp.diff(generic[i].det(),z).subs(evaluated)
                                for z in all_variables] for i in range(13)])
    rank = full_jacobian.rank()
    determinant = sp.Matrix([[sp.diff(generic[i].det(),z).subs(evaluated)
                              for z in eliminated] for i in row_order]).det()
    assert rank == 13
    assert sp.cancel(determinant-Jcut.subs(point)) == 0

    # The cut also has excess-dimensional loci. Do not infer their residues
    # from numerator restriction alone when the Jacobian loses rank.
    z,h,rho,sigma = sp.symbols("z h rho sigma")
    excess = (sp.Matrix([[1,z],[0,0]]),sp.Matrix([[B,B*z],[B,B*z]]),
              sp.Matrix([[rho,sigma],[0,0]]),sp.Matrix([[0,h],[0,0]]))
    excess_point = {B:2,C:3,z:5,h:7,rho:11,sigma:13}
    excess_map = dict(excess_point)
    for matrix,chosen in zip(loops.values(),excess):
        excess_map.update({entry:sp.cancel(value.subs(excess_point)) for entry,value in zip(matrix,chosen)})
    assert all(sp.cancel(momentum.det().subs(dict(zip(all_variables,[z for mat in excess for z in mat]))))==0
               for momentum in generic)
    excess_rank = sp.Matrix([[sp.diff(momentum.det(),z).subs(excess_map) for z in all_variables]
                             for momentum in generic]).rank()
    assert excess_rank == 12

    result = {
        "scope":"One regular three-dimensional branch of graph14's all-propagator cut; not a complete component classification",
        "metric":"p^2=det(p), 2p.q=det(p+q)-det(p)-det(q)",
        "external":{"s12":"1","s13":"C","s23":"B","q2":"1+B+C"},
        "free_parameter":["L","M","r"],
        "momentum":{name:[[str(sp.factor(z)) for z in row] for row in matrix.tolist()]
                    for name,matrix in zip("abcd",(a,b,c,d))},
        "all13_cut_equations_zero":True,
        "physical_numerator":str(cut_numerator),
        "transverse_Jacobian":str(Jcut),
        "coordinate_Jacobian":str(coordinate_jacobian),
        "scalar_cut_measure":str(scalar_measure),
        "physical_cut_measure":str(physical_measure),
        "dlog_argument":[str(sp.factor(f)) for f in logarithms],
        "exact_dlog_form":True,
        "parity_branch":{"map":"X -> diag(1,B/C) X^T diag(1,C/B)",
                         "external_momenta_fixed":True,"determinant_preserved":True},
        "orientation":"dm wedge dr wedge ds after the explicitly ordered13 residues; then dL wedge dM wedge dr",
        "benchmark":{"point":{str(k):str(v) for k,v in point.items()},"rank":rank,
                     "transverse_determinant":str(determinant),"exact_Jacobian_match":True},
        "excess_component":{"free_parameter":["z","h","rho","sigma"],
                            "momentum":{name:[[str(z) for z in row] for row in matrix.tolist()]
                                        for name,matrix in zip("abcd",excess)},
                            "all13_cut_equations_zero":True,"generic_benchmark_rank":excess_rank,
                            "caution":"No ordinary transverse13-fold Leray residue at its smooth generic point; induced/composite residues require resolution"},
        "caution":"Rationality of one branch alone does not prove MPL closure; other branches, excess components, and summed cut periods remain separate",
    }
    (directory/"four-loop-graph14-cut.json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key not in ("momentum","transverse_Jacobian")})


if __name__ == "__main__":
    main()
