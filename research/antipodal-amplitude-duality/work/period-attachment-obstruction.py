# /// script
# dependencies = ["networkx==3.7"]
# ///
"""A boundary-attachment obstruction for the planar Brown--Schnetz K3 graph.

Extract the graph from the original EPS, not from a redrawn guessed topology.
This tests a direct scalar-denominator embedding, not the full N=4 amplitude.
"""

from collections import Counter
from math import cos, hypot, pi, sin
from pathlib import Path
import hashlib
import json
import re

import networkx as nx


DIRECTORY = Path(__file__).resolve().parent
SOURCE = DIRECTORY/"source/arxiv-1006.4064v2/9loopPlanar.eps"
EXPECTED_SHA = "2283c85a671af3411d435118c9fcb657b5cd75a003c39f826f6eaa61f2901d71"
VERTEX = {
    "A":(2700,900), "B":(8400,900), "C":(5700,2115),
    "D":(2700,3300), "E":(5700,3300), "F":(8400,3300),
    "G":(10500,3300), "H":(8400,5400), "I":(4200,5100),
    "J":(7200,4500),
}


def canonical_cycle(cycle):
    variants = []
    for direction in (list(cycle),list(reversed(cycle))):
        variants.extend(tuple(direction[i:]+direction[:i]) for i in range(len(direction)))
    return min(variants)


def edge_set(cycle):
    return {tuple(sorted((cycle[i],cycle[(i+1)%len(cycle)]))) for i in range(len(cycle))}


def main():
    payload = SOURCE.read_bytes()
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA
    text = payload.decode().split("% Fig objects follow",1)[1]
    declared = {(float(a),float(b)) for a,b in re.findall(r"n ([\d.]+) ([\d.]+) 60 60 0 360 DrawEllipse",text)}
    assert declared == set(VERTEX.values())
    def label(point):
        distance,name = min((hypot(point[0]-a,point[1]-b),name) for name,(a,b) in VERTEX.items())
        # The original circle for C is 15 units below its segment endpoint.
        assert distance < 16, (point,distance)
        return name
    edges = set()
    for block in re.findall(r"% Polyline\s*(.*?)(?=%|\Z)",text,re.S):
        points = [(float(a),float(b)) for a,b,_ in re.findall(r"([\d.]+) ([\d.]+) ([ml])",block)]
        for a,b in zip(points,points[1:]):
            edges.add(tuple(sorted((label(a),label(b)))))
    for cx,cy,radius,first,last in re.findall(r"n ([\d.]+) ([\d.]+) ([\d.]+) ([-\d.]+) ([-\d.]+) arcn",text):
        cx,cy,radius,first,last = map(float,(cx,cy,radius,first,last))
        endpoint = lambda angle:(cx+radius*cos(angle*pi/180),cy+radius*sin(angle*pi/180))
        edges.add(tuple(sorted((label(endpoint(first)),label(endpoint(last))))))
    expected = {tuple(sorted(e)) for e in ("IH","DI","IJ","GF","AD","AC","CE","DC","CB","BF","FJ","JH","HG","GB","BA","EI","EF","AH")}
    assert edges == expected
    graph = nx.Graph(sorted(edges))
    planar,embedding = nx.check_planarity(graph)
    assert planar and nx.node_connectivity(graph) == 3
    seen = set()
    faces = []
    for edge in embedding.edges():
        if edge not in seen:
            faces.append(canonical_cycle(embedding.traverse_face(*edge,seen)))
    faces = sorted(faces)
    assert Counter(map(len,faces)) == {3:4,4:6}
    triangles = [face for face in faces if len(face)==3]
    records = []
    for outer in faces:
        untouched = [face for face in triangles if not edge_set(face)&edge_set(outer)]
        assert len(untouched) >= 2
        records.append({"outer_face":list(outer),"persistent_inner_triangle":[list(face) for face in untouched]})
    g8 = nx.Graph((int(s[0]),int(s[1])) for s in
                  "12 13 14 25 27 34 58 78 89 59 49 47 35 36 67 69".split())
    assert not nx.check_planarity(g8)[0]
    record = {
        "scope":"Direct planar boundary attachment/subdivision of the unmodified G9 scalar core",
        "source":"arXiv:1006.4064v2, section6.3, 9loopPlanar.eps",
        "source_sha256":EXPECTED_SHA,"vertex_coordinate":VERTEX,
        "edge":[list(edge) for edge in sorted(edges)],
        "vertices":len(graph),"edges":graph.number_of_edges(),
        "loops":graph.number_of_edges()-len(graph)+1,"planar":True,
        "vertex_connectivity":3,"face":[list(face) for face in faces],
        "outer_face_test":records,"minimum_persistent_inner_triangle":min(len(r["persistent_inner_triangle"]) for r in records),
        "local_dci_weight_requirement":"denominator_degree - polynomial_numerator_degree = 4",
        "persistent_triangle_degree":3,"polynomial_dci_numerator_possible":False,
        "eight_loop_G8_planar":False,
        "caution":"No conclusion about completed topologies, graph minors, nonplanar-color form factors, or the full observable",
    }
    (DIRECTORY/"period-attachment-obstruction.json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:record[key] for key in ("vertices","edges","loops","planar","vertex_connectivity","minimum_persistent_inner_triangle","polynomial_dci_numerator_possible")})


if __name__ == "__main__":
    main()
