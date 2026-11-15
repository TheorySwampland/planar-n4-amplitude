# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Exact dilogarithm representatives for finite-source cobracket factors."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from pathlib import Path
import json
import sympy as sp

HERE=Path(__file__).resolve().parent
u,v,x,t=sp.symbols("u v x tau")
w=1-u-v
s=1-u
source=json.loads((HERE/"qbar-source-assembly.json").read_text())
mapping=json.loads((HERE/"qbar-finite-even.json").read_text())["substitution"]
old_polynomial={i:sp.sympify(value.replace("^","**"))
                for i,value in enumerate(source["basis"]) if 1<=i<=18}
old_canonical={sp.Poly(value,u,v,x).monic().as_expr():i for i,value in old_polynomial.items()}
old_image={int(index):{name:F(value) for name,value in image.items()} for index,image in mapping.items()}
tau_names=["u","v","w","1-u","1-v","1-w","tau","1+tau","tau+u","1+u*tau",
           "u*tau+u+v","u+(1-v)*tau","u+(1-v)^2*tau","u*tau+(u+v)^2"]
tau_expression={name:sp.sympify(name.replace("^","**"),locals={"u":u,"v":v,"w":w,"tau":t}) for name in tau_names}
tau_canonical={sp.Poly(value,u,v,t).monic().as_expr():name for name,value in tau_expression.items()}


@cache
def log_old(expression):
    expression=sp.cancel(expression)
    result=defaultdict(F)
    for sign,polynomial in ((1,sp.numer(expression)),(-1,sp.denom(expression))):
        for factor,power in sp.factor_list(polynomial,u,v,x)[1]:
            canonical=sp.Poly(factor,u,v,x).monic().as_expr()
            if canonical not in old_canonical:
                return None
            for name,exponent in old_image[old_canonical[canonical]].items():
                result[name]+=sign*power*exponent
    return {name:value for name,value in result.items() if value}


@cache
def log_tau(expression):
    expression=sp.cancel(expression)
    result=defaultdict(F)
    for sign,polynomial in ((1,sp.numer(expression)),(-1,sp.denom(expression))):
        for factor,power in sp.factor_list(polynomial,u,v,t)[1]:
            canonical=sp.Poly(factor,u,v,t).monic().as_expr()
            if canonical not in tau_canonical:
                return None
            result[tau_canonical[canonical]]+=sign*power
    return {name:value for name,value in result.items() if value}


def exterior(first,last):
    result=defaultdict(F)
    for a,ca in first.items():
        for b,cb in last.items():
            if a==b:
                continue
            pair=tuple(sorted((a,b)))
            result[pair]-=ca*cb*(1 if (a,b)==pair else -1)
    return {pair:value for pair,value in result.items() if value}


def cross_ratio(a,b,c,d):
    if a==sp.oo:return (c-d)/(c-b)
    if b==sp.oo:return (c-d)/(a-d)
    if c==sp.oo:return (a-b)/(a-d)
    if d==sp.oo:return (a-b)/(c-b)
    return (a-b)*(c-d)/((a-d)*(c-b))


def main():
    candidates={}
    def add(argument,chart):
        argument=sp.cancel(argument)
        if argument in (0,1):
            return
        letter=log_tau if chart=="tau" else log_old
        first,last=letter(1-argument),letter(argument)
        if first is None or last is None:
            return
        vector=exterior(first,last)
        if not vector:
            return
        leading=vector[min(vector)]
        key=tuple((pair,value/leading) for pair,value in sorted(vector.items()))
        cost=(len(vector),sp.count_ops(argument),len(str(argument)))
        if key not in candidates or cost<candidates[key]["cost"]:
            candidates[key]={"argument":argument,"chart":chart,"vector":vector,"first":first,"last":last,"cost":cost}

    for item in json.loads((HERE/"qbar-trilog-candidate.json").read_text()):
        add(sp.sympify(item["argument"],locals={"u":u,"v":v,"x":x}),"x")
    print("Existing dilog directions",len(candidates),flush=True)
    poles=[0,-1,-u,-1/u,-(u+v)/u,-u/(1-v),sp.oo]
    for a,b,c in permutations(poles,3):
        add(cross_ratio(t,a,b,c),"tau")
    for a,b,c,d in permutations(poles,4):
        add(cross_ratio(a,b,c,d),"tau")
    ordered=sorted(candidates.values(),key=lambda item:(item["cost"],str(item["argument"])))
    print("Candidate direction count",len(ordered),flush=True)
    factor_data=json.loads((HERE/"qbar-finite-cobracket.json").read_text())["sector"]["full"]["wedge_factorization"]
    targets={f"{i+1}_{side}":{tuple(pair):F(value) for pair,value in item[side]}
             for i,item in enumerate(factor_data) for side in ("left","right")}
    pairs=sorted(set().union(*(item["vector"] for item in ordered),*(vector for vector in targets.values())))
    matrix=sp.Matrix([[item["vector"].get(pair,0) for item in ordered] for pair in pairs])
    rhs=sp.Matrix([[vector.get(pair,0) for vector in targets.values()] for pair in pairs])
    reduced,pivots=matrix.row_join(rhs).rref()
    rank=sum(p<len(ordered) for p in pivots)
    print("Dilog rank",rank,"pair rows",len(pairs),flush=True)
    result={"scope":"Dilogarithm exterior symbols for the fourteen full cobracket factors",
            "normalization":"deltaLi2(z)=-[1-z] wedge[z]",
            "candidate_direction_count":len(ordered),"candidate_rank":rank,"factor":{},
            "candidate":[{"argument":str(item["argument"]),"chart":item["chart"],
                          "wedge":[[list(pair),str(value)] for pair,value in sorted(item["vector"].items())],
                          "log_argument":{name:str(value) for name,value in item["last"].items()},
                          "log_one_minus_argument":{name:str(value) for name,value in item["first"].items()}}
                         for item in ordered]}
    for k,(name,target) in enumerate(targets.items()):
        column=len(ordered)+k
        consistent=all(reduced[row,column]==0 for row in range(rank,reduced.rows))
        if not consistent:
            result["factor"][name]={"complete":False}
            print(name,"INCOMPLETE",flush=True)
            continue
        solution={p:F(reduced[row,column]) for row,p in enumerate(pivots[:rank]) if reduced[row,column]}
        reconstruction=defaultdict(F)
        for index,coefficient in solution.items():
            for pair,value in ordered[index]["vector"].items():
                reconstruction[pair]+=coefficient*value
        reconstruction={pair:value for pair,value in reconstruction.items() if value}
        if reconstruction!=target:
            raise ValueError("Dilog factor reconstruction failed")
        result["factor"][name]={"complete":True,"term":[
            {"candidate":index,"coefficient":str(coefficient),"argument":str(ordered[index]["argument"]),"chart":ordered[index]["chart"]}
            for index,coefficient in solution.items()],
            "reconstruction":True}
        print(name,len(solution),flush=True)
    (HERE/"qbar-dilog-factor.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
