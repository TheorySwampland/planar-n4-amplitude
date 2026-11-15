# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact free-word realization of the BFKL Riccati and physical unit evolution."""

from collections import defaultdict
from fractions import Fraction
from math import factorial
from pathlib import Path
import importlib.util
import json

import sympy as sp


def add(*terms):
    result = defaultdict(Fraction)
    for scale,tensor in terms:
        for word,value in tensor.items():
            result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def multiply(first,second):
    result = defaultdict(Fraction)
    for a,x in first.items():
        for b,y in second.items():
            result[a+b] += x*y
    return {word:value for word,value in result.items() if value}


def power(tensor,n):
    result = {():Fraction(1)}
    for _ in range(n):
        result = multiply(result,tensor)
    return result


def derivation(tensor):
    # U -> UB, B -> BU, extended as a concatenation derivation.
    result = defaultdict(Fraction)
    for word,value in tensor.items():
        for j,letter in enumerate(word):
            result[word[:j]+(letter,1-letter)+word[j+1:]] += value
    return {word:value for word,value in result.items() if value}


def main():
    directory = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location("bfkl_generator",directory/"bfkl-lla-symbol-generator.py")
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    degree = 6
    unit = {():Fraction(1)}
    s = {(0,):Fraction(1),(1,):Fraction(1)}
    x = {(0,):Fraction(-1),(1,):Fraction(1)}
    x2 = multiply(x,x)
    def l(tensor):
        return add((1,derivation(tensor)),(Fraction(1,2),multiply(s,tensor)))
    def covariant(tensor):
        return add((1,derivation(tensor)),(Fraction(1,2),multiply(s,tensor)),
                   (-Fraction(1,2),multiply(tensor,s)))
    assert not covariant(x)
    assert covariant(s) == add((Fraction(1,2),multiply(s,s)),(-Fraction(1,2),x2))

    # Ordinary Taylor coefficients of the physical pure-symbol unit orbit.
    a = [unit]
    for n in range(1,degree+2):
        a.append(add((Fraction(1,n),l(a[-1]))))
    # Right Robin solution F_R=cosh(tX/2)-S*sinh(tX/2)/X.
    f = []
    for n in range(degree+2):
        raw = power(x,n) if n%2==0 else multiply(s,power(x,n-1))
        f.append(add((Fraction((-1 if n%2 else 1),2**n*factorial(n)),raw)))
    for n in range(degree+2):
        assert add(*[(1,multiply(a[j],f[n-j])) for j in range(n+1)]) == (unit if n==0 else {})
        assert add(*[(1,multiply(f[j],a[n-j])) for j in range(n+1)]) == (unit if n==0 else {})

    q = [s]
    for n in range(degree):
        rhs = add(*[(1,multiply(q[j],q[n-j])) for j in range(n+1)],
                  *(([(-1,x2)]) if n==0 else []))
        q.append(add((Fraction(1,2*(n+1)),rhs)))
    q_covariant = [s]
    for n in range(1,degree+1):
        q_covariant.append(add((Fraction(1,n),covariant(q_covariant[-1]))))
    assert q == q_covariant
    # Q=2 A' A^{-1}; the inverse is F_R, with no commutativity assumption.
    for n in range(degree+1):
        logarithmic_derivative = add(*[(2*(j+1),multiply(a[j+1],f[n-j])) for j in range(n+1)])
        assert logarithmic_derivative == q[n]
        assert q[n] == {word[::-1]:value for word,value in q[n].items()}
        assert q[n] == {tuple(1-i for i in word):value for word,value in q[n].items()}

    # New operator realization must give the existing proved BFKL target after C.
    completed = []
    for tensor in q:
        result = defaultdict(Fraction)
        for word,value in tensor.items():
            for image,coefficient in generator.end_peel(word).items():
                result[image] += value*coefficient
        completed.append({word:value for word,value in result.items() if value})
    assert completed == generator.generator(degree)
    # At fixed X, varying Z varies both physical letters U and B equally.
    # Reversing the right factor turns the free derivative into the bilocal
    # derivative relevant to a symbol-order hyperlogarithm lift.
    for n,tensor in enumerate(q):
        derivative = defaultdict(Fraction)
        for word,value in tensor.items():
            for j in range(len(word)):
                derivative[word[:j],word[j+1:][::-1]] += value
        derivative = {word:value for word,value in derivative.items() if value}
        expected = defaultdict(Fraction)
        for j in range(n+1):
            for left,c in a[j].items():
                for right,d in a[n-j].items(): expected[left,right] += 2*c*d
        assert derivative == {word:value for word,value in expected.items() if value}
    coordinate,sewing = sp.symbols("Aext x")
    p = sewing/(coordinate+sewing)
    r = 1/(1+coordinate*sewing)
    dlog = lambda value: sp.cancel(sp.diff(value,sewing)/value)
    assert sp.cancel(dlog((1-p)/p)+dlog((1-r)/r)) == 0
    kernel = 1/sewing-1/(sewing+coordinate)-1/(sewing+1/coordinate)
    assert sp.cancel(dlog(p)+dlog(r)-kernel) == 0
    record = {
        "scope":"Algebraic operator identification; full physical Born prefactor and boundary intertwiner remains separate",
        "letter":["U=[u]","B=[1-u]"],
        "S":"U+B","X":"B-U","Z":"U",
        "derivation":{"U":"UB","B":"BU"},
        "physical_top_operator":"L=D+left_concat(S)/2",
        "covariant_derivation":"nabla=D+ad(S)/2",
        "unit_semigroup":"A(t)=exp(tL)1=exp(tX/2)*(1-Z*(exp(tX)-1)/X)^(-1)",
        "right_Robin":"F_R=cosh(tX/2)-S*sinh(tX/2)/X; F_R''=F_R*X^2/4",
        "Riccati":"Q'= (Q^2-X^2)/2; Q(0)=S",
        "normalized_evolution":"Q=(exp(tL)S)*(exp(tL)1)^(-1)=2A'A^(-1)",
        "reflection":"U<->B leaves Q invariant",
        "free_Z_derivative":"delta_Z Q=2 A(t) delta_Z reverse(A(t)); bilocal derivative=2 A(t) tensor A(t)",
        "sewing_path":{"p":"x/(Aext+x)","q":"1/(1+Aext*x)"},
        "sewing_primitive":"d_x B(Q)(p,q)=2 a_t(p)a_t(q)[1/x-1/(x+Aext)-1/(x+1/Aext)] dx at maximal length",
        "check_degree":degree,
        "checked":{"two_sided_inverse":True,"covariant_flow":True,"logarithmic_derivative":True,
                   "palindrome":True,"reflection":True,"existing_BFKL_generator_match":True,
                   "free_Z_derivative":True,"sewing_chain_rule":True},
        "unit_word_count":[len(tensor) for tensor in a],
        "Q_word_count":[len(tensor) for tensor in q],
        "completed_word_count":[len(tensor) for tensor in completed],
        "caution":"Products and inverses are concatenation, not ordinary products or division of MPL functions; finite checks validate implementation, while all-order identities follow by derivation",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(record,indent=2))


if __name__ == "__main__":
    main()
