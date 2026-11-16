"""Verify the new full-space certificate and its blindness to weight-five constants."""

from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    spec = importlib.util.spec_from_file_location("adapter_reducer", HERE / "full-basis-adapter.py")
    adapter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(adapter)
    source = json.loads((HERE / "full-basis-system.json").read_text())
    matrix = json.loads((HERE / "full-basis-fit-matrix.json").read_text())
    result = json.loads((HERE / "full-basis-fit.json").read_text())
    assert sha256((HERE / "full-basis-system.json").read_bytes()).hexdigest() == result["system_sha256"]
    assert sha256((HERE / "full-basis-fit-matrix.json").read_bytes()).hexdigest() == result["matrix_sha256"]
    feature = {row["global_index"]: {(-1,) + tuple(power): Q(value) for power, value in row["period_terms"]}
               for row in source["boundary"]}
    for letter, entries in enumerate(source["matrix"].values()):
        for high, low, value in entries:
            feature[high][letter, low, 0, 0] = Q(value)
    reducer = adapter.Reducer()
    for row in source["basis"]:
        if row["weight"] == 5:
            index = row["global_index"]
            remainder, coordinates = reducer.remove(feature[index])
            reducer.insert(remainder, coordinates, index)
    constants = {}
    for name, period in (("zeta5", (0, 0, 1)), ("zeta2*zeta3", (1, 1, 0))):
        remainder, coordinates = reducer.remove({(-1,) + period: Q(1)})
        assert not remainder
        constants[name] = coordinates
    checks = []
    for witness in result["contradiction"]:
        left, right = {}, [Q(0), Q(0)]
        for index, value in witness["left_certificate"]:
            row, scalar = matrix["row"][index], Q(value)
            adapter.add_scaled(left, {i: Q(v) for i, v in row["A"]}, scalar)
            right = [a + scalar * Q(b) for a, b in zip(right, row["rhs"])]
        assert not left and right == [Q(v) for v in witness["rhs"]]
        actions = {}
        for name, vector in constants.items():
            actions[name] = {}
            for operator in ("Lw", "D0"):
                value = sum(Q(c) * vector.get(matrix["row"][i]["basis_global"], Q(0))
                            for i, c in witness["left_certificate"]
                            if matrix["row"][i]["operator"] == operator)
                assert value == 0
                actions[name][operator] = str(value)
        checks.append({"support": len(witness["left_certificate"]), "left_residual": 0,
                       "right": [str(v) for v in right], "constant_action": actions})
    output = {"certificate": checks,
              "weight5_constant_coordinate": {name: [[i, str(v)] for i, v in sorted(vector.items())]
                                              for name, vector in constants.items()},
              "input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                               ("full-basis-system.json", "full-basis-fit-matrix.json", "full-basis-fit.json")}}
    (HERE / "full-basis-fit-verify.json").write_text(json.dumps(output, indent=2) + "\n")
    print("Full122 certificate verified; both weight-five constant directions annihilated separately", flush=True)


if __name__ == "__main__":
    main()
