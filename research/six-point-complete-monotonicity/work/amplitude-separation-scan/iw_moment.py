#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Log-coordinate quadrature for I_W and its scaled signed derivatives.

I_W(u,v) = integral_{A,B>0} W(A,B) /
          ((A+B+AB)(1+uA)(1+vB)) dA dB.

The moment indexed by (i,j) equals
(-1)^(i+j) u^i v^j/(i!j!) * partial_u^i partial_v^j I_W.
Derivative insertions are formed with A,B fixed before changing coordinates.
Gauss--Legendre quadrature uses A=exp(r)/u, B=exp(s)/v on [-T,T]^2.
Results are float64 diagnostics without tail or quadrature-error enclosures.
No negative values of W are clipped.
"""

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.special import expit, roots_legendre, spence


def _li2_small_argument(argument):
    """Li2(argument), with a direct series below 1/4 to avoid 1-x loss."""
    argument = np.asarray(argument, dtype=np.float64)
    result = np.empty_like(argument)
    small = argument <= 0.25
    z = argument[small]
    power = z.copy()
    total = z.copy()
    for k in range(2, 25):
        power *= z
        total += power/(k*k)
    result[small] = total
    result[~small] = spence(1-argument[~small])
    return result


def _g(log_one_plus):
    """g(L)=Li2(exp(-L))-zeta2, evaluated without subtracting zeta2."""
    one_minus_exp = -np.expm1(-log_one_plus)
    return log_one_plus*np.log(one_minus_exp)-_li2_small_argument(one_minus_exp)


def moments(u, v, order=4, nodes=240, extent=35):
    """Return a JSON-serializable record with coefficient rows and metadata.

    Every row has degree=[i,j], value=<float>, and i+j<=order. Its value already
    includes the scaled-derivative factorial convention; degree [0,0] is I_W.
    The metadata reports negative W samples and their signed weighted mass;
    these contributions are retained unchanged in every moment.
    """
    u, v, extent = float(u), float(v), float(extent)
    if not (math.isfinite(u) and math.isfinite(v) and u > 0 and v > 0):
        raise ValueError("u and v must be finite positive numbers.")
    if not (math.isfinite(extent) and extent > 0):
        raise ValueError("extent must be finite and positive.")
    if not isinstance(order, int) or order < 0:
        raise ValueError("order must be a nonnegative integer.")
    if not isinstance(nodes, int) or nodes < 2:
        raise ValueError("nodes must be an integer at least two.")
    start = time.monotonic()
    abscissa, weight = roots_legendre(nodes)
    r = extent*abscissa
    quadrature_weight = extent*weight
    log_a = r-math.log(u)
    log_b = r-math.log(v)
    log_one_a = np.logaddexp(0, log_a)[:, None]
    log_one_b = np.logaddexp(0, log_b)[None, :]

    # Exactly W=L_A L_B+g(L_A+L_B)-g(L_A)-g(L_B).
    # This identity avoids cancellation of four O(zeta2) terms when A,B are tiny.
    density_w = (log_one_a*log_one_b+_g(log_one_a+log_one_b)
                 -_g(log_one_a)-_g(log_one_b))

    # Jacobian AB/(A+B+AB)=1/(1+1/A+1/B), evaluated without forming huge A,B.
    log_denominator = np.logaddexp(0, np.logaddexp(-log_a[:, None], -log_b[None, :]))
    jacobian_ratio = np.exp(-log_denominator)
    inverse_affine = expit(-r)
    positive_weight = (quadrature_weight[:, None]*quadrature_weight[None, :]
                       *jacobian_ratio*inverse_affine[:, None]*inverse_affine[None, :])
    weighted_density = positive_weight*density_w

    # uA/(1+uA)=expit(r), and similarly for vB, with no further factorials.
    insertion = expit(r)
    powers = np.vstack([insertion**degree for degree in range(order+1)])
    table = powers@weighted_density@powers.T
    coefficient = {(i, j): float(table[i, j])
                   for i in range(order+1) for j in range(order+1-i)}

    minimum_index = np.unravel_index(np.argmin(density_w), density_w.shape)
    negative = density_w < 0
    metadata = {
        "u": u, "v": v, "order": order, "nodes_per_axis": nodes,
        "extent": extent, "quadrature_box": [-extent, extent],
        "coefficient_count": len(coefficient),
        "coefficient_definition": "(-1)^(i+j) u^i v^j/(i!j!) times partial_u^i partial_v^j I_W",
        "arithmetic": "IEEE binary64; no rigorous error enclosure",
        "numpy_version": np.__version__, "scipy_version": scipy.__version__,
        "W_evaluation": "L_A*L_B+g(L_A+L_B)-g(L_A)-g(L_B), g(L)=Li2(exp(-L))-zeta2",
        "small_dilog_series_terms": 24,
        "small_dilog_series_tail_bound_at_quarter": 0.25**25/(25**2*(1-0.25)),
        "min_W": float(density_w[minimum_index]),
        "min_W_log_coordinate": [float(r[minimum_index[0]]), float(r[minimum_index[1]])],
        "negative_W_node_count": int(np.count_nonzero(negative)),
        "zero_W_node_count": int(np.count_nonzero(density_w == 0)),
        "negative_W_weighted_contribution": float(np.sum(weighted_density[negative])),
        "absolute_weighted_contribution": float(np.sum(np.abs(weighted_density))),
        "clipping_applied": False,
        "limitations": [
            "The omitted log-coordinate tails are not bounded by this routine.",
            "Finite-node quadrature and float64 roundoff errors are not enclosed.",
            "Near-cancelling g differences can produce negative roundoff samples; all are retained.",
        ],
        "seconds": time.monotonic()-start,
    }
    metadata["coefficient"] = [{"degree": [i, j], "value": value}
                               for (i, j), value in sorted(coefficient.items())]
    return metadata


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("u", type=float)
    parser.add_argument("v", type=float)
    parser.add_argument("--order", type=int, default=4)
    parser.add_argument("--nodes", type=int, default=240)
    parser.add_argument("--extent", type=float, default=35)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = moments(args.u, args.v, args.order, args.nodes, args.extent)
    rendered = json.dumps(result, indent=2)+"\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
