# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""Select the quartic thermal CDD coefficient from the FF source and C2 regularity.

No three-loop FF target or BFKL generator is imported.
"""

from collections import defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("boundary_image", HERE / "boundary-cdd-image.py")
IMAGE = module_from_spec(SPEC)
SPEC.loader.exec_module(IMAGE)
ALGEBRA = IMAGE.ALGEBRA
Q, X = {("Q",): F(1)}, {("X",): F(1)}


def add(*terms):
    result = defaultdict(F)
    for scale, tensor in terms:
        for word, value in tensor.items():
            result[word] += scale*value
    return {word: value for word, value in result.items() if value}


def mul(*tensors):
    result = {(): F(1)}
    for tensor in tensors:
        result = IMAGE.concatenate(result, tensor)
    return result


def xp(n):
    return {("X",)*n: F(1)}


def derivation(tensor, q_image, x_image=None):
    substitutions = {"Q": q_image, "X": x_image or {}}
    result = defaultdict(F)
    for word, coefficient in tensor.items():
        for j, letter in enumerate(word):
            for image, value in substitutions[letter].items():
                result[word[:j]+image+word[j+1:]] += coefficient*value
    return {word: value for word, value in result.items() if value}


def flow(tensor, m):
    return derivation(tensor, add((F(1, 2), mul(Q, xp(m), Q)),
                                  (-F(1, 2), xp(m+2))))


def act(tensor, *indices):
    for index in indices:
        tensor = flow(tensor, index)
    return tensor


def sides(tensor, left=0, right=0):
    return mul(xp(left), tensor, xp(right))


def prefactor_one(tensor):
    # Independent no-CDD log prefactor plus the already fixed G1.
    bare = add((-F(5, 4), sides(tensor, 2)),
               (-F(5, 4), sides(tensor, 0, 2)),
               (-F(1, 2), sides(tensor, 1, 1)))
    known_g1 = add((-F(1, 2), sides(tensor, 2)),
                   (-F(1, 2), sides(tensor, 0, 2)),
                   (1, sides(tensor, 1, 1)))
    return add((1, bare), (1, known_g1))


def prefactor_two_without_g2(tensor):
    bare_log = add((F(17, 8), sides(tensor, 4)),
                   (F(17, 8), sides(tensor, 0, 4)),
                   (F(1, 2), sides(tensor, 3, 1)),
                   (F(1, 2), sides(tensor, 1, 3)),
                   (F(1, 4), sides(tensor, 2, 2)))
    return add((1, bare_log), (F(1, 2), prefactor_one(prefactor_one(tensor))))


def anti(tensor, power=1):
    return add((1, sides(tensor, power)), (1, sides(tensor, 0, power)))


def shuffle_at_zero(tensor):
    # At t=0: E_X Q=QX, E_X X=X^2; M_X=E_X+left X.
    return add((1, derivation(tensor, mul(Q, X), xp(2))),
               (1, mul(X, tensor)))


def shuffle_explicit_t(tensor):
    # The coefficient of explicit t in E_X Q at general moment time.
    return derivation(tensor, add((F(1, 2), mul(Q, X, Q)),
                                  (-F(1, 2), xp(3))))


def substitute_at_zero(tensor):
    substitutions = {"Q": {(0,): F(1), (1,): F(1)},
                     "X": {(0,): F(-1), (1,): F(1)}}
    result = defaultdict(F)
    for word, coefficient in tensor.items():
        term = {(): coefficient}
        for letter in word:
            term = mul(term, substitutions[letter])
        ALGEBRA.add_into(result, term)
    return {word: value for word, value in result.items() if value}


def completion(tensor):
    result = defaultdict(F)
    for word, coefficient in tensor.items():
        for split in range(len(word)+1):
            for image, value in IMAGE.shuffle_word(word[:split], word[split:][::-1]).items():
                result[image] += coefficient*value
    return {word: value for word, value in result.items() if value}


def shuffle(left, right):
    result = defaultdict(F)
    for first, a in left.items():
        for second, b in right.items():
            for word, c in IMAGE.shuffle_word(first, second).items():
                result[word] += a*b*c
    return {word: value for word, value in result.items() if value}


def source_coefficients():
    t1 = add((-1, act(Q, 0, 0)))
    q1_constant = add((1, t1), (1, prefactor_one(Q)),
                      (F(1, 2), shuffle_at_zero(anti(Q))))
    q1_explicit_t = add((-1, flow(Q, 2)),
                        (F(1, 2), shuffle_explicit_t(anti(Q))))
    q1_first_moment = add((1, flow(q1_constant, 0)), (1, q1_explicit_t))
    t2_constant = add((F(1, 2), act(Q, 0, 0, 0, 0)),
                      (2, act(Q, 0, 2)),
                      (F(1, 2), act(Q, 1, 1)))
    q2_without_g2 = add(
        (1, t2_constant), (1, prefactor_one(t1)),
        (1, prefactor_two_without_g2(Q)),
        (F(1, 2), shuffle_at_zero(anti(add((1, t1), (1, prefactor_one(Q)))))),
        (-F(1, 2), shuffle_at_zero(anti(Q, 3))),
        (F(1, 8), shuffle_at_zero(shuffle_at_zero(anti(anti(Q))))),
    )
    return act(Q, 0, 0), q1_first_moment, q2_without_g2


def ff_three_loop_jet_without_g2():
    q0_second, q1_first, q2_constant = source_coefficients()
    ll = completion(substitute_at_zero(q0_second))
    nll = completion(substitute_at_zero(q1_first))
    constant = completion(substitute_at_zero(q2_constant))
    ell = {(2,): F(1)}
    # q P(q,t=2q ell)/(2ub): q^3 coefficient.
    return add((1, shuffle(ll, shuffle(ell, ell))),
               (1, shuffle(nll, ell)), (F(1, 2), constant))


def framing():
    # Independent one-loop symbol -sum_(i!=j) a_j tensor d_i.
    one_loop = {(j, i+3): -1 for i in range(3) for j in range(3) if i != j}
    leading = defaultdict(F)
    tails = [defaultdict(F) for _ in range(3)]
    for word, coefficient in one_loop.items():
        ALGEBRA.add_into(leading, ALGEBRA.normal_word(word), coefficient)
        ALGEBRA.add_into(tails[word[-1]-3], ALGEBRA.normal_word(word[:-1]), coefficient)
    leading = {word: c for word, c in leading.items() if c}
    _, e, f = tails
    j1 = defaultdict(F)
    for word, c in f.items():
        j1[0, word] += c
    for word, c in e.items():
        j1[1, word] -= c
        j1[2, word] += c
    u, b, ell = {(0,): F(1)}, {(1,): F(1)}, {(2,): F(1)}
    j_r2 = add((-8, {(1, 0, 0): F(1)}), (-8, {(0, 1, 1): F(1)}),
               (4, shuffle(shuffle(u, b), ell)))
    correction = defaultdict(F)
    for word, coefficient in shuffle(leading, j_r2).items():
        correction[0, word] += coefficient
    square = shuffle(leading, leading)
    for (degree, word), coefficient in j1.items():
        for image, value in shuffle(square, {word: coefficient}).items():
            correction[degree, image] += value/2
    return {key: value for key, value in correction.items() if value}, leading, dict(j1), j_r2


def evaluate_separator(separator, tensor):
    return sum(F(value)*tensor.get((degree, tuple(word)), 0)
               for degree, word, value in separator["rows"])


def serialize(tensor):
    return [[degree, list(word), str(c)] for (degree, word), c in sorted(tensor.items())]


def bare_prefactor_expansion():
    g, left, right = sp.symbols("g left right")
    zl, zr = g*left-g**3*left**3, g*right-g**3*right**3
    logarithm = (
        sp.log(1-zl**2)+sp.log(1-zr**2)
        -(sp.log(1+zl**2)+sp.log(1+zr**2))/4
        -sp.log(1+zl*zr)/2
    )
    expansion = sp.expand(sp.series(logarithm, g, 0, 5).removeO())
    first = -sp.Rational(5, 4)*(left**2+right**2)-left*right/2
    second = (sp.Rational(17, 8)*(left**4+right**4)
              +(left**3*right+left*right**3)/2+left**2*right**2/4)
    assert sp.expand(expansion.coeff(g, 2)-first) == 0
    assert sp.expand(expansion.coeff(g, 4)-second) == 0
    return {"q": str(first), "q_squared": str(second),
            "origin": "Direct elementary-measure plus thermal-bilinear source with log G omitted, before inserting any higher CDD coefficient"}


def main():
    certificate_path = HERE / "boundary-cdd-image.json"
    certificate = json.loads(certificate_path.read_text())
    pair = certificate["primary_prefix_only_test"]["homogeneous_degree_four_thermal_class"]["dual_separator_pair"]["separator"]
    remainder = ff_three_loop_jet_without_g2()
    correction, leading_e1, j_e1, j_r2 = framing()
    base = defaultdict(F, correction)
    for word, c in remainder.items():
        base[0, word] += c
    base = {key: value for key, value in base.items() if value}
    targets = [
        {(0, word): c for word, c in IMAGE.cdd_target(fourth).items()}
        for fourth in (False, True)
    ]
    baseline = sp.Matrix([sp.Rational(evaluate_separator(separator, base))
                          for separator in pair])
    response = sp.Matrix([[sp.Rational(evaluate_separator(separator, target))
                           for target in targets] for separator in pair])
    assert response.det()
    solution = -response.inv()*baseline
    selected = defaultdict(F, base)
    for coefficient, target in zip(solution, targets):
        ALGEBRA.add_into(selected, target, F(coefficient))
    selected = {key: value for key, value in selected.items() if value}
    assert all(evaluate_separator(separator, selected) == 0 for separator in pair)
    membership = IMAGE.primary_prefix_comparison(selected)
    assert membership["target_is_member"]
    record = {
        "scope": "Absolute quartic period-free scalar CDD coefficient selected by the independent FF source, lower-loop framing, and necessary C2 prefix regularity within the stated two-dimensional thermal class",
        "forbidden_inputs_not_used": ["three-loop FF target", "BFKL NNLL generator", "expected CDD coefficient"],
        "source_input": {
            "log_prefactor_without_CDD_q": "-5(L^2+R^2)/4-LR/2",
            "log_prefactor_without_CDD_q_squared": "17(L^4+R^4)/8+(L^3R+LR^3)/2+L^2R^2/4",
            "known_G1": "-(L-R)^2/2",
            "unknown_G2_basis": ["(L^2-R^2)^2", "(L-R)^4"],
            "moment_time": "t=2 g^2 log(v)",
            "normalization": "u(1-u)[v] W = g^2 C(P_FF(g^2,2g^2 log(v)))/2",
            "independent_bare_prefactor_expansion": bare_prefactor_expansion(),
        },
        "separator_source_sha256": hashlib.sha256(certificate_path.read_bytes()).hexdigest(),
        "baseline_separator_value": [str(c) for c in baseline],
        "response_matrix": [[str(c) for c in row] for row in response.tolist()],
        "response_determinant": str(response.det()),
        "selected_lambda": [str(c) for c in solution],
        "baseline_scaled_R3_jet": [[list(word), str(c)] for word, c in sorted(remainder.items())],
        "framing_correction": serialize(correction),
        "bare_scaled_E3_jet": serialize(base),
        "selected_scaled_E3_jet": serialize(selected),
        "full_image_membership": membership,
        "normalization_data": {
            "leading_E1": [[list(word), str(c)] for word, c in sorted(leading_e1.items())],
            "scaled_J_E1": serialize(j_e1),
            "scaled_J_R2": [[list(word), str(c)] for word, c in sorted(j_r2.items())],
        },
        "qualification": "The source/contour representation, six-letter structural conditions, and homogeneous quartic thermal class remain hypotheses; no full physical terminal uniqueness or global duality follows.",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
    print({"baseline": record["baseline_separator_value"], "response": record["response_matrix"],
           "selected_lambda": record["selected_lambda"],
           "full_prefix_image_membership": membership["target_is_member"],
           "image_rank": membership["maximal_jet_image_rank"],
           "augmented_rank": membership["augmented_rank_with_CDD_target"]})


if __name__ == "__main__":
    main()
