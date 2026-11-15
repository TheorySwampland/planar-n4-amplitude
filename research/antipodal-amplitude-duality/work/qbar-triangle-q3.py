# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Compare the triangle single logarithm with the Chavez-Duhr Q3 symbol."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sympy as sp
a,b=sp.symbols("a b")
HERE=Path(__file__).resolve().parent
basis=[a,b,1-a,1-b,a-b]
factor_index={sp.Poly(f,a,b).monic().as_expr():i for i,f in enumerate(basis)}
@lru_cache(None)
def letter(expr):
    expr=sp.cancel(expr)
    if expr==0:raise ValueError("zero symbol letter")
    out=defaultdict(int)
    for polynomial,sign in [(sp.numer(expr),1),(sp.denom(expr),-1)]:
        for factor,power in sp.factor_list(polynomial,a,b)[1]:
            out[factor_index[sp.Poly(factor,a,b).monic().as_expr()]]+=sign*power
    return {(i,):Q(c) for i,c in out.items() if c}
def add(*items):
    out=defaultdict(Q)
    for S,c in items:
        for w,v in S.items():out[w]+=c*v
    return {w:v for w,v in out.items() if v}
def tensor(A,B):
    out=defaultdict(Q)
    for w,c in A.items():
        for v,d in B.items():out[w+v]+=c*d
    return {w:c for w,c in out.items() if c}
@lru_cache(None)
def shuf(a,b):
    if not a:return (b,)
    if not b:return (a,)
    return tuple((a[0],)+w for w in shuf(a[1:],b))+tuple((b[0],)+w for w in shuf(a,b[1:]))
def mul(A,B):
    out=defaultdict(Q)
    for w,c in A.items():
        for v,d in B.items():
            for t in shuf(w,v):out[t]+=c*d
    return {w:c for w,c in out.items() if c}
def power(A,n):
    S={():Q(1)}
    for _ in range(n):S=mul(S,A)
    return S
def li(n,z):
    out=add((letter(1-z),-1))
    for _ in range(n-1):out=tensor(out,letter(z))
    return out
@lru_cache(None)
def G(args):
    if not args:return {():Q(1)}
    if all(x==0 for x in args):return {} # endpoint is 1, log(1)=0
    out={}
    points=(sp.S.One,)+args+(sp.S.Zero,)
    for i in range(1,len(points)-1):
        ratio=sp.cancel((points[i]-points[i-1])/(points[i]-points[i+1]))
        term=tensor(G(args[:i-1]+args[i:]),letter(ratio))
        out=add((out,1),(term,1))
    return out
def substitute(S,images):
    out=defaultdict(Q)
    for word,c in S.items():
        for choices in product(*(images[i].items() for i in word)):
            target=tuple(i for i,v in choices);value=c
            for i,v in choices:value*=v
            out[target]+=value
    return {w:c for w,c in out.items() if c}
def main():
    la=letter(a*b);lb=letter((1-a)*(1-b));da=letter(a/b);db=letter((1-a)/(1-b))
    Q3=add(
        (add((G((0,1/b,1/a)),1),(G((0,1/a,1/b)),-1)),Q(1,2)),
        (mul(la,add((G((1/a,1/b)),1),(G((1/b,1/a)),-1))),Q(1,4)),
        (add((li(3,1-a),1),(li(3,1-b),-1)),Q(1,2)),
        (add((li(3,a),1),(li(3,b),-1)),1),
        (mul(add((li(2,a),1),(li(2,b),1)),db),Q(1,4)),
        (mul(add((li(2,a),1),(li(2,b),-1)),lb),Q(1,4)),
        (mul(da,power(db,2)),Q(1,16)),
        (mul(power(la,2),db),Q(1,8)),
        (mul(mul(la,lb),db),Q(1,4)),
        (mul(power(lb,2),da),Q(1,16)),
    )
    triangle=add((li(2,a),2),(li(2,b),-2),(mul(la,db),1))
    gram_tail={word[:-1]:c for word,c in Q3.items() if word[-1]==4}
    ratios={gram_tail.get(word,0)/c for word,c in triangle.items()}
    print("Q3 words",len(Q3),"Gram tail/T2",ratios)
    images=[
        {2:1,8:1,3:-1},
        {11:1,3:-1,7:-1},
        {10:1,3:-1},
        {6:1,9:1,3:-1,7:-1},
        {12:1,3:-1,7:-1},
    ]
    oldq=substitute(Q3,images)
    data=json.loads((HERE/"qbar-source-assembly.json").read_text())
    target={tuple(word):Q(value,data["common_denominator"]) for word,value in data["component_log_coefficient"]["triangle2"]["1"]}
    coefficient=Q(8)/next(iter(ratios))
    residual=add((target,1),(oldq,-coefficient))
    print("coefficient",coefficient,"residual words",len(residual),"Gram residual",sum(12 in w for w in residual))
    root_matrix=sp.zeros(12)
    for i in range(6):root_matrix[i,i]=1
    for j,column in enumerate(images+[{7:1}],6):
        for index,exponent in column.items():root_matrix[index-1,j]=exponent
    inverse=root_matrix.inv()
    inverse_images=[{j:Q(inverse[j,i]) for j in range(12) if inverse[j,i]} for i in range(12)]
    transformed=substitute({tuple(i-1 for i in word):c for word,c in target.items()},inverse_images)
    forward_images=[{i+1:Q(root_matrix[i,j]) for i in range(12) if root_matrix[i,j]} for j in range(12)]
    if substitute(transformed,forward_images)!=target:raise ValueError("Root-coordinate tensor reduction failed")
    print("Triangle2 in root alphabet",len(transformed))
    out={
        "q3_source":"Chavez-Duhr arXiv:1209.2722v1 eq30",
        "q3_alphabet":["a","b","1-a","1-b","a-b"],
        "q3_symbol":[[list(w),str(c)] for w,c in sorted(Q3.items())],
        "triangle2_q3_coefficient":str(coefficient),
        "old_alphabet":data["basis"],
        "residual_old_alphabet":[[list(w),str(c)] for w,c in sorted(residual.items())],
        "triangle2_root_alphabet":["u","v","1-u","1-v","1-w","w","a","b","1-a","1-b","a-b","x"],
        "triangle2_root_symbol":[[list(w),str(c)] for w,c in sorted(transformed.items())],
    }
    (HERE/"qbar-triangle-q3.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__":main()
