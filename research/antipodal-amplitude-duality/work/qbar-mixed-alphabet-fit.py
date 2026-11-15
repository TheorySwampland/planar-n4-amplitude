# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Bounded exact search for alphabet-preserving pairs in the fitted Li2 set."""

from collections import defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json
import time
import sympy as sp

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("finite_mixed_lift", HERE / "qbar-finite-mixed-lift.py")
m = module_from_spec(spec)
spec.loader.exec_module(m)
u, v, x = m.u, m.v, m.x


def main():
    started = time.monotonic()
    data = json.loads((HERE / "qbar-dilog-factor.json").read_text())
    candidate = data["candidate"]
    source_data = json.loads((HERE / "qbar-finite-cobracket.json").read_text())
    allowed = set(source_data["extended_tau_alphabet"])
    used = [i for i, item in enumerate(candidate)
            if set(item["log_argument"]) | set(item["log_one_minus_argument"]) <= allowed]
    rational = {}
    for i in used:
        expr = sp.cancel(sp.sympify(candidate[i]["argument"], locals={"u": u, "v": v, "x": x, "tau": m.tau}).subs(m.tau, m.tau_x))
        rational[i] = tuple(sp.Poly(p, u, v, x, domain=sp.QQ) for p in sp.fraction(expr))
    known = sorted((sp.Poly(expr, u, v, x, domain=sp.QQ) for expr, index in m.fit.old_canonical.items()
                    if set(m.fit.old_image[index]) <= allowed), key=lambda p: p.total_degree())

    def supported(poly):
        if poly.is_zero:
            return False
        for factor in known:
            if any(poly.degree(variable) < factor.degree(variable) for variable in (u, v, x)):
                continue
            while poly.total_degree() >= factor.total_degree():
                quotient, remainder = poly.div(factor)
                if not remainder.is_zero:
                    break
                poly = quotient
            if poly.total_degree() == 0:
                return True
        return poly.total_degree() == 0

    compatible = []
    original_compatible = []
    for count, (i, j) in enumerate(combinations(used, 2), 1):
        a, b = rational[i]
        c, d = rational[j]
        transforms = ((c, d, 1, "z"), (d-c, d, -1, "1-z"),
                      (d, c, -1, "1/z"), (d, d-c, 1, "1/(1-z)"),
                      (c-d, c, 1, "1-1/z"), (c, c-d, -1, "z/(z-1)"))
        for p, q, sign, name in transforms:
            if supported(a*q-p*b):
                compatible.append((i, j, sign, name))
                if name == "z":
                    original_compatible.append((i, j))
                break
        if count % 200 == 0:
            print("Pair", count, "compatible", len(compatible), "seconds", round(time.monotonic()-started, 1), flush=True)
    vectors = {i: {tuple(pair): F(value) for pair, value in candidate[i]["wedge"]} for i in used}
    columns = [{pair: sign*value for pair, value in m.exterior_wedge(vectors[i], vectors[j]).items()}
               for i, j, sign, _ in compatible]
    target = {tuple(map(tuple, pair)): F(value) for pair, value in source_data["sector"]["full"]["cobracket"]}
    rows = sorted(set().union(target, *columns))
    matrix = sp.Matrix([[column.get(row, 0) for column in columns] for row in rows])
    rhs = sp.Matrix([target.get(row, 0) for row in rows])
    reduced, pivots = matrix.row_join(rhs).rref()
    rank = sum(pivot < len(columns) for pivot in pivots)
    complete = all(reduced[row, len(columns)] == 0 for row in range(rank, reduced.rows))
    solution = []
    if complete:
        reconstructed = defaultdict(F)
        for row, column in enumerate(pivots[:rank]):
            coefficient = F(reduced[row, len(columns)])
            if coefficient:
                i, j, sign, name = compatible[column]
                solution.append({"first_candidate": i, "second_candidate": j,
                                 "second_transform": name, "coefficient": str(coefficient)})
                m.add_to(reconstructed, columns[column], coefficient)
        if m.clean(reconstructed) != target:
            raise ValueError("Alphabet-preserving lift reconstruction failed")
    result = {"scope": "Finite exact search on the six anharmonic transforms of the 51 candidate dilog directions; simultaneous transforms reduce each candidate pair to six relative cases",
              "source_alphabet": sorted(allowed), "candidate_count": len(used),
              "candidate_pair_count": len(used)*(len(used)-1)//2,
              "original_representative_compatible_pair_count": len(original_compatible),
              "compatible_pair_count": len(compatible), "column_rank": rank,
              "augmented_rank": len(pivots), "complete": complete,
              "compatible_pair": [list(pair) for pair in compatible], "solution": solution,
              "seconds": round(time.monotonic()-started, 3),
              "limitation": "Failure rules out this finite S3-completed direction set, not a larger rational dilog argument set or a different type of nonclassical function block."}
    if not complete:
        baseline = json.loads((HERE / "qbar-finite-mixed-lift.json").read_text())
        present = {(i, j) for i, j, _, _ in compatible}
        additions = [tuple(pair) for pair, _ in baseline["coefficient"] if tuple(pair) not in present]
        augmented_columns = columns + [m.exterior_wedge(vectors[i], vectors[j]) for i, j in additions]
        augmented_rows = sorted(set().union(target, *augmented_columns))
        extended = sp.Matrix([[column.get(row, 0) for column in augmented_columns] + [target.get(row, 0)] for row in augmented_rows])
        reduced2, pivots2 = extended.rref()
        if any(pivot >= len(augmented_columns) for pivot in pivots2):
            raise ValueError("Baseline augmentation unexpectedly failed")
        reconstruction = defaultdict(F)
        hybrid = []
        for row, column in enumerate(pivots2):
            coefficient = F(reduced2[row, len(augmented_columns)])
            if not coefficient:
                continue
            if column < len(columns):
                i, j, sign, name = compatible[column]
            else:
                i, j = additions[column-len(columns)]
                name = "z"
            hybrid.append({"first_candidate": i, "second_candidate": j, "second_transform": name,
                           "coefficient": str(coefficient), "alphabet_preserving": column < len(columns)})
            m.add_to(reconstruction, augmented_columns[column], coefficient)
        if m.clean(reconstruction) != target:
            raise ValueError("Hybrid reconstruction failed")
        result["hybrid"] = {"block_count": len(hybrid), "alphabet_enlarging_block_count": sum(not item["alphabet_preserving"] for item in hybrid),
                            "exact_cobracket_reconstruction": True, "block": hybrid}
    (HERE / "qbar-mixed-alphabet-fit.json").write_text(json.dumps(result, indent=2)+"\n")
    print({key: value for key, value in result.items() if key not in ("compatible_pair", "source_alphabet", "solution", "hybrid")}, flush=True)
    if "hybrid" in result:
        print({key: value for key, value in result["hybrid"].items() if key != "block"}, flush=True)


if __name__ == "__main__":
    main()
