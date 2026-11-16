# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""The two arbitrary quartic CDD variations have no weight-five pinch."""

from pathlib import Path
import json
import sympy as s

z = s.symbols("z")
records = []
for numerator in (z**7, z**5):
    form = numerator/(1+z**2)**5
    residues = [s.residue(form, z, pole) for pole in (s.I, -s.I)]
    assert residues == [0, 0]
    records.append({"rational_form": str(form), "residue_at_plus_i": 0,
                    "residue_at_minus_i": 0})
output = {
    "scope": "Zeroth-moment maximal-length contact for arbitrary homogeneous quartic thermal CDD variations",
    "local_variation": [
        "4/d*(1/a^2-1/b^2)^2=-64 epsilon^2 r^2/d^5",
        "4/d*(1/a-1/b)^4=64 epsilon^4/d^5",
    ],
    "definitions": "a=r-i epsilon, b=r+i epsilon, d=r^2+epsilon^2",
    "finite_fourier_power": 5,
    "residue_certificate": records,
    "endpoint": "Zero by reversal and U/B exchange at odd word length five",
    "qualification": "Shorter period-weighted terms are not determined.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n")
print({"quartic_basis_contacts": [0, 0]})
