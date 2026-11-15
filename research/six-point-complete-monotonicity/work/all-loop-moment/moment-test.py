"""Necessary moment tests using saved amplitude values, without transport.

All arithmetic on the stored decimal real parts is exact rational arithmetic.
The source values themselves are numerical and have no interval error bound.
"""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import factorial
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
WORK = DIRECTORY.parent
SOURCE = {
    "diagonal": WORK / "five-loop-scan" / "diagonal-point.json",
    "asymmetric": WORK / "five-loop-asymmetric" / "point.json",
}


def decimal_string(value: Fraction, digits: int = 85) -> str:
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        ((-1) ** column)
        * matrix[0][column]
        * determinant(
            [row[:column] + row[column + 1 :] for row in matrix[1:]]
        )
        for column in range(len(matrix))
    )


def principal_minor_record(
    sequence: dict[int, Fraction], offset: int, dimension: int
) -> dict:
    record = {
        "offset": offset,
        "dimension": dimension,
        "entry_rule": "sequence[offset + i + j]",
        "known_minors": [],
        "missing_minors": [],
    }
    for size in range(1, dimension + 1):
        for subset in combinations(range(dimension), size):
            missing = sorted(
                {
                    offset + i + j
                    for i in subset
                    for j in subset
                    if offset + i + j not in sequence
                }
            )
            if missing:
                record["missing_minors"].append(
                    {"index": list(subset), "missing_sequence_index": missing}
                )
                continue
            value = determinant(
                [[sequence[offset + i + j] for j in subset] for i in subset]
            )
            record["known_minors"].append(
                {
                    "index": list(subset),
                    "determinant": decimal_string(value),
                    "stored_decimal_sign": (value > 0) - (value < 0),
                }
            )
    return record


def point_record(path: Path) -> dict:
    raw = json.loads(path.read_text())
    f = {0: Fraction(1)}
    for key, value in raw["amplitude"].items():
        loop = int(key)
        f[loop] = (-1) ** loop * Fraction(value[0])

    # F' = H' F, where F(z) = E(-z), H(z) = log F(z).
    # h_n = f_n - sum_{k=1}^{n-1} (n-k) f_k h_{n-k}/n.
    h: dict[int, Fraction] = {}
    for loop in range(1, max(f) + 1):
        if loop not in f:
            break
        h[loop] = f[loop] - sum(
            Fraction(loop - k, loop) * f[k] * h[loop - k]
            for k in range(1, loop)
        )

    mu = {loop: factorial(loop) * value for loop, value in f.items()}
    p = {
        loop: Fraction(loop, 2 ** (loop - 1)) * value
        for loop, value in h.items()
    }
    laplace = [principal_minor_record(mu, offset, 3) for offset in (0, 1)]
    gaussian = [
        principal_minor_record(p, 1, 3 if len(h) >= 5 else 2),
        principal_minor_record(p, 2, 2 if len(h) >= 4 else 1),
    ]

    return {
        "point": raw.get("point", [raw.get("x")] * 3),
        "source": str(path.relative_to(WORK)),
        "source_sha256": sha256(path.read_bytes()).hexdigest(),
        "source_digits": raw["digits"],
        "source_real_imaginary_amplitude": raw["amplitude"],
        "source_global_imaginary_diagnostic": raw["max_imaginary_part"],
        "input_warning": "Numerical transport data, not rigorous enclosures; imaginary parts are diagnostics, not error bounds.",
        "f": {str(k): decimal_string(v) for k, v in f.items()},
        "h": {str(k): decimal_string(v) for k, v in h.items()},
        "mu": {str(k): decimal_string(v) for k, v in mu.items()},
        "p": {str(k): decimal_string(v) for k, v in p.items()},
        "laplace_moment_minor": laplace,
        "gaussian_trace_moment_minor": gaussian,
        "unscaled_resolvent_minor_f2_minus_f1_squared": decimal_string(
            f[2] - f[1] ** 2
        ),
        "missing_amplitude_loops": [k for k in range(max(f) + 1) if k not in f],
        "all_available_laplace_minors_positive": all(
            minor["stored_decimal_sign"] > 0
            for matrix in laplace
            for minor in matrix["known_minors"]
        ),
        "all_available_gaussian_minors_positive": all(
            minor["stored_decimal_sign"] > 0
            for matrix in gaussian
            for minor in matrix["known_minors"]
        ),
    }


result = {
    "scope": "New necessary moment tests on existing numerical full-amplitude values only; no coordinate transport or derivative scan.",
    "normalization": "E(a)=exp(R6-gammaK*Y/8), task a=gYM^2*Nc/(8*pi^2), no cosmic factor; fL=(-1)^L E^(L).",
    "arithmetic": "Exact rational arithmetic on the saved real decimal strings; decimal rendering has 85 significant digits.",
    "coefficient_definition": {
        "h": "[z^L] log(sum_n f_n*z^n)",
        "mu": "L!*fL; mu0=1",
        "p": "L*hL/2^(L-1); required by det(I+2*a*A)^(-1/2)",
    },
    "point": {name: point_record(path) for name, path in SOURCE.items()},
}
(DIRECTORY / "moment-test.json").write_text(json.dumps(result, indent=2) + "\n")
print(
    json.dumps(
        {
            name: {
                "amplitude_loop": sorted(point["f"]),
                "laplace_minors_positive": point["all_available_laplace_minors_positive"],
                "gaussian_minors_positive": point["all_available_gaussian_minors_positive"],
                "resolvent_variance": point["unscaled_resolvent_minor_f2_minus_f1_squared"][:35],
            }
            for name, point in result["point"].items()
        },
        indent=2,
    )
)
