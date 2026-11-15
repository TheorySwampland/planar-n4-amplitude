#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""One-time, audited repair of the initial exponent-parser boundary error.

Only weight-eight constants were affected, so the correction is a constant
shift of the top projected amplitude. Every positive-degree jet is retained.
"""

import json
import runpy
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
mp.dps = 160
point_path = BASE/"diagonal-point.json"
jet_path = BASE/"mixed-jet.json"
point = json.loads(point_path.read_text())
if "boundary_parser_correction" in point:
    raise SystemExit("This run record already carries the boundary-parser correction.")
old_system = json.loads((BASE/"system.json").read_text())
raw = json.loads((BASE/"system-exact.json").read_text())
affected = [{"flat_index": i, "weight": row["weight"], "index": row["index"]}
            for i, row in enumerate(raw["boundary"]) if "*^" in row["numeric_without_z53"]]
assert affected and all(row["weight"] == 8 for row in affected)
three_loop = json.loads((BASE.parent/"three-loop-scan"/"system.json").read_text())
three_loop_affected = [i for i, row in enumerate(three_loop["boundary"]) if "*^" in row["numeric"]]
assert not three_loop_affected

runpy.run_path(str(BASE/"prepare_boundary.py"), run_name="__main__")
new_system = json.loads((BASE/"system.json").read_text())
top = new_system["offset"][8]
assert old_system["matrix"] == new_system["matrix"]
assert all(old_system["boundary"][i]["numeric"] == new_system["boundary"][i]["numeric"]
           for i in range(top))
assert all(j < top for matrix in new_system["matrix"].values() for i, j, c in matrix)
old_boundary = mp.mpf(old_system["boundary"][top]["numeric"])
new_boundary = mp.mpf(new_system["boundary"][top]["numeric"])
shift = new_boundary-old_boundary
z53 = mp.mpf(json.loads((BASE/"mzv53.json").read_text())["value"])
closed_form = (-mp.mpf(5477)*mp.zeta(2)**4/350
               -mp.mpf(3)*mp.zeta(2)*mp.zeta(3)**2/2
               -mp.mpf(5)*mp.zeta(3)*mp.zeta(5)/2+mp.mpf(3)*z53/2)
assert abs(new_boundary-closed_form) < mp.mpf("1e-150")

old_value = mp.mpf(point["amplitude"]["4"][0])
new_value = old_value+shift
point["amplitude"]["4"][0] = mp.nstr(new_value, point["digits"])
point["basis"][top][0] = mp.nstr(mp.mpf(point["basis"][top][0])+shift, point["digits"])
point["boundary_parser_correction"] = "boundary-correction.json; top-state real constant only"
point_path.write_text(json.dumps(point, indent=2)+"\n")

jet = json.loads(jet_path.read_text())
zero = next(row for row in jet["coefficient"] if row["degree"] == [0, 0, 0])
zero["E4"] = mp.nstr(new_value, 45)
jet["negative_E4"] = [row for row in jet["coefficient"] if mp.mpf(row["E4"]) < 0]
jet["boundary_parser_correction"] = "boundary-correction.json; degree-zero real coefficient only"
jet_path.write_text(json.dumps(jet, indent=2)+"\n")

audit = {
    "cause": "Splitting at the Mathematica precision backtick discarded the following *^ exponent",
    "affected_source_rows": affected,
    "three_loop_affected_rows": three_loop_affected,
    "lower_weight_boundary_unchanged": True,
    "differential_matrix_unchanged": True,
    "top_state_has_no_outgoing_dependency": True,
    "old_E4_boundary": mp.nstr(old_boundary, 100),
    "correct_E4_boundary": mp.nstr(new_boundary, 100),
    "exact_E4_boundary": "-5477*zeta(2)^4/350-3*zeta(2)*zeta(3)^2/2-5*zeta(3)*zeta(5)/2+3*zeta(5,3)/2",
    "constant_shift": mp.nstr(shift, 100),
    "old_E4_point_value": mp.nstr(old_value, 90),
    "correct_E4_point_value": mp.nstr(new_value, 90),
    "positive_degree_jet_coefficients_preserved": len(jet["coefficient"])-1,
    "negative_E4_count_after_correction": len(jet["negative_E4"])
}
(BASE/"boundary-correction.json").write_text(json.dumps(audit, indent=2)+"\n")
print(json.dumps({k: v for k, v in audit.items() if k != "affected_source_rows"}, indent=2))
