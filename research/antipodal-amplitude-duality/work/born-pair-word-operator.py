"""Canonical localized-pair word operator from its regulated endpoint recursion.

Only Python's exact integer arithmetic is used. The all-word theorem is
proved in the accompanying note; bounded checks test its implementation.
"""

from collections import defaultdict
from functools import cache
from itertools import product
from fractions import Fraction
from math import factorial
from pathlib import Path
import json


ZERO,MINUS,PLUS,ETA,DELTA,INFINITY = range(6)
BAR = {ZERO:ZERO,MINUS:PLUS,PLUS:MINUS}


def add(*terms):
    result = defaultdict(int)
    for scale,tensor in terms:
        for word,value in tensor.items(): result[word] += scale*value
    return {word:value for word,value in result.items() if value}


def append(tensor,letter):
    return {word+(letter,):value for word,value in tensor.items()}


def insert_one(word,letter):
    result = defaultdict(int)
    for i in range(len(word)+1): result[word[:i]+(letter,)+word[i:]] += 1
    return dict(result)


def phi_zero(word):
    return {(ETA,)*len(word):1} if all(letter==ZERO for letter in word) else {}


def phi_infinity(word):
    return {(INFINITY,)*len(word):1}


@cache
def raw_endpoint(word,positive):
    if not word:
        return add((1,{(ZERO,):1}),(2 if positive else 0,{(DELTA,):1}),(-1,{(INFINITY,):1}))
    prefix,letter = word[:-1],word[-1]
    target = letter if positive else BAR[letter]
    boundary = add((2,append({word:1},ZERO)),(2 if positive else 0,append({word:1},DELTA)),
                   (-1,append(phi_zero(word),ZERO)),(-1,append(phi_infinity(word),INFINITY)))
    correction = add((1,raw_endpoint(prefix,positive)),(-2,{word:1}),
                     (1,phi_zero(word)),(1,phi_infinity(word)))
    return add((1,boundary),(1,append(correction,target)))


@cache
def word_operator(word,positive):
    if not word: return {(ZERO,):1}
    prefix,letter = word[:-1],word[-1]
    target = letter if positive else BAR[letter]
    return add((1,append(word_operator(prefix,positive),target)),
               (2,{word+(ZERO,):1}),(-2,{word+(target,):1}))


def canonical_endpoint(word,positive):
    raw = add((1,raw_endpoint(word,positive)),
              (-2 if positive else 0,insert_one(word,DELTA)))
    finite = {letters:value for letters,value in raw.items() if ETA not in letters and INFINITY not in letters}
    assert all(DELTA not in letters for letters in finite)
    return finite


@cache
def zero_base_operator(word,positive):
    if not word: return {}
    prefix,letter = word[:-1],word[-1]
    target = letter if positive else BAR[letter]
    return add((1,append(zero_base_operator(prefix,positive),target)),
               (2,{word+(ZERO,):1}),(-2,{word+(target,):1}))


def records(tensor):
    return [[list(word),value] for word,value in sorted(tensor.items())]


def concatenate(left,right):
    result = defaultdict(Fraction)
    for a,x in left.items():
        for b,y in right.items(): result[a+b] += x*y
    return {word:value for word,value in result.items() if value}


def series_product(left,right,degree):
    return [add(*[(1,concatenate(left[k],right[n-k])) for k in range(n+1)]) for n in range(degree+1)]


def universal(tensor):
    return add(*[(value,add((1,word_operator(word,True)),(1,word_operator(word,False)))) for word,value in tensor.items()])


def pair_evolution(seed,matrix_m,matrix_z,degree):
    orbit = [seed]
    for _ in range(degree):
        old = orbit[-1]
        result = []
        for i,tensor in enumerate(old):
            terms = [(1,universal(tensor))]
            for j,source in enumerate(old):
                terms.extend([(matrix_m[i][j],append(source,MINUS)),
                              (matrix_m[i][j],append(source,PLUS)),
                              (-matrix_z[i][j],append(source,ZERO))])
            result.append(add(*terms))
        orbit.append(result)
    return [[add((Fraction(1,factorial(n)),tensor)) for tensor in vector] for n,vector in enumerate(orbit)]


def main():
    tested = 0
    for length in range(6):
        for word in product(range(3),repeat=length):
            tested += 1
            for positive in (False,True):
                assert canonical_endpoint(word,positive)==word_operator(word,positive)
            exact = add((1,word_operator(word,True)),(1,word_operator(word,False)))
            naive = add((1,zero_base_operator(word,True)),(1,zero_base_operator(word,False)))
            reflected = tuple(BAR[letter] for letter in word)
            expected = add((1,{(ZERO,)+word:1}),(1,{(ZERO,)+reflected:1}))
            assert add((1,exact),(-1,naive))==expected
    for length in range(9):
        word = (ZERO,)*length
        universal = add((1,word_operator(word,True)),(1,word_operator(word,False)))
        assert universal=={word+(ZERO,):2}
        assert not add((1,universal),(-2,{word+(ZERO,):1}))
    # Closed physical localized evolution in the folded even-letter algebra.
    degree = 5
    unit = {():Fraction(1)}
    x_letter = {(ZERO,):Fraction(2)}
    q_letter = {(MINUS,):Fraction(1),(PLUS,):Fraction(1)}
    s_letter = add((1,x_letter),(-2,q_letter))
    b_letter = add((1,x_letter),(-1,q_letter))
    powers = [unit]
    for _ in range(degree): powers.append(concatenate(powers[-1],x_letter))
    denominator = [unit]
    for n in range(1,degree+1):
        denominator.append(add((Fraction(1,factorial(n)),powers[n])) if n%2==0
                           else add((-Fraction(1,factorial(n)),concatenate(s_letter,powers[n-1]))))
    propagator = [unit]
    for n in range(1,degree+1):
        propagator.append(add(*[(-1,concatenate(denominator[k],propagator[n-k])) for k in range(1,n+1)]))
    assert series_product(denominator,propagator,degree)==[unit]+[{}]*degree
    assert series_product(propagator,denominator,degree)==[unit]+[{}]*degree
    dplus = [{}]+[add((Fraction(1,factorial(n)),powers[n-1])) for n in range(1,degree+1)]
    dminus = [{}]+[add((Fraction((-1)**(n+1),factorial(n)),powers[n-1])) for n in range(1,degree+1)]
    def prefixed_series(prefix,series): return [concatenate(prefix,value) for value in series]
    g3 = prefixed_series(add((-1,x_letter)),propagator)
    g1 = prefixed_series(add((-1,x_letter)),series_product(propagator,prefixed_series(b_letter,dminus),degree))
    g2 = prefixed_series(add((-1,x_letter)),series_product(propagator,prefixed_series(q_letter,dplus),degree))
    gluon = pair_evolution([{}, {}, add((-1,x_letter))],
                           [[0,0,-1],[0,0,1],[0,0,-2]],
                           [[2,0,-2],[0,2,0],[0,0,0]],degree)
    fermion = pair_evolution([add((-1,x_letter)),add((-2,x_letter))],
                             [[0,-1],[0,-2]],[[2,-2],[0,0]],degree)
    for n in range(degree+1):
        assert gluon[n]==[g1[n],g2[n],g3[n]]
        assert fermion[n]==[add((2,g1[n]),(-1 if n==0 else 0,x_letter)),add((2,g3[n]))]
        assert add((1,g1[n]),(-1,g2[n]),(-1,g3[n]))==(x_letter if n==0 else {})
    output = {
        "scope":"Exact all-word highest-length localized-pair operator with the original common endpoint prescription",
        "alphabet":{"0":"log(A)","1":"log(A-1)","2":"log(A+1)"},
        "bar_involution":{"0":0,"1":2,"2":1},
        "plus_recursion":"W+(p a)=W+(p) a+2 p a (a0-a)",
        "minus_recursion":"W-(p a)=W-(p) bar(a)+2 p a (a0-bar(a))",
        "empty_word":"W+(1)=W-(1)=a0",
        "universal":"U=W++W-",
        "physical_contact":"[U-2 right_append(a0)] a0^n=0 at every n",
        "zero_base_defect":"Uphysical(w)-Uzero_base(w)=a0(w+bar(w))",
        "log_seed_defect":"On log(A), the zero-base J1 symbol is -2 a0 a0=-S(log² A)",
        "checked_input_words":tested,
        "regulated_endpoint_recursion_agreement":True,
        "cutoff_letter_cancellation":True,
        "first_word_action":{str(letter):records(add((1,word_operator((letter,),True)),(1,word_operator((letter,),False)))) for letter in range(3)},
        "empty_action":records(add((1,word_operator((),True)),(1,word_operator((),False)))),
        "caution":"The finite checks validate implementation; arbitrary-weight validity follows from the endpoint recursion and induction in the note",
        "folded_letters":{"X":"2 a0","q":"a-+a+","S":"X-2q","Bprime":"X-q"},
        "folded_universal":"U=2 left(a0)+2D, D(a0)=0, D(q)=q(2a0-q)",
        "folded_derivation":"nabla=D+[X,.]/2; nabla X=0; nabla S=(S²-X²)/2",
        "propagator":"P(t)=[cosh(tX)-S sinh(tX)/X]^-1=Aunit(2t; Uprime=-q,Bprime=X-q)",
        "gluon_solution":["-X P(t) Bprime (1-exp(-tX))/X","-X P(t) q (exp(tX)-1)/X","-X P(t)"],
        "fermion_solution":["-X+2g1(t)","2g3(t)"],
        "physical_fermion_contact":"f1_physical(t)=2g1(t); all positive moments agree with the finite-part seed",
        "closed_pair_solution_checked_degree":degree,
        "closed_pair_solution_exact_recurrence_check":True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output,indent=2)+"\n")
    print({key:value for key,value in output.items() if key not in ("first_word_action","alphabet","bar_involution")})


if __name__=="__main__":
    main()
