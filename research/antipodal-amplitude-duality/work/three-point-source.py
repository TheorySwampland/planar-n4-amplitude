"""Construct the weight-four three-point remainder source from published ratios.

Run with uv run. Writes only the adjacent three-point-source.json.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path


def clean(symbol):
    return {word: coefficient for word, coefficient in symbol.items() if coefficient}


def orbit(word, coefficient=1):
    result = defaultdict(Fraction)
    for permutation in permutations(range(3)):
        image = tuple(permutation[i % 3] + 3 * (i // 3) for i in word)
        result[image] += coefficient
    return clean(result)


def shuffles(left, right):
    if not left:
        yield right
    elif not right:
        yield left
    else:
        for tail in shuffles(left[1:], right):
            yield (left[0],) + tail
        for tail in shuffles(left, right[1:]):
            yield (right[0],) + tail


def shuffle_product(left, right):
    result = defaultdict(Fraction)
    for first, x in left.items():
        for second, y in right.items():
            for word in shuffles(first, second):
                result[word] += x * y
    return clean(result)


def substitute(symbol, images):
    result = defaultdict(Fraction)
    for word, coefficient in symbol.items():
        for term in product(*(images[i].items() for i in word)):
            new_word = tuple(i for i, _ in term)
            new_coefficient = coefficient
            for _, exponent in term:
                new_coefficient *= exponent
            result[new_word] += new_coefficient
    return clean(result)


def serialize(symbol, alphabet):
    return [
        {"word": [alphabet[i] for i in word], "coefficient": str(coefficient)}
        for word, coefficient in sorted(symbol.items())
    ]


def main():
    # Original letter's E2 and 2204.11901v2 equation (57)'s E1.
    one_loop = orbit((0, 4), -1)
    two_loop = defaultdict(Fraction, orbit((0, 0, 0, 4), 2))
    for word, coefficient in orbit((0, 4, 4, 4), 4).items():
        two_loop[word] += coefficient
    remainder = defaultdict(Fraction, two_loop)
    for word, coefficient in shuffle_product(one_loop, one_loop).items():
        remainder[word] -= coefficient / 2
    remainder = clean(remainder)

    # Exponents in u,v,w,1-u,1-v,1-w.
    images = (
        {0: 1, 1: -1, 2: -1},
        {0: -1, 1: 1, 2: -1},
        {0: -1, 1: -1, 2: 1},
        {0: -1, 3: 1},
        {1: -1, 4: 1},
        {2: -1, 5: 1},
    )
    primitive = substitute(remainder, images)

    # Leading normal-cone symbol at v=epsilon, w=1-u-epsilon.
    # Retain the regulator: basis becomes u, 1-u, epsilon.
    collinear_images = ({0: 1}, {2: 1}, {1: 1}, {1: 1}, {}, {0: 1})
    collinear = substitute(primitive, collinear_images)
    if collinear:
        raise ValueError("The remainder has nonzero leading collinear symbol")

    result = {
        "construction": "S4(R3_2)=S4(E3_2)-shuffle(S2(E3_1),S2(E3_1))/2",
        "scope": "Maximal symbol only; no zeta-valued function completion",
        "abc_alphabet": ["a", "b", "c", "d", "e", "f"],
        "primitive_alphabet": ["u", "v", "w", "1-u", "1-v", "1-w"],
        "ratio_one_loop_terms": len(one_loop),
        "ratio_two_loop_terms": len(two_loop),
        "remainder_abc_terms": len(remainder),
        "remainder_primitive_terms": len(primitive),
        "leading_collinear_remainder_terms": len(collinear),
        "abc_symbol": serialize(remainder, "abcdef"),
        "primitive_symbol": serialize(
            primitive, ["u", "v", "w", "1-u", "1-v", "1-w"]
        ),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key not in ("abc_symbol", "primitive_symbol")
    }, indent=2))


if __name__ == "__main__":
    main()
