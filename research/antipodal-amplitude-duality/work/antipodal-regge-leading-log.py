# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent three-loop FF first jet against the BFKL leading logarithm."""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import hashlib
import importlib.util
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    spec = importlib.util.spec_from_file_location("regge_boundary",directory/"antipodal-regge-boundary.py")
    algebra = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(algebra)
    target_path = directory/"three-loop-target.json"
    target = json.loads(target_path.read_text())
    u = sp.symbols("u")
    normal = {0:0,1:2,2:1,3:1,5:0}
    kernel = {2:-1/(1-u),4:-1,5:1/u}
    jet = defaultdict(lambda:sp.Integer(0))
    for word,value in target["remainder_three_loop_primitive"]:
        if word[-1] in kernel and all(i in normal for i in word[:-1]):
            jet[tuple(normal[i] for i in word[:-1])] += sp.Rational(value)*kernel[word[-1]]
    # Remove the external pure-function prefactor before extracting log(v).
    scaled = {word:sp.factor(value*u*(1-u)) for word,value in jet.items() if sp.factor(value)}
    assert all(value.is_Rational for value in scaled.values())
    assert not any(word[-3:]==(2,2,2) for word in scaled)
    # A trailing log(v)^2 coproduct gives twice the ordinary log^2 coefficient.
    coefficient = {word[:-2]:Fraction(value/2) for word,value in scaled.items()
                   if word[-2:]==(2,2) and 2 not in word[:-2]}
    lu,lb = {(0,):Fraction(1)},{(1,):Fraction(1)}
    li2u,li2b = {(1,0):Fraction(-1)},{(0,1):Fraction(-1)}
    li3u,li3b = {(1,0,0):Fraction(-1)},{(0,1,1):Fraction(-1)}
    moment = algebra.add((2,li3u),(2,li3b),(-2,algebra.shuffle(lu,li2u)),
                         (-2,algebra.shuffle(lb,li2b)),
                         (2,algebra.shuffle(algebra.shuffle(lu,lb),algebra.add((1,lu),(1,lb)))))
    expected = {word[::-1]:value for word,value in moment.items()}
    assert coefficient == expected
    simple = algebra.add((2,li3u),(2,li3b),
                         (3,algebra.shuffle(algebra.shuffle(lu,lb),algebra.add((1,lu),(1,lb)))))
    assert coefficient == simple
    result = {
        "scope":"Three-loop leading logarithm of the highest-length first collinear jet; independent FF target versus published BFKL moment",
        "input":target["source"],"input_sha256":hashlib.sha256(target_path.read_bytes()).hexdigest(),
        "boundary_alphabet":["u","1-u","v"],
        "scaled_jet_word_count":len(scaled),
        "scaling":"multiply the weight-five first-v jet by u(1-u)",
        "higher_log_power_present":False,
        "ordinary_log_v_squared_coefficient_words":len(coefficient),
        "ordinary_log_v_squared_coefficient":[[list(word),str(value)] for word,value in sorted(coefficient.items())],
        "BFKL_moment":"I[E²]=2[Li3(u)+Li3(b)-log(u)Li2(u)-log(b)Li2(b)-zeta(3)+log(u)log(b)(log(u)+log(b))]",
        "BFKL_clockwise_tail":"D_hat_v^(3)|Y²=-Y² I[E²]",
        "exact_antipodal_match":True,
        "function_representative":"[2Li3(u)+2Li3(1-u)+3log(u)log(1-u)(log(u)+log(1-u))]/[u(1-u)]",
        "caution":"Only maximal length three of the ordinary log(v)^2 first-power coefficient is compared; no full three-loop function or all-loop proof follows",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key!="ordinary_log_v_squared_coefficient"})


if __name__ == "__main__":
    main()
