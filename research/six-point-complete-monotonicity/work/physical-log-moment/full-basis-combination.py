"""All RHS combinations in the cokernel of the saved full-function matrix."""

from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent


def add_scaled(target, source, scale):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + scale * value
        if not target[key]:
            del target[key]


def main():
    started = time.monotonic()
    path = HERE / "full-basis-fit-matrix.json"
    data = json.loads(path.read_text())
    rows = data["row"]
    pivots, quotient = {}, {}
    for number, row in enumerate(rows):
        vector = {i: Q(v) for i, v in row["A"]}
        right = {i: Q(v) for i, v in enumerate(row["rhs"]) if Q(v)}
        witness = {number: Q(1)}
        while vector:
            pivot = min(vector)
            lead = vector[pivot]
            if pivot not in pivots:
                pivots[pivot] = ({k: v / lead for k, v in vector.items()},
                                  {k: v / lead for k, v in right.items()},
                                  {k: v / lead for k, v in witness.items()})
                break
            old_vector, old_right, old_witness = pivots[pivot]
            add_scaled(vector, old_vector, -lead)
            add_scaled(right, old_right, -lead)
            add_scaled(witness, old_witness, -lead)
        else:
            while right:
                pivot = min(right)
                lead = right[pivot]
                if pivot not in quotient:
                    quotient[pivot] = ({k: v / lead for k, v in right.items()},
                                       {k: v / lead for k, v in witness.items()})
                    print("New quotient direction", len(quotient), "at row", number,
                          "seconds", round(time.monotonic() - started, 3), flush=True)
                    break
                old_right, old_witness = quotient[pivot]
                add_scaled(right, old_right, -lead)
                add_scaled(witness, old_witness, -lead)
    # Reduce the at-most-two quotient rows to canonical source-coordinate images.
    for pivot in sorted(quotient, reverse=True):
        right, witness = quotient[pivot]
        for earlier in sorted(q for q in quotient if q < pivot):
            old_right, old_witness = quotient[earlier]
            scale = old_right.get(pivot, Q(0))
            add_scaled(old_right, right, -scale)
            add_scaled(old_witness, witness, -scale)
    certificate = []
    for pivot, (right, witness) in sorted(quotient.items()):
        check_left, check_right = {}, {}
        for number, scalar in witness.items():
            add_scaled(check_left, {i: Q(v) for i, v in rows[number]["A"]}, scalar)
            add_scaled(check_right, {i: Q(v) for i, v in enumerate(rows[number]["rhs"]) if Q(v)}, scalar)
        assert not check_left and check_right == right
        certificate.append({"pivot": pivot, "source_image": [str(right.get(i, Q(0))) for i in range(2)],
                            "left_certificate": [[i, str(v)] for i, v in sorted(witness.items())],
                            "support": len(witness), "left_residual": 0})
    quotient_rank = len(quotient)
    if quotient_rank == 2:
        combination_kernel = []
    elif quotient_rank == 1:
        right = next(iter(quotient.values()))[0]
        combination_kernel = [[str(right.get(1, Q(0))), str(-right.get(0, Q(0)))]]
    else:
        combination_kernel = [["1", "0"], ["0", "1"]]
    result = {"matrix_sha256": sha256(path.read_bytes()).hexdigest(),
              "row_count": len(rows), "column_count": len(data["column"]),
              "coefficient_rank": len(pivots), "rhs_quotient_rank": quotient_rank,
              "joint_augmented_rank": len(pivots) + quotient_rank,
              "combination_kernel": combination_kernel, "certificate": certificate,
              "centered_source_images": [str(Q(row["source_image"][0]) - Q(1, 2) * Q(row["source_image"][1]))
                                          for row in certificate],
              "elapsed_seconds": time.monotonic() - started}
    if combination_kernel:
        free = sorted(set(range(len(data["column"]))) - set(pivots))
        particular = []
        for combination in combination_kernel:
            alpha, beta = map(Q, combination)
            answer = [Q(0)] * len(data["column"])
            for pivot in sorted(pivots, reverse=True):
                vector, right, _ = pivots[pivot]
                answer[pivot] = alpha * right.get(0, Q(0)) + beta * right.get(1, Q(0))
                answer[pivot] -= sum(value * answer[i] for i, value in vector.items() if i != pivot)
            assert all(sum(Q(v) * answer[i] for i, v in row["A"])
                       == alpha * Q(row["rhs"][0]) + beta * Q(row["rhs"][1]) for row in rows)
            particular.append([str(v) for v in answer])
        result.update({"particular": particular, "free_columns": free})
    (HERE / "full-basis-combination.json").write_text(json.dumps(result, indent=2) + "\n")
    print("COMBINATION RESULT", {k: v for k, v in result.items() if k not in ("certificate", "particular")}, flush=True)


if __name__ == "__main__":
    main()
