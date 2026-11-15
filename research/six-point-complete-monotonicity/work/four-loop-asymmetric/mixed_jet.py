#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Asymmetric H=-E4_uvw jets, reusing the saved five-loop lower-weight basis.

The physical E4 value is absent from the five-loop closure. It is not needed:
every nonconstant E4 coefficient is determined by its exact first coproduct
and basis states through weight seven, all of which survive that closure.
The unused top additive constant is set to zero and no E4 value is reported.
This calculation is numerical, not a rigorous interval certificate.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

from mpmath import mp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
SOURCE_POINT = WORK/"five-loop-asymmetric"/"point.json"
SOURCE_SYSTEM = WORK/"five-loop-asymmetric"/"system.json"
TARGET_SYSTEM = WORK/"four-loop-scan"/"system.json"
JET_ENGINE = WORK/"four-loop-cube"/"mixed_jet.py"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extra-order", type=int, default=3)
    args = parser.parse_args()
    source_point = json.loads(SOURCE_POINT.read_text())
    source_system = json.loads(SOURCE_SYSTEM.read_text())
    target_system = json.loads(TARGET_SYSTEM.read_text())
    cutoff = target_system["offset"][8]
    assert cutoff == 441 and target_system["dimension"][8] == 1
    assert target_system["amplitude"]["4"] == [[cutoff, "1"]]
    assert all(parent < cutoff for matrix in target_system["matrix"].values()
               for _, parent, _ in matrix)
    inverse = {old: new for new, old in enumerate(source_system["original_flat_index"])}
    assert set(range(cutoff)) <= inverse.keys()
    assert len(source_point["basis"]) == len(inverse)
    basis = [source_point["basis"][inverse[i]] for i in range(cutoff)]
    basis.append(["0", "0"])
    source_hash = {
        str(path.relative_to(WORK)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (SOURCE_POINT, SOURCE_SYSTEM, TARGET_SYSTEM, JET_ENGINE,
                     WORK/"four-loop-scan"/"diagonal.py", WORK/"two_loop_scan.py")
    }
    point = {
        "point": source_point["point"], "digits": source_point["digits"],
        "basis": basis,
        "source_point_file": str(SOURCE_POINT),
        "source_basis_count": len(source_point["basis"]),
        "reused_lower_weight_count": cutoff,
        "unused_top_constant": "Set to zero; valid for nonconstant coefficients only; no E4 value claim",
        "source_sha256": source_hash,
    }
    (BASE/"point.json").write_text(json.dumps(point, indent=2)+"\n")
    spec = importlib.util.spec_from_file_location("four_loop_asymmetric_jet_engine", JET_ENGINE)
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    result = engine.evaluate_jets(point, TARGET_SYSTEM, args.extra_order)
    assert result["in_original_target_P"]
    result.update({
        "scope": "Actual four-loop full-support amplitude derivative test at one asymmetric point in P; finite numerical evidence only",
        "source_point_file": str(SOURCE_POINT), "source_sha256": source_hash,
        "reuse": "All441weight-zero-through-seven author-basis values reused; no new transport or boundary-constant evaluation",
        "unused_top_constant": point["unused_top_constant"],
        "physical_coupling": "E4=euvw[4]/16 in the task coupling a",
        "signed_derivative_definition": "H_alpha=(-1)^|alpha| prod(center_i^alpha_i/alpha_i!) partial^alpha(-E4_uvw)",
        "zero_H": [row for row in result["coefficient"] if mp.mpf(row["H"]) == 0],
        "minimum_H": min(result["coefficient"], key=lambda row: mp.mpf(row["H"])),
        "new_coordinate_transport": False,
    })
    (BASE/"mixed-jet.json").write_text(json.dumps(result, indent=2)+"\n")
    summary = {key: value for key, value in result.items()
               if key not in ("coefficient", "source_sha256", "negative_H", "zero_H")}
    summary.update({"negative_H_count": len(result["negative_H"]),
                    "zero_H_count": len(result["zero_H"])})
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
