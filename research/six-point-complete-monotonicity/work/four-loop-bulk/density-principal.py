"""Mixed double-scaling logarithms of the actual four-loop cut density.

Uses only the retained author coefficient formula and saved exact HPL cut map.
"""

from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import types

import sympy as sp

HERE = Path(__file__).resolve().parent
WORK = HERE.parent


def main():
    parser_path = WORK / "hpl-certificate/common.py"
    parser = types.ModuleType("author_double_scaling_parser")
    parser.__file__ = str(parser_path)
    prefix = parser_path.read_text().partition("\nZBOUNDS=")[0]
    exec(compile(prefix, str(parser_path), "exec"), parser.__dict__)
    author = parser.parse_data()
    transform_path = HERE / "density/transform.json"
    transform = json.loads(transform_path.read_text())["transform"]
    unordered = {}
    for (loop, p, q), expression in author.items():
        if loop != 4 or q < 1:
            continue
        density = defaultdict(lambda: sp.Integer(0))
        for word, coefficient in expression.items():
            for target, value in transform[word].items():
                density[target] += coefficient * sp.sympify(value)
        unordered[p, q] = {word: sp.expand(value) for word, value in density.items() if sp.expand(value) != 0}
    records = []
    for p in range(1, 8):
        for q in range(1, 9 - p):
            key = max(p, q), min(p, q)
            if key not in unordered:
                raise ValueError(("Uncovered mixed author coefficient", key))
            records.append({"log_u_power": p, "log_v_power": q, "degree": p + q,
                            "source_label": [4, *key],
                            "expression": [{"word": word, "coefficient": str(value)}
                                           for word, value in sorted(unordered[key].items())]})
    maximum = max(row["degree"] for row in records if row["expression"])
    result = {
        "normalization": "Actual E^(4)=Q4; cyclic author fixed argument u_source becomes physical w.",
        "log_convention": "t_u=log(1/u), t_v=log(1/v).",
        "cut_convention": "W=-Disc_w E/(2*pi*i)=+Disc_t E/(2*pi*i), t=1-w=1/r.",
        "definition": "W_LP(u,v;r)=sum_(p,q>=1) D_pq(r)*t_u^p*t_v^q plus terms independent of one logarithm.",
        "scope": "Exact mixed part of the supplied leading-power double-scaling model; omitted power corrections are not bounded.",
        "ordered_label_count": len(records),
        "nonzero_ordered_count": sum(bool(row["expression"]) for row in records),
        "nonzero_unordered_count": sum(bool(value) for value in unordered.values()),
        "maximum_nonzero_log_degree": maximum,
        "mixed_log_coefficient": records,
        "highest_sector": {
            "A": "-log(r)", "B": "-log(1-r)",
            "density": "A*t_u*t_v*(t_u**2+t_v**2)**2/128+B*t_u**2*t_v**2*(t_u**2+t_v**2)/256",
            "harmonic_leading": "[A*(5*h_i**4+18*h_i**2*h_j**2+5*h_j**4)+4*B*h_i*h_j*(h_i**2+h_j**2)]/(128*i*j)",
            "positive_basis_coefficients": {"D51": "A/128", "D42": "B/256", "D33": "A/64"},
        },
        "input_sha256": {str(path.relative_to(WORK)): sha256(path.read_bytes()).hexdigest()
                         for path in (parser.SOURCE, parser_path, transform_path)},
    }
    (HERE / "density-principal.json").write_text(json.dumps(result, indent=2) + "\n")
    print({key: result[key] for key in ("ordered_label_count", "nonzero_ordered_count",
                                       "nonzero_unordered_count", "maximum_nonzero_log_degree")}, flush=True)
    for row in records:
        if row["degree"] == maximum and row["expression"]:
            print(row, flush=True)


if __name__ == "__main__":
    main()
