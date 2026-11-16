# /// script
# dependencies = ["sympy==1.14.0", "python-flint"]
# ///
"""Bounded recursive-corner test on the saved weak weight-six space only."""

from collections import defaultdict
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("boundary", HERE / "boundary-injectivity.py")
b = module_from_spec(spec)
spec.loader.exec_module(b)

# Corner v=1-eps, u=eps*r, w=eps*(1-r).
# Output alphabet R=log(r), B=log(1-r), E=log(eps).
CORNER = ({0: 1, 1: -1}, {0: -1, 1: -1, 2: -2},
          {0: -1, 1: 1}, {0: -1, 2: -1}, {2: 1},
          {1: -1, 2: -1})
CYCLIC = tuple(tuple((j + k) % 3 for j in range(3))
               + tuple((j + k) % 3 + 3 for j in range(3))
               for k in range(3))


@cache
def corner_word(word):
    if not word:
        return {(): 1}
    result = defaultdict(int)
    for prefix, coefficient in corner_word(word[:-1]).items():
        for letter, value in CORNER[word[-1]].items():
            result[prefix + (letter,)] += coefficient * value
    return b.clean(result)


@cache
def orbit_symbol(key):
    word = tuple("abcdef".index(letter) for letter in key)
    return {tuple(g[a] for a in word): 1 for g in b.GROUP}


def expand_basis(basis):
    result = defaultdict(int)
    for key, coefficient in basis.items():
        b.add_into(result, orbit_symbol(key), coefficient)
    return b.clean(result)


def corner_column(symbol, prefix_length):
    result = defaultdict(int)
    for word, coefficient in symbol.items():
        for channel, permutation in enumerate(CYCLIC):
            image = tuple(permutation[a] for a in word)
            if image[prefix_length - 1] != 4:
                continue
            suffix = image[prefix_length:]
            for normal, value in corner_word(image[:prefix_length - 1]).items():
                result[channel, suffix, normal] += coefficient * value
    return b.clean(result)


def tag(columns, label):
    return [{(label, key): coefficient for key, coefficient in column.items()}
            for column in columns]


def concatenate_columns(first, second):
    return [{**a, **c} for a, c in zip(first, second)]


def main():
    path = HERE / "cluster-dimension.json"
    source = json.loads(path.read_text())
    bases = source["weight"]["6"]["basis_orbit_coefficient"]
    assert len(bases) == 51
    symbols = [expand_basis(basis) for basis in bases]
    jets = tag([b.jet(b.basis_tail(basis)) for basis in bases], "jet")
    leads = tag([b.leading(b.basis_tail(basis)) for basis in bases], "lead")
    cumulative = [{} for _ in bases]
    records = []
    for prefix_length in range(2, 7):
        new = tag([corner_column(symbol, prefix_length) for symbol in symbols],
                  f"prefix_{prefix_length}")
        cumulative = concatenate_columns(cumulative, new)
        matrix = b.matrix_from_columns(cumulative)
        rank = matrix.rank()
        joint_jet_rank = b.matrix_from_columns(concatenate_columns(cumulative, jets)).rank()
        joint_lead_rank = b.matrix_from_columns(concatenate_columns(cumulative, leads)).rank()
        remaining = 51 - rank
        jet_rank = joint_jet_rank - rank
        record = {
            "prefix_depth": prefix_length,
            "constraint_rank": rank,
            "remaining_dimension": remaining,
            "maximal_first_jet_rank": jet_rank,
            "maximal_first_jet_kernel_dimension": remaining - jet_rank,
            "leading_boundary_rank": joint_lead_rank - rank,
            "constraint_rows": matrix.shape[0],
        }
        records.append(record)
        print(record, flush=True)
    assert records[0]["remaining_dimension"] == 41
    assert records[0]["maximal_first_jet_rank"] == 40
    # Keep explicit coordinates for any remaining maximal-jet ambiguity.
    joint = b.matrix_from_columns(concatenate_columns(cumulative, jets))
    kernel = b.primitive_rows(joint.to_field().nullspace())
    witnesses = [b.combine_basis(vector, bases) for vector in kernel]
    output = {
        "scope": "Bounded exact weight-six test using necessary recursive symbol-level any-angle branch-cut constraints only; no empirical C4 pruning",
        "source": path.name,
        "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "source_dimension": 51,
        "source_constraints": source["constraint"],
        "corner": "v=1-eps, u=eps*r, w=eps*(1-r)",
        "corner_alphabet": ["R=log(r)", "B=log(1-r)", "E=log(eps)"],
        "letter_map": CORNER,
        "condition": "For every fixed suffix and prefix length m=2..6, strip a terminal e from the prefix and set its corner-normal symbol to zero, plus cyclic d/f corners",
        "primary_source": ["https://arxiv.org/html/2012.12286v2#S3.SS1 equation (36)",
                           "https://arxiv.org/html/2204.11901v2#S3.SS1 equation (31)"],
        "stage": records,
        "remaining_maximal_jet_kernel": witnesses,
        "qualification": "Necessary symbol-level corner constraints do not assert full function-level regularity or all-weight space completeness",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
