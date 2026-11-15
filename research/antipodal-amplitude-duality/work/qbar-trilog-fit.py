# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Fit single-regulator-log primitive tensors with classical trilogarithms."""

from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import json
import sympy as sp

HERE=Path(__file__).resolve().parent
u,v,x=sp.symbols("u v x")
w=1-u-v
s=1-u
data=json.loads((HERE/"qbar-source-assembly.json").read_text())
polynomial={i:sp.sympify(text.replace("^","**")) for i,text in enumerate(data["basis"]) if i and i<=14}
canonical={sp.Poly(f,u,v,x).monic().as_expr():i for i,f in polynomial.items()}

@lru_cache(None)
def letters(expression):
    expression=sp.cancel(expression)
    result=defaultdict(int)
    for expr,sign in [(sp.numer(expression),1),(sp.denom(expression),-1)]:
        for factor,power in sp.factor_list(expr,u,v,x)[1]:
            key=sp.Poly(factor,u,v,x).monic().as_expr()
            if key not in canonical:
                return None
            result[canonical[key]]+=sign*power
    return {key:val for key,val in result.items() if val}

def li3(expression):
    first=letters(sp.cancel(1-expression)); last=letters(expression)
    if first is None or last is None:return None
    out=defaultdict(int)
    for (a,ca),(b,cb),(c,cc) in product(first.items(),last.items(),last.items()):
        out[a,b,c]-=ca*cb*cc
    return {word:c for word,c in out.items() if c}

def lie(symbol):
    out=defaultdict(lambda: sp.S.Zero)
    for (a,b,c),coefficient in symbol.items():
        out[a,b,c]+=coefficient
        out[b,a,c]-=coefficient
        out[b,c,a]-=coefficient
        out[c,b,a]+=coefficient
    return {word:c for word,c in out.items() if c}

def main():
    pole=[0,-1,-u,w/v,u*w/v,sp.oo]
    candidates={}
    def add(z):
        z=sp.cancel(z)
        if z in (0,1):return
        if z in candidates:return
        tensor=li3(z)
        if tensor:candidates[z]=tensor
    def cross_ratio(a,b,c,d):
        if a==sp.oo:return (c-d)/(c-b)
        if b==sp.oo:return (c-d)/(a-d)
        if c==sp.oo:return (a-b)/(a-d)
        if d==sp.oo:return (a-b)/(c-b)
        return (a-b)*(c-d)/((a-d)*(c-b))
    for p,q,r in permutations(pole,3):
        add(cross_ratio(x,p,q,r))
    for p,q,r,t in permutations(pole,4):
        add(cross_ratio(p,q,r,t))
    zp=v*(x+1)/s;zm=(v*x-u*w)/(s*x)
    tau=(v*x-u*w)*(x+1)/((w-v*x)*(x+u))
    tau_pole=[0,-1,-u,-1/u,sp.oo]
    for p,q,r in permutations(tau_pole,3):
        add(cross_ratio(tau,p,q,r))
    for z in [zp,zm,zp/zm,(1-zp)/(1-zm),zp*(1-zm)/(zm*(1-zp)),-tau/u,-u*tau,-tau]:
        for t in [z,1-z,1/z,1/(1-z),z/(z-1),(z-1)/z]:
            add(t)
    print("Candidate count",len(candidates),flush=True)
    (HERE/"qbar-trilog-candidate.json").write_text(json.dumps([
        {"argument":str(argument),"symbol":[[list(word),value] for word,value in sorted(symbol.items())]}
        for argument,symbol in candidates.items()
    ],separators=(",",":"))+"\n")
    target={}
    for name in ["triangle2","even2","triangle1","even1","even4"]:
        target[name]={tuple(word):sp.Rational(value,data["common_denominator"]) for word,value in data["component_log_coefficient"][name]["1"]}
    columns=[lie(symbol) for symbol in candidates.values()]
    target_lie={name:lie(symbol) for name,symbol in target.items()}
    rows=sorted(set().union(*[set(col) for col in columns],*[set(col) for col in target_lie.values()]))
    row_index={word:i for i,word in enumerate(rows)}
    entries={(row_index[word],j):value for j,col in enumerate(columns) for word,value in col.items()}
    matrix=sp.MutableSparseMatrix(len(rows),len(columns),entries)
    print("Lie matrix shape",matrix.shape,flush=True)
    arguments=list(candidates)
    output={"candidate_count":len(candidates),"lie_row_count":len(rows),"fit":{}}
    # One row reduction accommodates every target at once.
    rhs=sp.Matrix([[target_lie[name].get(word,0) for name in target] for word in rows])
    augmented=matrix.row_join(rhs)
    reduced,pivots=augmented.rref()
    rank=sum(p<len(columns) for p in pivots)
    print("Candidate primitive rank",rank,flush=True)
    for offset,name in enumerate(target):
        target_column=len(columns)+offset
        consistent=all(reduced[i,target_column]==0 for i in range(rank,reduced.rows))
        print(name,"primitive fit",consistent,flush=True)
        if not consistent:
            output["fit"][name]={"complete":False}
            continue
        solution={arguments[p]:reduced[i,target_column] for i,p in enumerate(pivots[:rank]) if reduced[i,target_column]}
        residual=defaultdict(lambda: sp.S.Zero,target[name])
        for arg,coefficient in solution.items():
            for word,value in candidates[arg].items():residual[word]-=coefficient*value
        residual={word:value for word,value in residual.items() if value}
        if lie(residual):raise ValueError("Primitive reconstruction failed")
        output["fit"][name]={
            "complete":True,
            "li3":[{"argument":str(arg),"coefficient":str(coefficient)} for arg,coefficient in solution.items()],
            "product_residual":[[list(word),str(coefficient)] for word,coefficient in sorted(residual.items())],
        }
    (HERE/"qbar-trilog-fit.json").write_text(json.dumps(output,indent=2)+"\n")

if __name__=="__main__":main()
