"""Exact free-word form of the pure scalar top-length Hamiltonian."""

from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import json


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items(): result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def concat(a,b):
    result = defaultdict(Fraction)
    for left,x in a.items():
        for right,y in b.items(): result[left+right] += x*y
    return dict(result)


def derive(tensor):
    result = defaultdict(Fraction)
    for word,value in tensor.items():
        for i,letter in enumerate(word):
            result[word[:i+1]+(1-letter,)+word[i+1:]] += value
    return dict(result)


U,B = {(0,):Fraction(1)},{(1,):Fraction(1)}
S,X = add((1,U),(1,B)),add((1,B),(-1,U))
half = Fraction(1,2)


def hamiltonian(tensor):
    return add((1,derive(tensor)),(half,concat(S,tensor)))


def covariant(tensor):
    return add((1,derive(tensor)),(half,concat(S,tensor)),(-half,concat(tensor,S)))


def main():
    assert not covariant(X)
    assert covariant(S) == add((half,concat(S,S)),(-half,concat(X,X)))
    # Analytic L(log u) = log²u/4+logu log(1-u)/2-Li2(1-u)/2+zeta2/2.
    expected_log = {(0,0):half,(0,1):Fraction(1),(1,0):half}
    assert hamiltonian(U) == expected_log
    expected_log_b = {(1,1):half,(1,0):Fraction(1),(0,1):half}
    assert hamiltonian(B) == expected_log_b
    propagator = [{():Fraction(1)}]
    riccati = [S]
    covariant_orbit = S
    records = []
    for n in range(8):
        next_a = hamiltonian(propagator[-1])
        normalized_log_derivative = add(*[(half*comb(n,k),concat(riccati[k],propagator[n-k]))
                                          for k in range(n+1)])
        assert next_a == normalized_log_derivative
        propagator.append(next_a)
        next_q = add(*[(half*comb(n,k),concat(riccati[k],riccati[n-k])) for k in range(n+1)],
                     (-half,concat(X,X)) if n==0 else (0,{}))
        covariant_orbit = covariant(covariant_orbit)
        assert next_q == covariant_orbit
        riccati.append(next_q)
        records.append({"order":n+1,"propagator_word_count":len(next_a),"Riccati_word_count":len(next_q)})
    output = {
        "scope":"Physical compact scalar kernel on pure one-variable HPL coefficients at highest length; no claim for the complete rational-prefactor Born pair",
        "alphabet":["U=log(u)","B=log(1-u)"],
        "derivation":{"U":"U B","B":"B U"},
        "hamiltonian":"D+left(U+B)/2",
        "word_rule":"L(w)=((U+B)w)/2+sum_j w_1...w_j opposite(w_j) w_(j+1)...w_n",
        "covariant_derivation":"nabla=D+ad_(U+B)/2",
        "nabla_X":"0, X=B-U",
        "nabla_S":"(S²-X²)/2, S=U+B",
        "Riccati":"Q'=(Q²-X²)/2, Q(0)=S",
        "propagator":"A'=L A; A(0)=1; Q=2A'A^-1 in concatenation algebra",
        "analytic_log_kernel_check":True,
        "coefficient_convention":"A(t)=sum_n a_n t^n/n!, Q(t)=sum_n q_n t^n/n!",
        "finite_algebra_check":records,
        "caution":"The all-order statement is proved by the endpoint-recursion and derivation argument in the note; finite records check implementation and normalization only",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))


if __name__ == "__main__":
    main()
