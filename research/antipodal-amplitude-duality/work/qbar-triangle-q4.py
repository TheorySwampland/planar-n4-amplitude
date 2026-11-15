# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Construct the Chavez-Duhr Q4+ symbol and isolate its Q3 differential."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("triangle_q3", HERE/"qbar-triangle-q3.py")
q = module_from_spec(spec)
spec.loader.exec_module(q)
a,b = q.a,q.b


@cache
def G(arguments):
    if not arguments:
        return {():F(1)}
    if all(value == 0 for value in arguments):
        return {}
    points = (sp.S.One,)+arguments+(sp.S.Zero,)
    result = {}
    for i in range(1,len(points)-1):
        numerator = sp.cancel(points[i]-points[i-1])
        denominator = sp.cancel(points[i]-points[i+1])
        # Identically coincident entries have no variable dlog difference.
        # Writing the two dlogs separately makes their cancellations explicit.
        logarithm = q.add(({} if numerator == 0 else q.letter(numerator),1),
                          ({} if denominator == 0 else q.letter(denominator),-1))
        remainder = G(arguments[:i-1]+arguments[i:])
        result = q.add((result,1),(q.tensor(remainder,logarithm),1))
    return result


def main():
    la = q.letter(a*b)
    lb = q.letter((1-a)*(1-b))
    da = q.letter(a/b)
    db = q.letter((1-a)/(1-b))
    l2p = q.add((q.li(2,a),1),(q.li(2,b),1))
    l2m = q.add((q.li(2,a),1),(q.li(2,b),-1))
    l3p = q.add((q.li(3,a),1),(q.li(3,b),1))
    l3cp = q.add((q.li(3,1-a),1),(q.li(3,1-b),1))
    l4p = q.add((q.li(4,a),1),(q.li(4,b),1))
    q4 = q.add(
        (G((0,1/a,0,1/b)),-4),(G((0,1/b,0,1/a)),-4),
        (G((0,1/a,0,1/a)),-4),(G((0,1/b,0,1/b)),-4),
        (q.mul(la,q.add((G((0,1/a,1/b)),1),(G((0,1/b,1/a)),1))),-4),
        (q.power(l2m,2),1),(q.power(l2p,2),2),(l4p,-16),
        (q.mul(l2p,q.power(la,2)),-7),
        (q.mul(q.mul(l2m,db),la),3),
        (q.mul(q.mul(l2p,lb),la),3),
        (q.mul(l3cp,la),6),(q.mul(l3p,la),18),
        (q.power(la,4),F(-3,4)),
        (q.mul(q.power(db,2),q.power(la,2)),F(3,4)),
        (q.mul(q.power(lb,2),q.power(la,2)),F(3,4)),
        (q.mul(q.mul(q.mul(db,lb),da),la),F(3,2)),
    )
    data = json.loads((HERE/"qbar-triangle-q3.json").read_text())
    q3 = {tuple(word):F(value) for word,value in data["q3_symbol"]}
    q3_gram = {word:value for word,value in q3.items() if 4 in word}
    tail_coefficients = {}
    residual_tails = {}
    for last in range(5):
        tail = {word[:-1]:value for word,value in q4.items() if word[-1] == last}
        pivot = next(iter(q3_gram))
        coefficient = tail.get(pivot,0)/q3_gram[pivot]
        residual = q.add((tail,1),(q3,-coefficient))
        if any(4 in word for word in residual):
            raise ValueError(f"Q3 does not exhaust Gram sector of tail {last}")
        tail_coefficients[last] = coefficient
        residual_tails[last] = residual
    # The full function must have the stated even parity.
    conjugation = [{1:1},{0:1},{3:1},{2:1},{4:1}]
    if q.substitute(q4,conjugation) != q4:
        raise ValueError("Q4+ is not even under a/b exchange")
    reflection = [{2:1},{3:1},{0:1},{1:1},{4:1}]
    if q.substitute(q3,reflection) != q.add((q3,-1)):
        raise ValueError("Q3 reflection has an additional term")
    w4 = q.add((q4,1),(q.substitute(q4,reflection),1))
    log_r = {(0,):F(1),(1,):F(-1),(2,):F(-1),(3,):F(1)}
    omega = q.add((w4,1),(q.tensor(q3,log_r),8))
    if any(4 in word for word in omega):
        raise ValueError("W4 differential remainder retains Gram letter")
    old_images = [
        {2:1,8:1,3:-1},{11:1,3:-1,7:-1},{10:1,3:-1},
        {6:1,9:1,3:-1,7:-1},{12:1,3:-1,7:-1},
    ]
    w4_old = q.substitute(w4,old_images)
    omega_old_tails = {
        last:q.substitute({word[:-1]:value for word,value in omega.items() if word[-1] == last},old_images)
        for last in range(4)
    }
    result = {
        "source":"Chavez-Duhr arXiv:1209.2722v1 equation86",
        "alphabet":data["q3_alphabet"],
        "q4plus_symbol":[[list(word),str(value)] for word,value in sorted(q4.items())],
        "q3_tail_coefficient":{str(key):str(value) for key,value in tail_coefficients.items()},
        "gram_free_tail":{
            str(last):[[list(word),str(value)] for word,value in sorted(tensor.items())]
            for last,tensor in residual_tails.items()
        },
        "w4_definition":"Q4plus(a,b)+Q4plus(1-a,1-b)",
        "differential_identity":"dW4=-8 Q3 dlog[a(1-b)/(b(1-a))]+Omega",
        "w4_symbol":[[list(word),str(value)] for word,value in sorted(w4.items())],
        "omega_tensor":[[list(word),str(value)] for word,value in sorted(omega.items())],
        "old_alphabet":data["old_alphabet"],
        "w4_old_symbol":[[list(word),str(value)] for word,value in sorted(w4_old.items())],
        "omega_old_tail":{
            str(last):[[list(word),str(value)] for word,value in sorted(tensor.items())]
            for last,tensor in omega_old_tails.items()
        },
        "omega_kernel_in_x":{
            "0":"1/(x+1)","1":"1/(x-u*w/v)-1/x",
            "2":"1/(x-w/v)","3":"1/(x+u)-1/x"
        },
    }
    (HERE/"qbar-triangle-q4.json").write_text(json.dumps(result,indent=2)+"\n")
    print({"q4plus_words":len(q4),"q3_tail_coefficient":result["q3_tail_coefficient"],
           "gram_free_tail_words":{key:len(value) for key,value in residual_tails.items()},
           "w4_old_words":len(w4_old),"omega_old_tail_words":{key:len(value) for key,value in omega_old_tails.items()}})


if __name__ == "__main__":
    main()
