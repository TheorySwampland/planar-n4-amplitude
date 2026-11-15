# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""Exact first-power boundary map on saved finite symbol-space bases."""

from collections import defaultdict
from functools import cache
from itertools import permutations, product
from pathlib import Path
import argparse
import hashlib
import json

import sympy as sp
from sympy.polys.matrices import DomainMatrix

HERE = Path(__file__).resolve().parent
NORMAL = (
    {0: 1, 1: -1, 2: -1},
    {0: -1, 1: -1, 2: 1},
    {0: -1, 1: 1, 2: -1},
    {0: -1, 1: 1},
    {2: -1},
    {0: 1, 1: -1},
)
GROUP = tuple(p + tuple(x + 3 for x in p) for p in permutations(range(3)))


def clean(tensor):
    return {word: coefficient for word, coefficient in tensor.items() if coefficient}


def add_into(target, tensor, scale=1):
    for word, value in tensor.items():
        target[word] += scale*value


@cache
def normal_word(word):
    if not word:
        return {(): 1}
    result = defaultdict(int)
    for prefix, c in normal_word(word[:-1]).items():
        for letter, value in NORMAL[word[-1]].items():
            result[prefix + (letter,)] += c*value
    return clean(result)


@cache
def orbit_tail(key):
    word = tuple("abcdef".index(letter) for letter in key)
    orbit = {tuple(g[a] for a in word) for g in GROUP}
    result = [defaultdict(int) for _ in range(3)]
    for image in orbit:
        assert image[-1] >= 3
        add_into(result[image[-1] - 3], normal_word(image[:-1]))
    return tuple(clean(tensor) for tensor in result)


def basis_tail(basis):
    result = [defaultdict(int) for _ in range(3)]
    for orbit, scale in basis.items():
        for target, tensor in zip(result, orbit_tail(orbit)):
            add_into(target, tensor, scale)
    return tuple(clean(tensor) for tensor in result)


def leading(tails):
    result = defaultdict(int)
    for letter, tensor in enumerate(tails, start=3):
        for word, c in tensor.items():
            for last, a in NORMAL[letter].items():
                result[word + (last,)] += c*a
    return clean(result)


def jet(tails):
    # u(1-u)J = F - u(1-u)E. Independent rational coefficients
    # make its kernel exactly the common kernel of E and F.
    return {(channel, word): c for channel in (1, 2)
            for word, c in tails[channel].items()}


def matrix_from_columns(columns):
    row_keys = sorted(set().union(*(column.keys() for column in columns)))
    index = {key: i for i, key in enumerate(row_keys)}
    entries = {(index[key], j): sp.ZZ(c)
               for j, column in enumerate(columns) for key, c in column.items()}
    return DomainMatrix.from_dok(entries, (len(row_keys), len(columns)), sp.ZZ)


def primitive_rows(matrix):
    result = []
    for row in matrix.to_Matrix().tolist():
        denominator = sp.ilcm(1, *(sp.denom(c) for c in row))
        integers = [int(c*denominator) for c in row]
        divisor = int(sp.igcd(0, *integers))
        integers = [c//divisor for c in integers]
        if next(c for c in integers if c) < 0:
            integers = [-c for c in integers]
        result.append(integers)
    return result


def combine_basis(vector, bases):
    result = defaultdict(int)
    for c, basis in zip(vector, bases):
        for orbit, value in basis.items():
            result[orbit] += c*value
    result = clean(result)
    divisor = int(sp.igcd(0, *result.values()))
    return {word: c//divisor for word, c in sorted(result.items())}


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def patterns(n):
    return ["".join(w) for w in product("AT", repeat=n)
            if w[0] == "A" and w[-1] == "T"
            and w.count("T") >= 2
            and all(pair != ("T", "T") for pair in zip(w, w[1:]))]


def pattern_symbol(pattern):
    result = defaultdict(int)
    for a in range(3):
        factors = [(a,) if letter == "A" else tuple(j+3 for j in range(3) if j != a)
                   for letter in pattern]
        for word in product(*factors):
            result[word] += 1
    return clean(result)


def orbit_coefficients(symbol):
    result = {}
    for word, value in symbol.items():
        canonical = min(tuple(g[a] for a in word) for g in GROUP)
        key = "".join("abcdef"[a] for a in canonical)
        if key in result:
            assert result[key] == value
        result[key] = value
    return dict(sorted(result.items()))


def inverse_power_polynomial(pattern):
    log_x = sp.symbols("log_x")
    coefficient = sp.Integer(0)
    for length, letter in enumerate(pattern, start=1):
        source = coefficient
        if letter == "T":
            source -= log_x**(length-1)/sp.factorial(length-1)
        derivative = sp.expand(source)
        coefficient = sp.Integer(0)
        while derivative:
            coefficient -= derivative
            derivative = sp.diff(derivative, log_x)
        coefficient = sp.expand(coefficient)
        assert sp.expand(sp.diff(coefficient, log_x)-coefficient-source) == 0
    return coefficient


def family_record(output):
    u, v = sp.symbols("u v")
    w = 1-u-v
    abc = [u/(v*w), v/(w*u), w/(u*v)]
    deff = [(1-u)/u, (1-v)/v, (1-w)/w]
    for i in range(3):
        others = [j for j in range(3) if j != i]
        assert sp.cancel(deff[others[0]]*deff[others[1]]-1-abc[i]) == 0
    checks = []
    weight_six = []
    for n in range(5, 9):
        words = patterns(n)
        assert len(words) == fibonacci(n-1)-1
        orbits = [orbit_coefficients(pattern_symbol(p)) for p in words]
        tails = [basis_tail(t) for t in orbits]
        assert all(t == tails[0] for t in tails)
        witnesses = []
        for other in orbits[1:]:
            difference = defaultdict(int, orbits[0])
            add_into(difference, other, -1)
            difference = dict(sorted(clean(difference).items()))
            assert all(not t for t in basis_tail(difference))
            witnesses.append(difference)
        assert len(witnesses) == fibonacci(n-1)-2
        if n == 6:
            weight_six = witnesses
            # The exact finite nullspace is precisely this generated family.
            saved = output["weight"]["6"]["kernel_basis_orbit_coefficient"]
            assert {tuple(w.items()) for w in witnesses} == {
                tuple(w.items()) for w in saved}
        checks.append({"weight": n, "candidate_patterns": words,
                       "independent_difference_count": len(witnesses),
                       "normal_tail_equality": True})
    output["all_weight_family"] = {
        "letters": "A=a_i, T=1+a_i; T_a=e+f, T_b=d+f, T_c=d+e in logarithmic notation",
        "pattern": "First A, last T, no adjacent T, at least two T",
        "symbol": "S_W=sum_i W(a_i,1+a_i)",
        "dimension_bound": "dim ker(first maximal jet) >= Fibonacci(n-1)-2 for n>=5",
        "common_normal_tails": {
            "d": "gamma^(n-1)",
            "e": "alpha^(n-1)+gamma^(n-1)",
            "f": "alpha^(n-1)",
            "alpha": "U-B-L",
            "gamma": "-U+B-L",
        },
        "independence": "Distinct A/T slot patterns have disjoint ABC/DEF word support",
        "MPL_lift": "Sum_i H_W(a_i), with last-letter recursion dH_(VA)=H_V dx/x and dH_(VT)=H_V dx/(1+x), tangential base point 0",
        "finite_family_checks": checks,
        "weight_six_exact_kernel_family": weight_six,
        "even_weight_lower_bound": {
            str(2*loop): fibonacci(2*loop-1)-2 for loop in range(3, 9)
        },
        "qualification": "Vanishing maximal-length first jet does not imply vanishing lower-length first-power terms or full O(v^2) behavior.",
    }
    p = [inverse_power_polynomial(word) for word in patterns(6)]
    differences = [sp.expand(p[0]-other) for other in p[1:]]
    log_x = sp.symbols("log_x")
    coefficient_matrix = sp.Matrix([
        [polynomial.coeff(log_x, power) for polynomial in differences]
        for power in range(4)
    ])
    assert coefficient_matrix.rank() == 3
    output["all_weight_family"]["shorter_length_visibility"] = {
        "recurrence": "(d/dlog_x-1) P_(V A)=P_V; (d/dlog_x-1) P_(V T)=P_V-log_x^len(V)/len(V)!",
        "weight_six_difference_polynomial": [str(p) for p in differences],
        "polynomial_rank": 3,
        "first_v_coefficient_mod_positive_periods": "(1-u)/u P(-log(v)+log(u)-log(1-u)) + u/(1-u) P(-log(v)-log(u)+log(1-u))",
        "meaning": "The three maximal-jet ambiguities are detected by these lower-length first-power terms for the displayed MPL lifts.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--family-only", action="store_true",
                        help="Append the new family certificate using the existing exact rank record.")
    args = parser.parse_args()
    path = HERE / "cluster-dimension.json"
    source = json.loads(path.read_text())
    output_path = Path(__file__).with_suffix(".json")
    if args.family_only:
        output = json.loads(output_path.read_text())
        assert output["input_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
        family_record(output)
        output_path.write_text(json.dumps(output, indent=2) + "\n")
        print({"family_checks": output["all_weight_family"]["finite_family_checks"]})
        return
    output = {
        "scope": "Conditional finite-space diagnostic, not an all-loop injectivity theorem or physical symbol-space completeness claim",
        "input": path.name,
        "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "saved_constraints": source["constraint"],
        "boundary_alphabet": ["U=log(u)", "B=log(1-u)", "L=log(v)"],
        "normal_map": NORMAL,
        "first_jet": "J=-N(F^e)+N(F^f)/(u(1-u))",
        "leading_map": "N(F)=(D-F) tensor (B-U)-E tensor L",
        "matrix_field": "QQ, with all tensor and rational-prefactor coefficients retained",
        "weight": {},
    }
    for weight in ("2", "4", "6"):
        data = source["weight"][weight]
        bases = data["basis_orbit_coefficient"]
        tails = [basis_tail(basis) for basis in bases]
        for d, e, f in tails:
            swap = lambda w: tuple(1-a if a in (0, 1) else a for a in w)
            assert d == {swap(w): c for w, c in f.items()}
            assert e == {swap(w): c for w, c in e.items()}
        lead_columns = [leading(t) for t in tails]
        jet_columns = [jet(t) for t in tails]
        joint_columns = [
            {**{("lead", w): c for w, c in a.items()},
             **{("jet", w): c for w, c in b.items()}}
            for a, b in zip(lead_columns, jet_columns)
        ]
        lm = matrix_from_columns(lead_columns)
        jm = matrix_from_columns(jet_columns)
        bm = matrix_from_columns(joint_columns)
        lr, jr, br = lm.rank(), jm.rank(), bm.rank()
        assert br == jr
        kernels = primitive_rows(jm.to_field().nullspace())
        for vector in kernels:
            assert not any(jm.matmul(DomainMatrix.from_Matrix(
                sp.Matrix(vector))).to_Matrix())
        witnesses = [combine_basis(v, bases) for v in kernels]
        for witness in witnesses:
            ts = basis_tail(witness)
            assert all(not tensor for tensor in ts)
        output["weight"][weight] = {
            "source_dimension": len(bases),
            "leading_rank": lr,
            "leading_kernel_dimension": len(bases)-lr,
            "first_jet_rank": jr,
            "joint_rank": br,
            "first_jet_kernel_dimension": len(kernels),
            "jet_rank_on_leading_zero_space": br-lr,
            "kernel_basis_coordinates": kernels,
            "kernel_basis_orbit_coefficient": witnesses,
            "matrix_row_count": {"leading": lm.shape[0], "first_jet": jm.shape[0]},
            "swap_covariance_check": True,
        }
        print({k: v for k, v in output["weight"][weight].items()
               if k not in ("kernel_basis_coordinates", "kernel_basis_orbit_coefficient")},
              flush=True)
    family_record(output)
    output_path.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
