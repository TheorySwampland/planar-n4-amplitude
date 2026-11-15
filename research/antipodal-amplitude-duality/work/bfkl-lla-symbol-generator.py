"""All-order word generator for reversed real-line BFKL LLA symbols.

No finite-loop amplitude ansatz or interpolation is used. The mathematical
derivation and the Pennington/Broedel–Sprenger input are in the companion note.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path
import argparse
import json


def add_into(result,tensor,scale=1,prefix=(),suffix=()):
    for word,value in tensor.items():
        result[prefix+word+suffix] += scale*value


def clean(tensor):
    return {word:value for word,value in tensor.items() if value}


@cache
def end_peel(word):
    """C(w)=sum_{w=pq} p shuffle reverse(q), via its two-end recursion."""
    if not word:
        return {():Fraction(1)}
    result = defaultdict(Fraction)
    add_into(result,end_peel(word[1:]),prefix=word[:1])
    add_into(result,end_peel(word[:-1]),prefix=word[-1:])
    return clean(result)


def physical_substitution(tensor):
    # Formal X=x0 -> B-A, Y=x1 -> A; output 0=A=[u],1=B=[1-u].
    result = defaultdict(Fraction)
    for word,value in tensor.items():
        image = {():value}
        for letter in word:
            following = defaultdict(Fraction)
            for prefix,coefficient in image.items():
                if letter==0:
                    following[prefix+(1,)] += coefficient
                    following[prefix+(0,)] -= coefficient
                else:
                    following[prefix+(0,)] += coefficient
            image = clean(following)
        add_into(result,image)
    return clean(result)


def generator(degree):
    """Return K_n=rev S_{n+1}(I[E^n])/n!, n=0,...,degree."""
    h = [{(1,):Fraction(1)}]
    for n in range(1,degree+1):
        result = defaultdict(Fraction)
        for k in range(1,n+1):
            add_into(result,h[n-k],Fraction(1,factorial(k)),prefix=(1,)+(0,)*(k-1))
        h.append(clean(result))
    output = []
    for n in range(degree+1):
        q = defaultdict(Fraction)
        for r in range(n+1):
            for s in range(n-r+1):
                j = n-r-s
                add_into(q,h[j],Fraction(2,2**(r+s)*factorial(r)*factorial(s)),
                         prefix=(0,)*r,suffix=(0,)*s)
        if n==0:
            q[(0,)] += 1
        q = clean(q)
        # Q is invariant under reversing formal words, by its closed form.
        assert q=={word[::-1]:value for word,value in q.items()}
        completed = defaultdict(Fraction)
        for word,value in q.items():
            add_into(completed,end_peel(word),value)
        physical = physical_substitution(clean(completed))
        assert all(len(word)==n+1 for word in physical)
        output.append(physical)
    assert output[0]=={(0,):2,(1,):2}
    if degree:
        assert output[1]=={(0,1):4,(1,0):4}
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree",type=int,default=4)
    args = parser.parse_args()
    assert args.degree>=0
    tensors = generator(args.degree)
    record = {
        "scope":"All-order maximal-symbol generator derived from the proved zeta-free Pennington formula",
        "source":"https://arxiv.org/html/1512.04963v1#S6, equations (6.1)–(6.14)",
        "physical_letter":["u","1-u"],
        "normalization":"coefficient[t^n] K(t)=rev S_(n+1) I[E^n]/n!",
        "formal_Q":"X+2 exp(tX/2)*(1-Y*(exp(tX)-1)/X)^(-1)*Y*exp(tX/2)",
        "completion":"C(word)=sum_(word=pq) p shuffle reverse(q)",
        "substitution":{"X":"B-A","Y":"A","A":"[u]","B":"[1-u]"},
        "coefficient":{n:{"weight":n+1,"words":len(tensor),
                          "symbol":[[list(word),str(value)] for word,value in sorted(tensor.items())]}
                       for n,tensor in enumerate(tensors)},
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(record,indent=2)+"\n")
    print({n:len(tensor) for n,tensor in enumerate(tensors)})


if __name__=="__main__":
    main()
