# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Exploratory quadrature of the centered scalar-hexagon Mellin moment.

Run with uv run research/six-point-complete-monotonicity/work/ladder-kernel/moment-diagnostic.py.
These are floating-point diagnostics, not interval certificates or a proof of identification.
"""

import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


def evaluate(point, nodes, cutoff=40.0):
    u, v, w = point
    coordinate, weight = leggauss(nodes)
    coordinate *= cutoff
    weight *= cutoff
    x = np.exp(coordinate[:, None])
    y = np.exp(coordinate[None, :])
    weights = weight[:, None] * weight[None, :]
    log_q = np.log1p(1 / x) + np.log1p(1 / y)
    q = (1 + 1 / x) * (1 + 1 / y)
    denominator = 1 + u * x + v * y
    gap = q - w
    if w == 1:
        divided_log = np.divide(log_q, gap, out=np.ones_like(gap), where=gap > 1e-8)
    else:
        divided_log = (log_q - math.log(w)) / gap
    measure = weights * divided_log / denominator
    centered_log = coordinate[:, None] - coordinate[None, :] + math.log(u / v)
    zeta_2 = math.pi**2 / 6
    coefficient = centered_log**2 / 2 - zeta_2
    ratio_u = u * x / denominator
    ratio_v = v * y / denominator
    value = 4 * np.sum(measure * coefficient)
    scaled_uv = 4 * np.sum(
        measure * (2 * ratio_u * ratio_v * coefficient + (ratio_u - ratio_v) * centered_log - 1)
    )
    return {
        "point": list(point),
        "nodes_per_direction": nodes,
        "log_parameter_cutoff": cutoff,
        "candidate_value": float(value),
        "candidate_scaled_uv": float(scaled_uv),
    }


result = {
    "status": "Exploratory floating-point quadrature; finite parameter cutoff; not rigorous",
    "definition": "4[s^2] (u/v)^s I_s/[Gamma(1+s) Gamma(1-s)]",
    "rows": [evaluate(point, nodes) for point in ((1.0, 1.0, 1.0), (0.1, 0.1, 0.1)) for nodes in (160, 320)],
    "comparison": {
        "source": "../three-loop-scan/kernel-diagnostic.json, author-basis continuation",
        "point": [0.1, 0.1, 0.1],
        "g549_over_sqrt_delta": "267.934996828848140922147172081381839009821486",
        "scaled_uv": "13.0217512864865713671313324983941656023745319",
    },
}
target = Path(__file__).with_name("moment-diagnostic.json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
