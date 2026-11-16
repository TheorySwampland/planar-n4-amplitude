"""Exact necessary weighted first-moment fit in the complete 122-slot space.

The old right-hand sides are reused verbatim; only the expanded ansatz is new.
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


def add_scaled(target, source, scalar):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + scalar * value
        if not target[key]:
            del target[key]


def main():
    started = time.monotonic()
    spec = importlib.util.spec_from_file_location("saved_fit_operators", HERE / "product-fit.py")
    fit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fit)
    source_path = HERE / "full-basis-system.json"
    data = json.loads(source_path.read_text())
    previous_path = HERE / "product-fit-matrix.json"
    previous = json.loads(previous_path.read_text())
    letters = ["u", "v", "w", "1-u", "1-v", "1-w", "yu", "yv", "yw"]
    matrix = [defaultdict(dict) for _ in letters]
    for letter, entries in data["matrix"].items():
        for high, low, value in entries:
            matrix[letters.index(letter)][high][low] = Q(value)

    @lru_cache(None)
    def descend(index, word):
        if not word:
            return {index: Q(1)}
        out = {}
        for low, value in matrix[word[0]].get(index, {}).items():
            add_scaled(out, descend(low, word[1:]), value)
        return out

    def apply(operator, vector):
        out = {}
        for word, value in operator.items():
            for high, coefficient in vector.items():
                add_scaled(out, descend(high, word), value * coefficient)
        return out

    point = tuple(Q(value) for value in previous["point"])
    operators, root = fit.build_operators(point)
    right = {name: ({}, {}) for name in ("Lw", "D0")}
    for row in previous["row"]:
        for case, value in enumerate(row["rhs"]):
            if Q(value):
                right[row["operator"]][case][row["basis_global"]] = Q(value)
    rows = []
    for name in ("Lw", "D0"):
        columns = [apply(operators[name], {i: Q(v) for i, v in item["coordinates"]})
                   for item in data["generator"]]
        targets = sorted(set().union(*(set(column) for column in columns), *(set(r) for r in right[name])))
        for target in targets:
            rows.append({"operator": name, "basis_global": target,
                         "basis": data["basis"][target]["expression"],
                         "weight": data["basis"][target]["weight"],
                         "A": [[i, str(column[target])] for i, column in enumerate(columns) if column.get(target)],
                         "rhs": [str(r.get(target, 0)) for r in right[name]]})
        print(name, "rows", len(targets), "seconds", round(time.monotonic() - started, 3), flush=True)
    metadata = {"point": previous["point"], "root": str(root),
                "source_sha256": sha256(source_path.read_bytes()).hexdigest(),
                "old_rhs_sha256": sha256(previous_path.read_bytes()).hexdigest(),
                "column": [item["id"] for item in data["generator"]], "row": rows,
                "scope": "Exact rational specialization of differential coefficients; full pure-function coaction coordinates retained."}
    matrix_path = HERE / "full-basis-fit-matrix.json"
    matrix_path.write_text(json.dumps(metadata, indent=2) + "\n")
    result = fit.eliminate(rows, 122)
    checks = []
    for witness in result["contradiction"]:
        left, value = {}, [Q(0), Q(0)]
        for index, scalar in witness["left_certificate"]:
            scalar = Q(scalar)
            add_scaled(left, {i: Q(v) for i, v in rows[index]["A"]}, scalar)
            value = [a + scalar * Q(b) for a, b in zip(value, rows[index]["rhs"])]
        assert not left and value == [Q(v) for v in witness["rhs"]]
        checks.append({"support": len(witness["left_certificate"]), "left_residual": 0,
                       "right": [str(v) for v in value]})
    result.update({"column_count": 122, "row_count": len(rows), "point": previous["point"],
                   "root": str(root), "certificate_check": checks,
                   "individual_augmented_rank": [result["coefficient_rank"] + int(any(Q(w["rhs"][c])
                       for w in result["contradiction"])) for c in range(2)],
                   "matrix_sha256": sha256(matrix_path.read_bytes()).hexdigest(),
                   "system_sha256": metadata["source_sha256"],
                   "elapsed_seconds": time.monotonic() - started})
    (HERE / "full-basis-fit.json").write_text(json.dumps(result, indent=2) + "\n")
    print("RESULT", {k: v for k, v in result.items() if k not in ("contradiction", "kernel", "particular")},
          "contradictions", len(result["contradiction"]), flush=True)


if __name__ == "__main__":
    main()
