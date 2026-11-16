"""Append only zeta2 times the missing symmetric F1 sum to the saved fit.

The eighty old columns are read unchanged. New descendants are reduced using
their exact coproduct and boundary data; no function values are sampled.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + coefficient * value
        if not target[key]:
            del target[key]


class Reducer:
    def __init__(self):
        self.pivots = {}

    def reduce(self, original, new_index=None):
        vector, coordinates = dict(original), {}
        while vector:
            key = min(vector)
            coefficient = vector[key]
            if key not in self.pivots:
                if new_index is None:
                    raise ValueError(("New lower direction required", key, vector))
                vector = {k: v / coefficient for k, v in vector.items()}
                row = {new_index: 1 / coefficient}
                add_scaled(row, coordinates, -1 / coefficient)
                self.pivots[key] = vector, row
                return {new_index: Q(1)}
            pivot, row = self.pivots[key]
            add_scaled(vector, pivot, -coefficient)
            add_scaled(coordinates, row, coefficient)
        return coordinates


def main():
    start = time.monotonic()
    fit = module("saved_fit_operators", "product-fit.py")
    bridge = module("appendix_bridge", "full-basis-normalization.py")
    data = json.loads((HERE / "product-fit-system.json").read_text())
    saved_matrix = json.loads((HERE / "product-fit-matrix.json").read_text())
    saved_result = json.loads((HERE / "product-fit-result.json").read_text())
    letters = ["u", "v", "w", "1-u", "1-v", "1-w", "yu", "yv", "yw"]
    matrix = [defaultdict(dict) for _ in letters]
    for letter, entries in data["matrix"].items():
        for row, col, coefficient in entries:
            matrix[letters.index(letter)][row][col] = Q(coefficient)
    boundaries = {}
    for row in data["boundary"]:
        index = data["offset"][row["weight"]] + row["index"] - 1
        boundaries[index] = {tuple(p): Q(v) for p, v in row["period_terms"]}

    def features(index):
        result = {(-1,) + power: value for power, value in boundaries[index].items()}
        for letter in range(9):
            result.update({(letter, lower, 0, 0): value
                           for lower, value in matrix[letter].get(index, {}).items()})
        return result

    reducers = {}
    for weight in range(2, 6):
        reducer = Reducer()
        for row in data["basis"]:
            if row["weight"] == weight:
                index = row["global_index"]
                assert reducer.reduce(features(index), index) == {index: Q(1)}
        reducers[weight] = reducer

    @lru_cache(None)
    def signature(index):
        result = {((), power): value for power, value in boundaries[index].items()}
        for letter in range(9):
            for lower, coefficient in matrix[letter].get(index, {}).items():
                for (word, power), value in signature(lower).items():
                    key = ((letters[letter],) + word, power)
                    result[key] = result.get(key, Q(0)) + coefficient * value
        return {k: v for k, v in result.items() if v}

    small = Reducer()
    for row in data["basis"]:
        if row["weight"] == 3:
            index = row["global_index"]
            assert small.reduce(signature(index), index) == {index: Q(1)}

    new_lower = []

    def reduce_or_extend(weight, features, expression):
        reducer = reducers[weight]
        try:
            return reducer.reduce(features)
        except ValueError:
            index = len(data["basis"])
            entry = {"global_index": index, "weight": weight, "expression": expression}
            data["basis"].append(entry)
            boundary = {}
            coaction = []
            for key, value in features.items():
                if key[0] == -1:
                    boundary[key[1:]] = value
                else:
                    letter, lower = key[:2]
                    matrix[letter][index][lower] = value
                    coaction.append([letters[letter], lower, str(value)])
            boundaries[index] = boundary
            new_lower.append({**entry, "coproduct": coaction,
                              "boundary": [[list(p), str(v)] for p, v in boundary.items()]})
            return reducer.reduce(features, index)

    @lru_cache(None)
    def times_zeta2(index):
        result = {(-1, power[0] + 1, power[1], power[2]): value
                  for power, value in boundaries[index].items()}
        for letter in range(9):
            for lower, coefficient in matrix[letter].get(index, {}).items():
                for target, value in times_zeta2(lower).items():
                    key = (letter, target, 0, 0)
                    result[key] = result.get(key, Q(0)) + coefficient * value
        return reduce_or_extend(data["basis"][index]["weight"] + 2, result,
                                "Z[2]*(" + data["basis"][index]["expression"] + ")")

    s4 = sum(bridge.F1(a) for a in range(3)).signature
    first = {}
    first_records = []
    for letter, label in enumerate(letters):
        cofunction = {(word[1:], power): value for (word, power), value in s4.items()
                      if word and word[0] == label}
        ordinary = small.reduce(cofunction)
        weighted = {}
        for index, coefficient in ordinary.items():
            add_scaled(weighted, times_zeta2(index), coefficient)
        first[letter] = weighted
        first_records.append({"letter": label,
                              "S4_cofunction": [[i, str(v)] for i, v in sorted(ordinary.items())],
                              "zeta2_S4_cofunction": [[i, str(v)] for i, v in sorted(weighted.items())]})
    print("New column descendants mapped; added lower directions", len(new_lower),
          "seconds", round(time.monotonic() - start, 3), flush=True)

    @lru_cache(None)
    def descend(index, word):
        if not word:
            return {index: Q(1)}
        result = {}
        for lower, coefficient in matrix[word[0]].get(index, {}).items():
            add_scaled(result, descend(lower, word[1:]), coefficient)
        return result

    def new_descend(word):
        assert word, "The necessary operator must annihilate the algebraic prefactor"
        result = {}
        for lower, coefficient in first[word[0]].items():
            add_scaled(result, descend(lower, word[1:]), coefficient)
        return result

    point = tuple(Q(x) for x in saved_matrix["point"])
    operators, root = fit.build_operators(point)
    columns = {}
    for name in ("Lw", "D0"):
        result = {}
        for word, coefficient in operators[name].items():
            add_scaled(result, new_descend(word), coefficient)
        columns[name] = result
    rows = []
    for row in saved_matrix["row"]:
        new = dict(row)
        coefficient = columns[row["operator"]].pop(row["basis_global"], Q(0))
        new["A"] = row["A"] + ([[80, str(coefficient)]] if coefficient else [])
        rows.append(new)
    for name, column in columns.items():
        for target, value in sorted(column.items()):
            rows.append({"operator": name, "basis_global": target,
                         "basis": data["basis"][target]["expression"],
                         "weight": data["basis"][target]["weight"],
                         "A": [[80, str(value)]], "rhs": ["0", "0"]})
    old_witness_action = []
    for witness in saved_result["contradiction"]:
        action = sum(Q(value) * Q(dict(rows[index]["A"]).get(80, "0"))
                     for index, value in witness["left_certificate"])
        old_witness_action.append({"new_column_action": str(action), "old_rhs": witness["rhs"]})
    result = fit.eliminate(rows, 81)
    certificate_checks = []
    for witness in result["contradiction"]:
        left = {}
        right = [Q(0), Q(0)]
        for index, value in witness["left_certificate"]:
            scalar = Q(value)
            add_scaled(left, {column: Q(coefficient) for column, coefficient in rows[index]["A"]}, scalar)
            right = [a + scalar * Q(b) for a, b in zip(right, rows[index]["rhs"])]
        assert not left and right == [Q(v) for v in witness["rhs"]]
        certificate_checks.append({"support": len(witness["left_certificate"]),
                                   "left_residual": 0, "right": [str(v) for v in right]})
    result.update({
        "column_count": 81, "row_count": len(rows), "new_column": "Z[2]*(F1u+F1v+F1w)",
        "point": saved_matrix["point"], "root": str(root),
        "old_witness_action": old_witness_action,
        "first_coproduct": first_records,
        "new_lower_direction": new_lower,
        "certificate_check": certificate_checks,
        "elapsed_seconds": time.monotonic() - start,
        "input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                         for name in ("product-fit-system.json", "product-fit-matrix.json", "product-fit-result.json",
                                      "full-basis-normalization.py", "source/1308.2276v2/R63.tex")},
        "scope": "One new period-product direction only; the full 122-direction physical hexagon space is not tested.",
    })
    (HERE / "full-basis-s4-matrix.json").write_text(json.dumps({"row": rows}, indent=2) + "\n")
    result["matrix_sha256"] = sha256((HERE / "full-basis-s4-matrix.json").read_bytes()).hexdigest()
    (HERE / "full-basis-s4.json").write_text(json.dumps(result, indent=2) + "\n")
    print("RESULT", {key: value for key, value in result.items()
                     if key not in {"first_coproduct", "contradiction", "kernel", "particular", "input_sha256"}},
          "contradictions", len(result["contradiction"]), flush=True)


if __name__ == "__main__":
    main()
