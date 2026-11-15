#!/usr/bin/env -S uv run --script
"""Exact endpoint tests for two newly derived physical-moment lower bounds.

The rational pi bounds are the already established Machin bounds in
amplitude-kernel/effective-scope.py; no coefficient is recalculated here.
"""

import json
from fractions import Fraction as Q
from pathlib import Path

pi_lower = Q(314159, 100000)
pi_upper = Q(3927, 1250)

# Both polynomials are increasing for pi>=3. Substitute the appropriate
# endpoint into their whole polynomial, rather than bounding zeta factors
# independently and losing their shared dependence on pi.
geometric_lower = (Q(63, 90)*pi_lower**4-Q(25, 6)*pi_lower**2-27)/32
elementary_upper = (Q(63, 90)*pi_upper**4-Q(52, 6)*pi_upper**2+12)/32
assert geometric_lower > Q(1, 1000)
assert elementary_upper < -Q(1, 10)
record = {
    "scope": "Lower-bound formulas at 000; this does not assert a negative actual coefficient",
    "pi_bound_source": "../amplitude-kernel/effective-scope.py, previously proved Machin bounds",
    "elementary_moment_bound_expression": "(63*zeta4-52*zeta2+12)/32",
    "elementary_bound_certified_upper": str(elementary_upper),
    "two_term_geometric_bound_expression": "(63*zeta4-25*zeta2-27)/32",
    "geometric_bound_certified_lower": str(geometric_lower),
    "geometric_bound_lower_exceeds": "1/1000"
}
Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2))
