# /// script
# dependencies = ["networkx==3.4.2"]
# ///
"""Extract physical leading-color four-loop form-factor cut topologies.

The source color factors are expanded as double-line ribbon graphs. This
does not infer a cut period from an individual cubic diagram.
"""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import hashlib
import json
import re

import networkx as nx

DIRECTORY = Path(__file__).resolve().parent
SOURCE = DIRECTORY/'source/arxiv-2112.09123v2/3_FormFactor_All_CK_Factors.m'


def edges(text):
    return [tuple(sorted(part.strip() for part in pair))
            for pair in re.findall(r'e\[([^,]+),\s*([^\]]+)\]',text)]


def sections(text,name):
    body = text.split(name+' = {',1)[1].split('\n};',1)[0]
    matches = list(re.finditer(r'\(\* top(\d+) \*\)',body))
    return {int(match.group(1)):body[match.end():matches[i+1].start() if i+1<len(matches) else len(body)].strip().rstrip(',')
            for i,match in enumerate(matches)}


def color_polynomial(text):
    factors = re.findall(r'\bf\[(.*?)\](?= f\[| tr\[)',text)
    cycles = [edges(factor) for factor in factors]
    assert len(cycles)==9 and all(len(cycle)==3 for cycle in cycles)
    cycles.append(edges(text.split('tr[',1)[1]))
    assert len(cycles[-1])==2
    occurrence = defaultdict(list)
    rotation = []
    for cycle in cycles:
        ids = []
        for edge in cycle:
            halfedge = len(rotation)
            occurrence[edge].append(halfedge)
            rotation.append(None)
            ids.append(halfedge)
        for first,second in zip(ids,ids[1:]+ids[:1]):
            rotation[first]=second
    external = {}
    alpha = {}
    for edge,ids in occurrence.items():
        if len(ids)==1:
            label = next(label for label in edge if label.startswith('a'))
            end=len(rotation)
            rotation.append(end)
            alpha[end]=ids[0]
            alpha[ids[0]]=end
            external[end]=label
        else:
            assert len(ids)==2
            alpha[ids[0]],alpha[ids[1]]=ids[1],ids[0]
    result = Counter()
    for orientation in product((0,1),repeat=9):
        sigma=rotation.copy()
        for index,reverse in enumerate(orientation):
            if reverse:
                ids=list(range(3*index,3*index+3))
                for first,second in zip(ids,ids[-1:]+ids[:-1]):
                    sigma[first]=second
        seen=set(); empty=0; traces=[]
        for halfedge in range(len(sigma)):
            if halfedge in seen: continue
            current=halfedge; trace=[]
            while current not in seen:
                seen.add(current)
                if current in external: trace.append(external[current])
                current=sigma[alpha[current]]
            if trace: traces.append(trace)
            else: empty+=1
        # A single-generator trace vanishes for SU(N). The U(1) part of each
        # internal completeness relation vanishes at a commutator vertex.
        if len(traces)!=1 or len(traces[0])!=3: continue
        trace=traces[0]; pivot=trace.index('a1'); trace=trace[pivot:]+trace[:pivot]
        ordering=1 if trace==['a1','a2','a3'] else -1
        result[empty,ordering] += (-1)**sum(orientation)
    assert all(result[power,1]==-result[power,-1] for power,_ in result)
    return {power:value for (power,sign),value in sorted(result.items()) if sign==1 and value}


def main():
    text=SOURCE.read_text()
    color=sections(text,'colorfactors')
    propagator=sections(text,'propagatorlists')
    momentum=sections(text,'rulesFromEdgeToMomentum')
    numerator=sections(text,'numeratorfactors')
    assert set(color)==set(propagator)==set(momentum)==set(numerator)==set(range(1,230))
    output={'source':'arXiv:2112.09123v2, 3_FormFactor_All_CK_Factors.m',
            'sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            'scope':'Color-filtered physical topology inventory; no non-MPL period conclusion',
            'graph':{}}
    for index in color:
        polynomial=color_polynomial(color[index])
        graph=nx.Graph(); graph.add_edges_from(set(edges(color[index])))
        leaves=[vertex for vertex in graph if vertex.startswith('a')]
        assert len(leaves)==3 and len(graph)==13
        internal=graph.copy(); internal.remove_nodes_from(leaves)
        # The q insertion is bivalent; its momentum is external, so retain it
        # for graph topology rather than confusing it with a vacuum vertex.
        bridges=list(nx.bridges(internal))
        bridge_channels=[]
        for first,second in bridges:
            cut_graph=graph.copy(); cut_graph.remove_edge(first,second)
            parts=list(nx.connected_components(cut_graph))
            assert len(parts)==2
            external_side=next(part for part in parts if 'vqi' not in part)
            ports=sorted(set(external_side)&set(leaves))
            bridge_channels.append({'edge':[first,second], 'outgoing_external_leg':ports,
                                    'invariant':'s'+''.join(port[1:] for port in ports)})
        full_planar=graph.copy(); full_planar.add_node('qexternal')
        full_planar.add_edge('qexternal','vqi')
        full_planar.add_node('boundary')
        full_planar.add_edges_from(('boundary',leaf) for leaf in leaves+['qexternal'])
        qinterior=graph.copy(); qinterior.add_node('boundary')
        qinterior.add_edges_from(('boundary',leaf) for leaf in leaves)
        output['graph'][index]={
            'color_polynomial':{str(power):value for power,value in polynomial.items()},
            'leading_color_coefficient':polynomial.get(4,0),
            'leading_color_nonzero':bool(polynomial.get(4)),
            'external_cofacial_planar':nx.check_planarity(full_planar)[0],
            'q_interior_planar':nx.check_planarity(qinterior)[0],
            'internal_bridge':bridges,
            'bridge_channel':bridge_channels,
            'edge':[list(edge) for edge in sorted(set(edges(color[index])))],
            'propagator_momenta_wolfram':propagator[index],
            'momentum_seed_wolfram':momentum[index],
            'numerator_master_combination_wolfram':numerator[index],
        }
    leading=[index for index,record in output['graph'].items() if record['leading_color_nonzero']]
    output['summary']={'topology_count':len(color),'leading_color_count':len(leading),
        'zero_color_count':sum(not record['color_polynomial'] for record in output['graph'].values()),
        'leading_external_cofacial_planar_count':sum(output['graph'][i]['external_cofacial_planar'] for i in leading),
        'leading_q_interior_only_count':sum(output['graph'][i]['q_interior_planar'] and not output['graph'][i]['external_cofacial_planar'] for i in leading),
        'leading_with_internal_bridge':[i for i in leading if output['graph'][i]['internal_bridge']],
        'leading_bridge_free':[i for i in leading if not output['graph'][i]['internal_bridge']],
        'leading_bridge_free_q_interior_only':[i for i in leading
            if not output['graph'][i]['internal_bridge'] and not output['graph'][i]['external_cofacial_planar']],
        'leading_topology':leading}
    assert len(leading)==76
    assert output['summary']['zero_color_count']==43
    assert all(len(channel['outgoing_external_leg'])==2 for i in leading
               for channel in output['graph'][i]['bridge_channel'])
    (DIRECTORY/'four-loop-ff-cut-inventory.json').write_text(json.dumps(output,indent=2)+'\n')
    print(output['summary'])


if __name__=='__main__':
    main()
