# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Screen genuine two-loop seven-propagator fibers in physical four-loop data.

The other two loop four-vectors remain parameters. Passing this necessary
screen does not certify genus one or a surviving physical elliptic period.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import re

import sympy as sp


DIRECTORY = Path(__file__).resolve().parent
SOURCE = DIRECTORY/"four-loop-ff-cut-inventory.json"
NAMES = ("la","lb","lc","ld","p1","p2","p3")
SYMBOL = sp.symbols(" ".join(NAMES))
LOCAL = dict(zip(NAMES,SYMBOL))


def vector(expression):
    expression = re.sub(r"(?<=\d)\s+(?=[a-z(])","*",expression.strip())
    assert set(re.findall(r"[a-zA-Z]\w*",expression)) <= set(NAMES)
    assert not re.search(r"[^\w\s+*/().-]",expression)
    polynomial = sp.Poly(sp.sympify(expression,locals=LOCAL),*SYMBOL)
    assert polynomial.total_degree()<=1 and polynomial.coeff_monomial((0,)*7)==0
    return tuple(Fraction(polynomial.coeff_monomial(z)) for z in SYMBOL)


def expression(momentum):
    return str(sp.expand(sum(sp.Rational(value.numerator,value.denominator)*z
                            for value,z in zip(momentum,SYMBOL))))


def null_identically(momentum):
    # Passive loop momenta are generic uncut four-vectors. If they cancel,
    # a linear combination of three generic external null momenta is null
    # identically only when at most one external coefficient survives.
    return not any(momentum[:4]) and sum(bool(value) for value in momentum[4:])<=1


def canonical(momentum):
    first = next(value for value in momentum if value)
    return tuple(value/first for value in momentum)


def main():
    data = json.loads(SOURCE.read_text())
    momentum = {label:[vector(value) for value in graph["propagator_momenta_wolfram"].strip("{}").split(",")]
                for label,graph in data["graph"].items()}
    count = Counter()
    rejection = []
    candidates = []
    graph_support = {label:set(map(canonical,values)) for label,values in momentum.items()}
    for label,graph in data["graph"].items():
        if not graph["leading_color_nonzero"] or graph["internal_bridge"]:
            continue
        count["physical_graph_count"] += 1
        values = momentum[label]
        for first,second in combinations(range(4),2):
            left = [i for i,p in enumerate(values) if p[first] and not p[second]]
            right = [i for i,p in enumerate(values) if p[second] and not p[first]]
            mixed = [i for i,p in enumerate(values) if p[first] and p[second]]
            if len(left)<3 or len(right)<3 or not mixed:
                continue
            count["routing_pair_with_three_three_mixed"] += 1
            def triples(indices,coordinate):
                result = []
                for choice in combinations(indices,3):
                    normalized = [tuple(value/values[i][coordinate] for value in values[i]) for i in choice]
                    differences = [tuple(a-b for a,b in zip(normalized[i],normalized[j]))
                                   for i,j in combinations(range(3),2)]
                    if not any(map(null_identically,differences)):
                        result.append((choice,normalized,differences))
                return result
            for (aa,an,ad),(bb,bn,bd),middle in product(triples(left,first),triples(right,second),mixed):
                count["seven_cut_choices_passing_corner_screen"] += 1
                central = []
                for i,j in product(aa,bb):
                    ca,cb = values[middle][first]/values[i][first],values[middle][second]/values[j][second]
                    defect = tuple(z-ca*x-cb*y for z,x,y in zip(values[middle],values[i],values[j]))
                    if not any(defect):
                        central.append({"left":i+1,"right":j+1,"coefficient":[str(ca),str(cb)]})
                record = {"graph":int(label),"active_loop":[NAMES[first],NAMES[second]],
                          "passive_loop":[NAMES[i] for i in range(4) if i not in (first,second)],
                          "left_index":[i+1 for i in aa],"right_index":[i+1 for i in bb],
                          "mixed_index":middle+1}
                if central:
                    count["central_spinor_factorization_rejection"] += 1
                    rejection.append(dict(record,witness=central))
                    continue
                chosen = set(aa+bb+(middle,))
                support = {canonical(values[i]) for i in chosen}
                record.update({
                    "operator_interior":not graph["external_cofacial_planar"],
                    "leading_color_coefficient":graph["leading_color_coefficient"],
                    "normalized_left":[expression(p) for p in an],
                    "normalized_right":[expression(p) for p in bn],
                    "mixed_momentum":expression(values[middle]),
                    "left_corner_difference":[expression(p) for p in ad],
                    "right_corner_difference":[expression(p) for p in bd],
                    "all_active_propagator_count":len(left)+len(right)+len(mixed),
                    "uncut_active_index":[i+1 for i in left+right+mixed if i not in chosen],
                    "uncut_active_momentum":[expression(values[i]) for i in left+right+mixed if i not in chosen],
                    "uncut_passive_index":[i+1 for i in range(13) if i not in left+right+mixed],
                    "exact_routing_support_graph":[int(j) for j,support_j in graph_support.items() if support <= support_j],
                    "exact_routing_leading_color_support":[int(j) for j,support_j in graph_support.items()
                                                           if support <= support_j and data["graph"][j]["leading_color_nonzero"]],
                    "numerator_master_combination":graph["numerator_master_combination_wolfram"],
                })
                candidates.append(record)
    candidates.sort(key=lambda record:(not record["operator_interior"],record["all_active_propagator_count"],record["graph"],record["active_loop"]))
    count["remaining_candidate_count"] = len(candidates)
    assert count["physical_graph_count"]==49
    assert count["seven_cut_choices_passing_corner_screen"]==len(rejection)+len(candidates)
    result = {
        "scope":"Necessary heptacut-fiber screen using the six pairs of supplied loop-routing coordinates; passive loops are not put on shell",
        "source":"four-loop-ff-cut-inventory.json",
        "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "corner_test":"No pair difference of normalized cut momenta is identically null at generic passive-loop and external kinematics",
        "central_rejection":"If mixed=ca*left+cb*right, its on-shell equation factors as <left,right>*[left,right]=0",
        "caution":"Passing the screen does not prove nonempty smooth triple conics, smooth genus-one coupling, nonzero physical numerator, or survival after graph aggregation",
        "summary":dict(count),"candidate":candidates,"central_rejection_witness":rejection,
    }
    (DIRECTORY/"physical-subcut-search.json").write_text(json.dumps(result,indent=2)+"\n")
    print(result["summary"])
    print("candidate graph/loop/indices",[(x["graph"],x["active_loop"],x["left_index"],x["right_index"],x["mixed_index"]) for x in candidates])


if __name__ == "__main__":
    main()
