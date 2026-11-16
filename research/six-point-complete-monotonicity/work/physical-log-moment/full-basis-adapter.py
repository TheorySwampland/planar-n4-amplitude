"""Compressed import of the complete odd weight-six physical hexagon space.

Only signatures of weight at most five are expanded. Weight-six functions and
products are represented by their first coproduct and zero odd boundary value.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
LETTERS = ["u", "v", "w", "1-u", "1-v", "1-w", "yu", "yv", "yw"]


def load_module(name, filename):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def add_scaled(target, source, scalar):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + scalar * value
        if not target[key]:
            del target[key]


class Reducer:
    def __init__(self):
        self.pivots = {}

    def remove(self, original):
        vector, coordinates = dict(original), {}
        while vector:
            key = min(vector)
            if key not in self.pivots:
                break
            pivot, row = self.pivots[key]
            scalar = vector[key]
            add_scaled(vector, pivot, -scalar)
            add_scaled(coordinates, row, scalar)
        return vector, coordinates

    def insert(self, remainder, coordinates, index):
        key = min(remainder)
        lead = remainder[key]
        row = {index: 1 / lead}
        add_scaled(row, coordinates, -1 / lead)
        self.pivots[key] = {k: v / lead for k, v in remainder.items()}, row


class Closure:
    def __init__(self, old):
        self.basis = [dict(row) for row in old["basis"]]
        self.matrix = [defaultdict(dict) for _ in LETTERS]
        for letter, entries in old["matrix"].items():
            for high, low, value in entries:
                self.matrix[LETTERS.index(letter)][high][low] = Q(value)
        self.boundary = {}
        for row in old["boundary"]:
            index = old["offset"][row["weight"]] + row["index"] - 1
            self.boundary[index] = {tuple(p): Q(v) for p, v in row["period_terms"]}
        self.reducers = {weight: Reducer() for weight in range(7)}
        for row in self.basis:
            index, weight = row["global_index"], row["weight"]
            feature = self.features(index)
            remainder, coordinates = self.reducers[weight].remove(feature)
            if not remainder:
                raise ValueError(("Saved independent basis has become dependent", index))
            self.reducers[weight].insert(remainder, coordinates, index)
        self.new_indices = []

    def features(self, index):
        out = {(-1,) + p: v for p, v in self.boundary[index].items()}
        for letter in range(9):
            out.update({(letter, low, 0, 0): value
                        for low, value in self.matrix[letter].get(index, {}).items()})
        return out

    def intern(self, feature, weight, name):
        feature = {k: v for k, v in feature.items() if v}
        remainder, coordinates = self.reducers[weight].remove(feature)
        if not remainder:
            return coordinates
        index = len(self.basis)
        self.reducers[weight].insert(remainder, coordinates, index)
        self.basis.append({"global_index": index, "weight": weight, "expression": name})
        boundary = {}
        for key, value in feature.items():
            if key[0] == -1:
                boundary[key[1:]] = value
            else:
                self.matrix[key[0]][index][key[1]] = value
        self.boundary[index] = boundary
        self.new_indices.append(index)
        return {index: Q(1)}

    def signature(self, signature, weight, name):
        return self._signature(tuple(sorted(signature.items())), weight, name)

    @lru_cache(None)
    def _signature(self, packed, weight, name):
        children = [dict() for _ in LETTERS]
        feature = {}
        for (word, period), value in packed:
            if not word:
                feature[(-1,) + period] = value
            else:
                children[LETTERS.index(word[0])][(word[1:], period)] = value
        for letter, child in enumerate(children):
            if child:
                normal = self.signature(child, weight - 1, name + "^" + LETTERS[letter])
                feature.update({(letter, low, 0, 0): value for low, value in normal.items()})
        return self.intern(feature, weight, name)

    def entries(self, entries, weight, name):
        feature = {}
        for letter, signature in entries.items():
            normal = self.signature(signature, weight - 1, name + "^" + letter)
            feature.update({(LETTERS.index(letter), low, 0, 0): value for low, value in normal.items()})
        return self.intern(feature, weight, name)

    @lru_cache(None)
    def descend(self, index, word):
        if not word:
            return {index: Q(1)}
        out = {}
        for low, value in self.matrix[word[0]].get(index, {}).items():
            add_scaled(out, self.descend(low, word[1:]), value)
        return out

    def vector_descend(self, vector, word):
        out = {}
        for index, value in vector.items():
            add_scaled(out, self.descend(index, word), value)
        return out


def main():
    started = time.monotonic()
    norm = load_module("full_basis_normalization", "full-basis-normalization.py")
    odd = load_module("full_basis_odd", "full-basis-odd.py")
    even = load_module("full_basis_even", "full-basis-even.py")
    source = json.loads((HERE / "full-basis-a.json").read_text())
    old = json.loads((HERE / "product-fit-system.json").read_text())
    closure = Closure(old)
    variables = {letter: i for i, letter in enumerate(("u", "v", "w"))}
    one = norm.Function({((), (0, 0, 0)): Q(1)})

    @lru_cache(None)
    def atom(index):
        item = source["atom"][index]
        if item["kind"] == "HPL":
            return norm.hword(tuple(item["word"]), variables[item["variable"]])
        if item["kind"] == "zeta":
            n = item["index"]
            if n == 2:
                return norm.z2
            if n == 3:
                return norm.z3
            if n == 4:
                return norm.z4
            if n == 5:
                return norm.Function({((), (0, 0, 1)): Q(1)})
            raise ValueError(item)
        args = tuple(variables[x] for x in item["arguments"])
        head = item["head"]
        if head == "F1":
            return norm.F1(args[0])
        if head == "Phi6":
            return norm.phi
        if head == "Omega2":
            return norm.omega(*args)
        if head == "H1":
            return norm.H1(*args)
        if head == "J1":
            return norm.J1(*args)
        if head == "G":
            return odd.G_app()
        if head == "K1":
            return odd.K1(*args)
        if head == "M1":
            return even.M1(*args)
        if head == "Qep":
            entries = dict(even.Qep_entries(*args))
            variable = norm.variables[args[1]]
            entries[variable] += Q(9, 16) * norm.z4
            entries["1-" + variable] -= Q(9, 16) * norm.z4
            return norm.coproduct_function(entries)
        if head == "Nt":
            return even.N()
        if head == "Ot":
            return even.O()
        raise ValueError(item)

    @lru_cache(None)
    def monomial(factors):
        value = one
        for index, exponent in factors:
            value *= atom(index)**exponent
        return value.signature

    def polynomial(terms):
        result = {}
        for term in terms:
            add_scaled(result, monomial(tuple(tuple(x) for x in term["factor"])), Q(term["coefficient"]))
        return result

    generators = []
    for position, function in enumerate(source["function"]):
        entries = {letter: polynomial(terms) for letter, terms in function["coproduct"].items()}
        vector = closure.entries(entries, 6, function["id"])
        generators.append({"id": function["id"], "coordinates": vector, "kind": "irreducible"})
        if position % 6 == 0 or position == 32:
            print("A import", position + 1, "basis", len(closure.basis),
                  "seconds", round(time.monotonic() - started, 3), flush=True)

    def cofunction(signature, letter):
        return {(word[1:], periods): value for (word, periods), value in signature.items()
                if word and word[0] == letter}

    def top_product(name, left, right):
        entries = {}
        for letter in LETTERS:
            result = norm.old.add(
                (1, norm.old.multiply(cofunction(left, letter), right)),
                (1, norm.old.multiply(left, cofunction(right, letter))))
            if result:
                entries[letter] = result
        coordinates = closure.entries(entries, 6, name)
        generators.append({"id": name, "coordinates": coordinates, "kind": "product"})

    odd5 = [("G_app", odd.G_app())]
    for a in range(3):
        args = (a, (a + 1) % 3, (a + 2) % 3)
        odd5.extend([(f"H1_{a}", norm.H1(*args)), (f"J1_{a}", norm.J1(*args)),
                     (f"K1_{a}", odd.K1(*args))])
    for a in range(3):
        for name, function in odd5:
            top_product(f"ell{a + 1}*{name}", norm.old.logs[a], function.signature)
    even2 = [(f"G[2,{n}]", norm.old.G(2, n)) for n in (2, 4, 6)]
    even2 += norm.old.power_products(2) + [("Z[2]", norm.old.Z2)]
    for a in range(3):
        for name, signature in even2:
            top_product(f"({name})*F1_{a}", signature, norm.F1(a).signature)
    even3 = [(f"G[3,{n}]", norm.old.G(3, n)) for n in (3, 4, 7, 8, 11, 12)]
    even3 += [(f"ell{a+1}*G[2,{2*b+2}]", norm.old.product(norm.old.logs[a], norm.old.D[b]))
              for a in range(3) for b in range(3)]
    even3 += norm.old.power_products(3)
    even3 += [(f"Z[2]*ell{a+1}", norm.old.product(norm.old.Z2, norm.old.logs[a])) for a in range(3)]
    even3 += [("Z[3]", norm.old.Z3)]
    for name, signature in even3:
        top_product(f"({name})*Phi", signature, norm.phi.signature)
    assert len(generators) == 122
    print("All 122 columns imported; compressed dimensions",
          {w: sum(b["weight"] == w for b in closure.basis) for w in range(7)},
          "seconds", round(time.monotonic() - started, 3), flush=True)

    integrability = []
    for function in generators[:33]:
        nonzero = []
        for n, relation in enumerate(source["integrability"]["equation"]):
            residual = {}
            for coefficient, first, second in relation["term"]:
                word = (LETTERS.index(first), LETTERS.index(second))
                add_scaled(residual, closure.vector_descend(function["coordinates"], word), Q(coefficient))
            if residual:
                nonzero.append({"relation": n, "residual": [[i, str(v)] for i, v in residual.items()]})
        integrability.append({"id": function["id"], "nonzero": nonzero})
    if any(item["nonzero"] for item in integrability):
        (HERE / "full-basis-adapter-failure.json").write_text(json.dumps(integrability, indent=2) + "\n")
        raise ValueError("New source adapter fails exact integrability; no differential fit was run")

    # Verify that the 122 displayed directions span the already-present top space.
    full_top = Reducer()
    for n, generator in enumerate(generators):
        residual, coordinates = full_top.remove(generator["coordinates"])
        if residual:
            full_top.insert(residual, coordinates, n)
    old_missing = []
    for generator in old["generator"]:
        vector = {i: Q(v) for i, v in generator["coordinates"]}
        residual, coordinates = full_top.remove(vector)
        if residual:
            old_missing.append(generator["id"])

    out = {
        "scope": "Complete source odd weight-six space including all lower products; no weight-six words expanded.",
        "dimension": {str(w): sum(b["weight"] == w for b in closure.basis) for w in range(7)},
        "basis": closure.basis,
        "matrix": {letter: [[high, low, str(value)] for high, row in sorted(closure.matrix[n].items())
                             for low, value in sorted(row.items())] for n, letter in enumerate(LETTERS)},
        "boundary": [{"global_index": i, "period_terms": [[list(p), str(v)] for p, v in sorted(b.items())]}
                     for i, b in sorted(closure.boundary.items())],
        "generator": [{**item, "coordinates": [[i, str(v)] for i, v in sorted(item["coordinates"].items())]}
                      for item in generators],
        "new_basis_index": closure.new_indices,
        "top_rank": len(full_top.pivots), "old_top_missing": old_missing,
        "integrability": integrability,
        "source_alias": {"Nt": "appendix N", "Ot": "appendix O",
                         "validation": "All 26 exact integrability relations on all 33 imported A functions"},
        "period_correction": {"function": "Qep(u,v,w)", "v": "9*zeta4/16",
                              "1-v": "-9*zeta4/16", "boundary_111": "0",
                              "certificate": "full-basis-period.json"},
        "input_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                         ("product-fit-system.json", "full-basis-a.json", "full-basis-normalization.py",
                          "full-basis-odd.py", "full-basis-even.py")},
        "elapsed_seconds": time.monotonic() - started,
    }
    (HERE / "full-basis-system.json").write_text(json.dumps(out, indent=2) + "\n")
    print("ADAPTER READY", {key: out[key] for key in ("dimension", "top_rank", "old_top_missing", "elapsed_seconds")}, flush=True)


if __name__ == "__main__":
    main()
