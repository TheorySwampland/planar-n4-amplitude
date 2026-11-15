# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Actual NMHV source in the h**3 and h**4 spurious-pole charts."""

from collections import defaultdict
from fractions import Fraction
import importlib.util
import json
from pathlib import Path

import sympy as sp


directory = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("regional", directory/"qbar-nmhv-regional-symbol.py")
regional = importlib.util.module_from_spec(spec)
spec.loader.exec_module(regional)
u, v, tt, h = regional.u, regional.v, regional.tt, regional.h
eps, tau = sp.symbols("eps tau")


def leading(expression):
    if expression == 0:
        return {"power": None, "coefficient": "0"}
    # Preserve the already factored rational prefactor. A full multivariate
    # cancellation after the nested substitution is much more expensive than
    # taking the valuation of each factor separately.
    if expression.is_Mul:
        pieces = [leading(factor) for factor in expression.args]
        if any(piece["power"] is None for piece in pieces):
            return {"power": None, "coefficient": "0"}
        return {"power": sum(piece["power"] for piece in pieces),
                "coefficient": str(sp.factor(sp.prod(sp.sympify(piece["coefficient"]) for piece in pieces)))}
    if expression.is_Pow and expression.exp.is_Integer:
        piece = leading(expression.base)
        return {"power": int(expression.exp)*piece["power"],
                "coefficient": str(sp.factor(sp.sympify(piece["coefficient"])**expression.exp))}
    if not expression.has(h):
        return {"power": 0, "coefficient": str(sp.factor(expression))}
    polynomial = sp.Poly(expression, h)
    for (power,), coefficient in reversed(polynomial.terms()):
        coefficient = sp.factor(coefficient)
        if coefficient:
            return {"power": power, "coefficient": str(coefficient)}
    return {"power": None, "coefficient": "0"}


def decoded(record, basis):
    return {tuple(basis[index] for index in word): Fraction(coefficient, record["common_denominator"])
            for word, coefficient in record["word"]}


def main():
    raw = json.loads((directory/"qbar-source-symbol.json").read_text())
    source = {name: {tuple(row["word"]): Fraction(row["coefficient"].replace(" ", ""))
                     for row in rows} for name, rows in raw.items()}
    cycle = {row["original_index"]: {term["index"]: Fraction(term["exponent"].replace(" ", ""))
                                     for term in row["image"]}
             for row in json.loads((directory/"qbar-cyclic-alphabet.json").read_text())}
    raw = json.loads((directory/"qbar-endpoint-exact.json").read_text())
    data = {key: [sp.sympify(value.replace("^", "**")) for value in values]
            for key, values in raw.items()}
    even = [sp.factor(eps**2*(a-b)) for a, b in zip(data["ordinary"], data["boundary"])]
    odd = [sp.factor(eps**2*(a+b)) for a, b in zip(data["ordinary"], data["boundary"])]
    triangle = [eps**2*data["triangle_trace"][0]/(1-u), eps**2*data["triangle_trace"][1]/(u+v)]
    kernel = {**{f"even{i+1}": item for i, item in enumerate(even)},
              **{f"odd{i+1}": item for i, item in enumerate(odd[:3])},
              **{f"triangle{i+1}": item for i, item in enumerate(triangle)}}
    s, w = 1-u, 1-u-v
    paths = {3: h/s+h**2*w/s**2+h**3*tt,
             4: h/s+h**2*w/s**2+h**3*w*(1-v)/s**3+h**4*tt}
    output = {"scope": "Complete leading maximal-symbol coefficient at the new h^3 and h^4 spurious refinements",
              "region": {}}
    outer = json.loads((directory/"qbar-nmhv-regional-symbol.json").read_text())["region"]["positive_spurious_pole"]
    for depth, path in paths.items():
        alphabet = directory/f"qbar-nmhv-spurious-depth{depth}-alphabet.json"
        if not alphabet.exists():
            print(f"depth{depth}: alphabet not yet present", flush=True)
            continue
        rows = json.loads(alphabet.read_text())
        images = {}
        for row in rows:
            expression = sp.sympify(row["leading_factor"].replace("^", "**"), locals={"u": u, "v": v, "tt": tt})
            image = defaultdict(Fraction, regional.factor_image(expression))
            image[h] += Fraction(str(row["epsilon_power"]))
            images[row["original_index"]] = {key: value for key, value in image.items() if value}
        basis = sorted(set().union(*(row.keys() for row in images.values())), key=str)
        basis_index = {letter: index for index, letter in enumerate(basis)}
        images = {index: {basis_index[letter]: exponent for letter, exponent in row.items()}
                  for index, row in images.items()}
        cyclic_images = {power: regional.compose(images, cycle, power) for power in (0, 3)}
        components = {}
        component_data = {}
        for name, source_name, power in (("even1", "even", 0), ("odd1", "odd1", 0),
                                         ("even4", "even", 3), ("triangle1", "triangle", 0)):
            tensor, stages = regional.substitute(source[source_name], cyclic_images[power])
            components[name] = tensor
            component_data[name] = regional.encoded(tensor, basis, stages)
            print(depth, name, len(tensor), flush=True)
        combination = regional.linear_combination(components, {"even1": 1, "odd1": 1, "even4": -1, "triangle1": -1})
        measures = {name: leading(item.subs({eps: h, tau: path})*h**depth) for name, item in kernel.items()}
        active = {name: item for name, item in measures.items() if item["power"] == 0}
        assert set(active) == {"even1", "odd1", "even4", "triangle1"}
        k = sp.sympify(active["even1"]["coefficient"])
        assert all(sp.cancel(sp.sympify(active[name]["coefficient"])-sign*k) == 0
                   for name, sign in (("odd1", 1), ("even4", -1), ("triangle1", -1)))
        pole_center = w*(1-v)/s**3 if depth == 3 else w*(1-3*v+v**2-u**2)/s**4
        assert sp.cancel(k-1/(s*w*(tt-pole_center))) == 0
        outer_equality = {
            name: decoded(record, list(map(str, basis))) == decoded(outer["component"][name], outer["basis"])
            for name, record in component_data.items()
        }
        output["region"][f"depth{depth}"] = {
            "path": str(path), "basis": list(map(str, basis)), "component": component_data,
            "measure": measures, "leading_source_combination": "even1+odd1-even4-triangle1",
            "combination": regional.encoded(combination, basis), "leading_source_zero": not combination,
            "component_symbol_identical_to_depth2": outer_equality,
            "pole_center": str(pole_center), "common_kernel": str(1/(s*w*(tt-pole_center))),
        }
        print(depth, "required source words", len(combination), "common kernel", k, flush=True)
        (directory/"qbar-nmhv-spurious-deep.json").write_text(json.dumps(output, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    main()
