"""Exact constant correction forced by all imported A6 integrability equations."""

from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    source = json.loads((HERE / "full-basis-a.json").read_text())
    failure = json.loads((HERE / "full-basis-adapter-failure.json").read_text())
    old = json.loads((HERE / "product-fit-system.json").read_text())
    boundary = {old["offset"][row["weight"]] + row["index"] - 1:
                {tuple(p): Q(v) for p, v in row["period_terms"]} for row in old["boundary"]}
    matrix = {}
    for letter, entries in old["matrix"].items():
        for high, low, value in entries:
            matrix.setdefault(high, []).append((letter, low, Q(value)))
    equations, required = [], set()
    for function, failed in zip(source["function"], failure):
        assert function["id"] == failed["id"]
        residual = {item["relation"]: item["residual"] for item in failed["nonzero"]}
        qep = defaultdict(list)
        for letter, terms in function["coproduct"].items():
            for term in terms:
                if len(term["factor"]) != 1 or term["factor"][0][1] != 1:
                    continue
                atom = source["atom"][term["factor"][0][0]]
                if atom.get("head") == "Qep":
                    qep[letter].append((Q(term["coefficient"]), atom["arguments"][1]))
        for number, relation in enumerate(source["integrability"]["equation"]):
            derivative, period = defaultdict(Q), defaultdict(Q)
            for index, value in residual.get(number, []):
                for letter, low, entry in matrix.get(index, []):
                    derivative[letter, low] += Q(value) * entry
                for power, entry in boundary[index].items():
                    period[power] += Q(value) * entry
            assert not any(derivative.values())
            assert all(not value or power == (2, 0, 0) for power, value in period.items())
            constant = period[(2, 0, 0)] * Q(5, 2)
            coefficient = sum(Q(value) * q * ((last == variable) - (last == "1-" + variable))
                              for value, first, last in relation["term"] for q, variable in qep[first])
            if coefficient:
                required.add(-constant / coefficient)
            else:
                assert constant == 0
            assert constant + Q(9, 16) * coefficient == 0
            equations.append({"function": function["id"], "relation": number,
                              "residual_over_zeta4": str(constant), "correction_coefficient": str(coefficient)})
    assert required == {Q(9, 16)}
    result = {
        "literal_source_entry_at_111": {"Qep^v": "-9*zeta4/16", "Qep^(1-v)": "9*zeta4/16"},
        "unique_correction": {"Qep^v": "9*zeta4/16", "Qep^(1-v)": "-9*zeta4/16"},
        "corrected_entries_at_111": ["0", "0"],
        "equation_count": len(equations), "coefficient_rank": 1, "augmented_rank": 1,
        "all_uncorrected_residuals_are_constants": True, "all_corrected_residuals": 0,
        "equation": equations,
        "input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                         ("full-basis-a.json", "full-basis-adapter-failure.json", "product-fit-system.json",
                          "source/1308.2276v2/R63.tex")},
        "scope": "Correction to the printed lower coaction, inferred from exact integrability and regularity; primary bytes unchanged.",
    }
    (HERE / "full-basis-period.json").write_text(json.dumps(result, indent=2) + "\n")
    print("Unique correction 9/16; all", len(equations), "equations vanish exactly", flush=True)


if __name__ == "__main__":
    main()
