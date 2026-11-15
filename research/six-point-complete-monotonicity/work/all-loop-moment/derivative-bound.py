"""Test a graded Gaussian necessary bound using retained jets only."""

from decimal import Decimal, localcontext
from hashlib import sha256
import json
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
WORK = DIRECTORY.parent
CASE = [
    ("0.1", "mixed-confirmation.json", "two-loop-scan-log.json"),
    ("0.001", "mixed-origin001.json", "two-loop-scan-order20.json"),
    ("0.24", "mixed-near-boundary.json", "two-loop-scan-initial.json"),
]
MAX_ORDER = 6


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def number(value: Decimal) -> str:
    return format(value, ".65g")


def evaluate(center: str, three_name: str, two_name: str) -> dict:
    three_path = WORK / "three-loop-scan" / three_name
    two_path = WORK / two_name
    three = json.loads(three_path.read_text())
    two = next(
        row
        for row in json.loads(two_path.read_text())
        if row["point"] == [center] * 3 and row["pair"] == [0, 1]
    )
    assert three["point"] == two["point"]
    x = Decimal(center)
    t = -x.ln()
    r = -x / (1 - x)

    def one_loop_coefficient(n: int) -> Decimal:
        assert n >= 1
        return (
            t * (1 - r**n)
            + sum((1 - r ** (n - k)) / Decimal(k) for k in range(1, n))
        ) / (2 * n)

    h2 = {}
    source_pair = {}
    for row in two["coefficient"]:
        i, j = row["degree"]
        if min(i, j) < 1:
            continue
        if "h2_value" in row:
            value = Decimal(row["h2_value"])
            provenance = "Retained h2 coefficient."
        else:
            value = Decimal(row["value"]) - one_loop_coefficient(i) * one_loop_coefficient(j)
            provenance = "Retained E2 coefficient minus the analytic separable one-loop product."
        h2[i, j] = value
        source_pair[f"{i},{j}"] = {
            "retained_row": row,
            "method": provenance,
            "h2_scaled_coefficient": number(value),
        }

    records = []
    used_pair = set()
    for row in three["coefficient"]:
        i, j, k = row["degree"]
        if min(i, j, k) < 1 or i + j + k > MAX_ORDER:
            continue
        used_pair.update([(i, j), (j, k), (i, k)])
        signed_h3 = Decimal(row["minus_h3"])
        left = max(-signed_h3, Decimal(0)) ** 2
        factors = [h2[i, j], h2[j, k], h2[i, k]]
        assert all(factor > 0 for factor in factors)
        right = 8 * factors[0] * factors[1] * factors[2]
        records.append(
            {
                "degree": [i, j, k],
                "retained_scaled_h3": row["minus_h3"],
                "scaled_h2_pair": [number(value) for value in factors],
                "left": number(left),
                "right": number(right),
                "right_minus_left": number(right - left),
                "left_over_right": number(left / right),
                "nontrivial": signed_h3 < 0,
                "passes_on_saved_numerical_data": left <= right,
            }
        )

    assert len(records) == 20
    maximum = max(records, key=lambda row: Decimal(row["left_over_right"]))
    return {
        "point": [center] * 3,
        "source": {
            "h3_jet": str(three_path.relative_to(WORK)),
            "h3_sha256": digest(three_path),
            "pair_jet": str(two_path.relative_to(WORK)),
            "pair_sha256": digest(two_path),
            "h3_source_digits": three["digits"],
            "pair_source_digits": two["digits"],
        },
        "pair_input": {
            f"{i},{j}": source_pair[f"{i},{j}"] for i, j in sorted(used_pair)
        },
        "coefficient": records,
        "count": len(records),
        "nontrivial_count": sum(row["nontrivial"] for row in records),
        "failure_count": sum(not row["passes_on_saved_numerical_data"] for row in records),
        "maximum_ratio": maximum,
    }


with localcontext() as context:
    context.prec = 100
    result = {
        "scope": "Necessary graded Gaussian derivative bound, evaluated only by reusing existing jets and analytic one-loop coefficients. No derivative engine or transport.",
        "warning": "All retained jets are numerical, not interval enclosures; no rigorous sign or representation identification follows from a pass.",
        "bound": "max(-D_(i,j,k) h3,0)^2 <= 8 (D_(i,j,0) h2)(D_(0,j,k) h2)(D_(i,0,k) h2), with D_alpha=(-1)^|alpha| partial^alpha.",
        "maximum_total_order": MAX_ORDER,
        "scaled_jet_rule": "The positive coordinate and factorial factors cancel exactly between the two sides, so stored signed Taylor coefficients can be used directly.",
        "point": {x: evaluate(x, three, two) for x, three, two in CASE},
        "not_tested": [
            {
                "point": ["0.8", "0.1", "0.005"],
                "reason": "Retained asymmetric mixed jet stores E3 only; the needed h2 pair jets and h3 product subtraction are not saved there. No new derivative engine was run.",
            },
            {
                "point": ["0.01"] * 3,
                "reason": "Retained h3 jet exists, but no corresponding two-loop pair jet was located in the established scan records. No new evaluation was made.",
            },
        ],
    }

(DIRECTORY / "derivative-bound.json").write_text(json.dumps(result, indent=2) + "\n")
print(
    json.dumps(
        {
            x: {
                "count": row["count"],
                "nontrivial": row["nontrivial_count"],
                "failure": row["failure_count"],
                "maximum_ratio": row["maximum_ratio"]["left_over_right"][:30],
                "maximum_index": row["maximum_ratio"]["degree"],
            }
            for x, row in result["point"].items()
        },
        indent=2,
    )
)
