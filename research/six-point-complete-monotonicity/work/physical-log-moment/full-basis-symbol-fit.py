"""Project the saved complete-space matrix to maximal symbols and solve it.

No differential operators or full-function columns are recomputed here.
"""

from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_scaled(target, source, scalar):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + scalar * value
        if not target[key]:
            del target[key]


def main():
    started = time.monotonic()
    fit = load_module("saved_elimination", "product-fit.py")
    adapter = load_module("primitive_reducer", "full-basis-adapter.py")
    source_path = HERE / "full-basis-symbol-system.json"
    old_path = HERE / "full-basis-fit-matrix.json"
    source, old = json.loads(source_path.read_text()), json.loads(old_path.read_text())
    normal = {item["basis_global"]: {j: Q(value) for j, value in item["coordinates"]}
              for item in source["normal_form"]}
    projected = {}
    for row in old["row"]:
        for target, coefficient in normal[row["basis_global"]].items():
            key = row["operator"], target
            new = projected.setdefault(key, {"A": {}, "rhs": [Q(0), Q(0)]})
            add_scaled(new["A"], {i: Q(v) for i, v in row["A"]}, coefficient)
            new["rhs"] = [a + coefficient * Q(b) for a, b in zip(new["rhs"], row["rhs"])]
    rows = []
    for (operator, target), row in sorted(projected.items()):
        if row["A"] or any(row["rhs"]):
            rows.append({"operator": operator, "symbol_global": target,
                         "weight": source["symbol_basis"][target]["weight"],
                         "A": [[i, str(v)] for i, v in sorted(row["A"].items())],
                         "rhs": [str(v) for v in row["rhs"]]})
    metadata = {"point": old["point"], "root": old["root"], "column": old["column"], "row": rows,
                "symbol_system_sha256": sha256(source_path.read_bytes()).hexdigest(),
                "full_matrix_sha256": sha256(old_path.read_bytes()).hexdigest(),
                "scope": "Grade-preserving maximal-symbol projection of the saved coefficient matrix; no operator recomputation."}
    matrix_path = HERE / "full-basis-symbol-fit-matrix.json"
    matrix_path.write_text(json.dumps(metadata, indent=2) + "\n")
    result = fit.eliminate(rows, len(old["column"]))
    result.update({"row_count": len(rows), "column_count": len(old["column"]),
                   "matrix_sha256": sha256(matrix_path.read_bytes()).hexdigest(),
                   "symbol_system_sha256": metadata["symbol_system_sha256"],
                   "full_matrix_sha256": metadata["full_matrix_sha256"]})
    checks = []
    if result["contradiction"]:
        for witness in result["contradiction"]:
            left, right = {}, [Q(0), Q(0)]
            for index, coefficient in witness["left_certificate"]:
                row, coefficient = rows[index], Q(coefficient)
                add_scaled(left, {i: Q(v) for i, v in row["A"]}, coefficient)
                right = [a + coefficient * Q(b) for a, b in zip(right, row["rhs"])]
            assert not left and right == [Q(v) for v in witness["rhs"]]
            checks.append({"support": len(witness["left_certificate"]), "left_residual": 0,
                           "right": [str(v) for v in right]})
    else:
        for case, solution in enumerate(result["particular"]):
            solution = [Q(v) for v in solution]
            assert all(sum(Q(v) * solution[i] for i, v in row["A"]) == Q(row["rhs"][case]) for row in rows)
        for vector in result["kernel"]:
            vector = [Q(v) for v in vector]
            assert all(sum(Q(v) * vector[i] for i, v in row["A"]) == 0 for row in rows)
        primitive = adapter.Reducer()
        independent = []
        for index, vector in enumerate(result["kernel"]):
            numerator = {i: Q(v) for i, v in enumerate(vector[:33]) if Q(v)}
            remainder, coordinates = primitive.remove(numerator)
            if remainder:
                primitive.insert(remainder, coordinates, index)
                independent.append(index)
        result["primitive"] = {
            "convention": "The first33 columns are the independent primary A symbols modulo all lower products.",
            "particular": [{old["column"][i]: v for i, v in enumerate(solution[:33]) if Q(v)}
                           for solution in result["particular"]],
            "homogeneous_rank": len(independent), "independent_kernel_index": independent,
            "homogeneous": [{old["column"][i]: v for i, v in enumerate(result["kernel"][n][:33]) if Q(v)}
                            for n in independent],
        }
        checks.append({"particular_residual": [0, 0], "homogeneous_residual": 0,
                       "kernel_dimension": len(result["kernel"])})
    result["check"] = checks
    result["elapsed_seconds"] = time.monotonic() - started
    (HERE / "full-basis-symbol-fit.json").write_text(json.dumps(result, indent=2) + "\n")
    print("SYMBOL RESULT", {key: value for key, value in result.items()
                            if key not in ("kernel", "particular", "primitive", "contradiction")},
          "contradictions", len(result["contradiction"]), flush=True)
    if "primitive" in result:
        print("PRIMITIVE", result["primitive"], flush=True)


if __name__ == "__main__":
    main()
