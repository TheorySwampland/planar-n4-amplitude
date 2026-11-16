# /// script
# dependencies = ["sympy==1.14.0", "networkx==3.4.2"]
# ///
"""Cut-edge topology, causal completion, and ribbon orders for graph 94."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import json
import re
import networkx as nx
import sympy as sp


def main():
    directory=Path(__file__).resolve().parent
    record=json.loads((directory/"four-loop-ff-cut-inventory.json").read_text())["graph"]["94"]
    edges=[tuple(edge) for edge in record["edge"]]
    la,lb,lc,ld,p1,p2,p3=sp.symbols("la lb lc ld p1 p2 p3")
    q=p1+p2+p3
    unknown=sp.symbols("k:"+str(len(edges)))
    value=dict(zip(edges,unknown))
    seed={('v1','v2'):la,('v1','v8'):lb,('v2','v5'):lc,('v6','v9'):ld,
          ('a1','v5'):-p1,('a2','v9'):-p2,('a3','v7'):-p3}
    equations=[value[edge]-momentum for edge,momentum in seed.items()]
    for vertex in sorted({v for edge in edges for v in edge}):
        if vertex.startswith('a'):
            continue
        equations.append(sum(value[edge] if edge[0]==vertex else -value[edge] if edge[1]==vertex else 0
                             for edge in edges)-(q if vertex=='vqi' else 0))
    solution=sp.solve(equations,unknown)
    forms=[sp.sympify(item,locals={str(v):v for v in (la,lb,lc,ld,p1,p2,p3)})
           for item in record['propagator_momenta_wolfram'].strip('{}').split(',')]
    edge_index={}
    edge_momentum={}
    for edge in edges:
        momentum=sp.expand(solution[value[edge]])
        edge_momentum[edge]=momentum
        matches=[i+1 for i,form in enumerate(forms) if sp.expand(momentum-form)==0 or sp.expand(momentum+form)==0]
        if matches:
            assert len(matches)==1
            edge_index[edge]=matches[0]
    cuts7={1,3,6,7,8,12,13}
    cuts6=cuts7-{6}
    graph=nx.Graph(edges)
    def components(cuts):
        opened=graph.copy()
        opened.remove_edges_from(edge for edge,index in edge_index.items() if index in cuts)
        return sorted((sorted(component) for component in nx.connected_components(opened)),key=str)
    comp7,comp6=components(cuts7),components(cuts6)
    assert comp7==comp6
    index7={vertex:i for i,vertices in enumerate(comp7) for vertex in vertices}
    self_loop=[index for edge,index in edge_index.items() if index in cuts7 and index7[edge[0]]==index7[edge[1]]]
    assert self_loop==[6]
    blocks={"Q":["vqi"],"C":["v1","v3","v8"],"A":["v2","v5"],"B":["v4","v6","v7","v9"]}
    block_of={vertex:name for name,vertices in blocks.items() for vertex in vertices}
    quotient6=[]
    for edge,index in edge_index.items():
        if index in cuts6:
            quotient6.append({"propagator":index,"block":[block_of[edge[0]],block_of[edge[1]]]})
    directed=nx.DiGraph([("Q","C"),("C","A"),("C","B"),("A","B")])
    assert nx.is_directed_acyclic_graph(directed)
    loop_count={}
    for name,vertices in blocks.items():
        induced=graph.subgraph(vertices)
        loop_count[name]=len(induced.edges)-len(induced.nodes)+1
    assert loop_count=={"Q":0,"C":0,"A":0,"B":1}

    # Preserve the cyclic orders induced by the actual leading-color ribbons.
    text=(directory/"source/arxiv-2112.09123v2/3_FormFactor_All_CK_Factors.m").read_text()
    body=text.split('colorfactors = {',1)[1].split('\n};',1)[0]
    color=body.split('(* top94 *)',1)[1].split('(* top95 *)',1)[0]
    def edge_list(source):
        return [tuple(sorted((a.strip(),b.strip()))) for a,b in re.findall(r'e\[([^,]+),\s*([^\]]+)\]',source)]
    factors=re.findall(r'\bf\[(.*?)\](?= f\[| tr\[)',color)
    cycles=[edge_list(factor) for factor in factors]+[edge_list(color.split('tr[',1)[1])]
    vertices=[next(iter(set(cycle[0]).intersection(*map(set,cycle[1:])))) for cycle in cycles]
    assert set(vertices)==set(block_of)
    halfedge=[]
    occurrence=defaultdict(list)
    vertex_halfedge={}
    for vertex,cycle in zip(vertices,cycles):
        ids=[]
        for edge in cycle:
            ids.append(len(halfedge)); occurrence[edge].append(len(halfedge)); halfedge.append((vertex,edge))
        vertex_halfedge[vertex]=ids
    def boundary_orders(rotation,selected):
        sigma={}
        alpha={}
        labels={}
        active=[]
        for vertex in selected:
            ids=vertex_halfedge[vertex]
            for a in ids:
                sigma[a]=rotation[a]; active.append(a)
        dummy=len(halfedge)
        for edge,ids in occurrence.items():
            within=[i for i in ids if halfedge[i][0] in selected]
            if len(within)==2:
                alpha[within[0]]=within[1]; alpha[within[1]]=within[0]
            elif len(within)==1:
                original=within[0]
                alpha[original]=dummy; alpha[dummy]=original; sigma[dummy]=dummy
                labels[dummy]=("p"+next(v[1:] for v in edge if v.startswith('a'))
                               if any(v.startswith('a') for v in edge) else "cut"+str(edge_index[edge]))
                active.append(dummy); dummy+=1
        seen=set(); boundaries=[]; empty=0
        for start in active:
            if start in seen:
                continue
            current=start; word=[]
            while current not in seen:
                seen.add(current)
                if current in labels:
                    word.append(labels[current])
                current=sigma[alpha[current]]
            if word:
                boundaries.append(word)
            else:
                empty+=1
        return boundaries,empty
    ribbons=[]
    for orientation in product((0,1),repeat=9):
        rotation={}
        for i,vertex in enumerate(vertices):
            ids=vertex_halfedge[vertex]
            ordered=list(reversed(ids)) if i<9 and orientation[i] else ids
            for first,second in zip(ordered,ordered[1:]+ordered[:1]):
                rotation[first]=second
        global_boundary,empty=boundary_orders(rotation,set(vertices))
        if empty!=4 or len(global_boundary)!=1 or len(global_boundary[0])!=3:
            continue
        boundary=global_boundary[0]
        pivot=boundary.index('p1'); boundary=boundary[pivot:]+boundary[:pivot]
        if boundary!=['p1','p2','p3']:
            continue
        local={name:boundary_orders(rotation,set(vs)) for name,vs in blocks.items()}
        ribbons.append({"orientation":list(orientation),"sign":(-1)**sum(orientation),
                        "block_boundary":{name:{"order":entry[0],"internal_color_face":entry[1]}
                                          for name,entry in local.items()}})
    assert len(ribbons)==2 and sum(item['sign'] for item in ribbons)==-2
    # One R-symmetry index: eliminate the two cut Grassmann variables at
    # Q, A, B. Their block diagonal determinant gives the fourth power below.
    hs,js,aas,aps,ys,rs=[sp.Matrix(sp.symbols(name+"1 "+name+"2")) for name in ("h","j","a","ap","y","r")]
    sewing_matrix=sp.diag(sp.Matrix.hstack(hs,js),sp.Matrix.hstack(-aas,-aps),sp.Matrix.hstack(-ys,-rs))
    bracket=lambda first,second: sp.Matrix.hstack(first,second).det()
    sewing_determinant=sp.factor(sewing_matrix.det())
    assert sp.expand(sewing_determinant-bracket(hs,js)*bracket(aas,aps)*bracket(ys,rs))==0
    positive_label={1:"a",3:"ap=c-a",7:"j2=q-c",8:"y",12:"h",13:"j=q-h"}
    result={
        "scope":"Graph-topological obstruction for the seven-cut cycle and a separating six-cut completion",
        "edge_momentum":[{"edge":list(edge),"momentum":str(edge_momentum[edge]),"propagator":edge_index.get(edge)} for edge in edges],
        "seven_cut":sorted(cuts7),"six_cut":sorted(cuts6),"uncut_component":comp7,
        "nonseparating_cut_propagator":self_loop,
        "single_cut_cycle":{"vertex":["v4","v6","v9","v7","v4"],"propagator":[6,9,11,10]},
        "six_cut_quotient":quotient6,"six_cut_block_loop_count":loop_count,
        "six_cut_positive_energy_order":["Q","C","A","B"],
        "positive_energy_phase_space":"Phi2(q;h,q-h) Phi2(P23;y,P23-y) Phi2(c;a,c-a), c=p1+y",
        "six_cut_block":["F2 tree MHV","A5 tree MHV","A4 tree MHV","A4 one-loop MHV"],
        "Grassmann_degree":{"six_cut":4*8-6*4,"seven_cut_all_MHV":4*8-7*4,"required_total":8},
        "leading_color_ribbon":ribbons,
        "sewing_numerator":"<h,q-h>^4 <a,c-a>^4 <y,q-c>^4",
        "one_R_symmetry_sewing_determinant":str(sewing_determinant),
        "exact_sewing_determinant_identity":True,
        "positive_cut_label":positive_label,
        "sewing_kernel":"PT(p1,p2,p3) * sewing_numerator / [PT(h,q-h) PT(C_order) PT(A_order) PT(B_order)]",
        "ribbon_weight_caution":"The displayed signs are graph94's cubic color expansion, not a determination of every color weight in the full six-cut state sum",
        "box_invariant":{"S":"s23","T":"(y-p2)^2","z":"-T/S in [0,1] on positive two-body phase space"},
        "cycle_caution":"The seven-cut is a forward generalized residue, not a union of separating Cutkosky cuts; its single-cut box term needs a causal completion/prescription",
    }
    (directory/"graph94-pushforward-cycle.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
