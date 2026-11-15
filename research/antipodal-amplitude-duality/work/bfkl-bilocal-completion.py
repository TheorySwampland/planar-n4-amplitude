"""Exact bilocal completion laws for the BFKL Riccati word series.

This checks new algebraic implementations; the all-order proofs are in the note.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path
import json


def clean(tensor):
    return {key:value for key,value in tensor.items() if value}


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for key,value in tensor.items(): result[key] += scale*value
    return clean(result)


def multiply(a,b,bilocal=False):
    result = defaultdict(Fraction)
    for x,c in a.items():
        for y,d in b.items():
            key = (x[0]+y[0],x[1]+y[1]) if bilocal else x+y
            result[key] += c*d
    return clean(result)


def series_multiply(a,b,degree,bilocal=False):
    result = []
    for n in range(degree+1):
        result.append(add(*[(1,multiply(a[j],b[n-j],bilocal)) for j in range(n+1)]))
    return result


def left(tensor): return {(word,()):value for word,value in tensor.items()}
def right(tensor): return {((),word):value for word,value in tensor.items()}
def reverse(tensor): return {word[::-1]:value for word,value in tensor.items()}


def bilocal(tensor):
    result = defaultdict(Fraction)
    for word,value in tensor.items():
        for split in range(len(word)+1):
            result[(word[:split],word[split:][::-1])] += value
    return clean(result)


@cache
def shuffle_words(a,b):
    if not a: return {b:1}
    if not b: return {a:1}
    result = defaultdict(int)
    for word,value in shuffle_words(a[1:],b).items(): result[a[:1]+word] += value
    for word,value in shuffle_words(a,b[1:]).items(): result[b[:1]+word] += value
    return dict(result)


def shuffle(a,b):
    result = defaultdict(Fraction)
    for x,c in a.items():
        for y,d in b.items():
            for word,m in shuffle_words(x,y).items(): result[word] += c*d*m
    return clean(result)


def complete(tensor):
    result = defaultdict(Fraction)
    for (a,b),value in bilocal(tensor).items():
        for word,m in shuffle_words(a,b).items(): result[word] += value*m
    return clean(result)


def main():
    degree = 5
    unit = {():Fraction(1)}
    x,z = {(0,):Fraction(1)},{(1,):Fraction(1)}
    e = [{(0,)*n:Fraction(1,2**n*factorial(n))} for n in range(degree+1)]
    d = [{}]+[{(0,)*(n-1):Fraction(1,factorial(n))} for n in range(1,degree+1)]
    h = [z]
    for n in range(1,degree+1):
        h.append(add(*[(1,multiply(multiply(z,d[k]),h[n-k])) for k in range(1,n+1)]))
    j = series_multiply(e,h,degree)
    q = [add((2,value),(1,x) if n==0 else (0,{}))
         for n,value in enumerate(series_multiply(j,e,degree))]
    assert all(value==reverse(value) for value in q)
    qq = series_multiply(q,q,degree)
    for n in range(degree):
        expected = add((Fraction(1,2),qq[n]),(-Fraction(1,2),multiply(x,x)) if n==0 else (0,{}))
        assert add((n+1,q[n+1])) == expected

    # The bilocal product law is an infinitesimal coproduct identity.
    a = add((2,multiply(x,z)),(-1,multiply(z,x)),(1,unit))
    b = add((1,multiply(z,multiply(x,z))),(3,x))
    product_law = add((1,multiply(right(reverse(b)),bilocal(a),True)),
                      (1,multiply(left(a),bilocal(b),True)),
                      (-1,multiply(left(a),right(reverse(b)),True)))
    assert bilocal(multiply(a,b)) == product_law

    delta_e = [{((0,)*p,(0,)*(n-p)):Fraction(1,2**n*factorial(n))
                for p in range(n+1)} for n in range(degree+1)]
    delta_d = [{}]+[{((0,)*p,(0,)*(n-1-p)):Fraction(1,factorial(n))
                     for p in range(n)} for n in range(1,degree+1)]
    jl,jr = [left(value) for value in j],[right(value) for value in j]
    term_one = series_multiply([add((1,a),(1,b)) for a,b in zip(jl,jr)],delta_e,degree,True)
    term_two = series_multiply(series_multiply(jl,jr,degree,True),delta_d,degree,True)
    formula = [add((2,term_one[n]),(2,term_two[n]),
                   (1,add((1,left(x)),(1,right(x)))) if n==0 else (0,{}))
               for n in range(degree+1)]
    actual = [bilocal(value) for value in q]
    assert formula == actual
    ql,qr = [left(value) for value in q],[right(value) for value in q]
    drive = series_multiply([add((1,a),(1,b)) for a,b in zip(ql,qr)],actual,degree,True)
    square = series_multiply(ql,qr,degree,True)
    for n in range(degree):
        rhs = add((Fraction(1,2),drive[n]),(-Fraction(1,2),square[n]),
                  (-Fraction(1,2),bilocal(multiply(x,x))) if n==0 else (0,{}))
        assert add((n+1,actual[n+1])) == rhs

    delta = {(0,0,1,1):Fraction(1),(0,1,1,0):Fraction(-1),
             (1,0,0,1):Fraction(-1),(1,1,0,0):Fraction(1)}
    commutator = add((1,multiply(x,z)),(-1,multiply(z,x)))
    assert delta == add((Fraction(1,4),shuffle(commutator,commutator)))
    assert delta == reverse(delta)
    assert not complete(delta)
    defect = complete(add((1,multiply(x,delta)),(1,multiply(delta,x))))
    assert defect[(1,1,0,0,0)] == 16
    record = {
        "scope":"Exact algebraic product law, bilocal BFKL resolvent, and nonclosure witness; no physical Born intertwiner is assumed",
        "letter":["X","Z"],
        "bilocal":"B(w)=sum_(w=pq) p tensor reverse(q)",
        "product_law":"B(ab)=(1 tensor reverse(b))*B(a)+(a tensor1)*B(b)-a tensor reverse(b)",
        "divided_difference":"Delta f=(A f(A)-B f(B))/(A-B); A=X tensor1,B=1 tensorX",
        "definitions":{"E":"exp(tX/2)","D":"(exp(tX)-1)/X","H":"(1-ZD)^(-1)Z","J":"EH"},
        "closed_bilocal":"B(Q)=A+B+2(J_L+J_R) DeltaE+2 J_L J_R DeltaD",
        "DeltaD":"(exp(tA)-exp(tB))/(A-B)=integral_0^t exp(sA+(t-s)B) ds",
        "DeltaE":"(A exp(tA/2)-B exp(tB/2))/(A-B)",
        "bilocal_evolution":"T'=((Q_L+Q_R)T-Q_L Q_R-A²-AB-B²)/2",
        "checks":{"degree":degree,"product_law":True,"closed_bilocal":True,"bilocal_riccati":True},
        "bilocal_term_count":[len(value) for value in actual],
        "nonclosure":{"delta":"XXZZ-XZZX-ZXXZ+ZZXX","palindromic":True,"C_delta_zero":True,
                      "witness_word":"ZZXXX","coefficient_in_C_Xdelta_plus_deltaX":16,
                      "full_defect":[["".join("XZ"[i] for i in word),str(value)] for word,value in sorted(defect.items())]},
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key not in ("nonclosure",)})


if __name__ == "__main__":
    main()
