"""Exact even weight-four normal form for the weighted product comparison.

Only the definitions preceding product-low.py's calculation are loaded. Its
unchanged identities and ranks are not rerun. No weight-six words are built.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
import types

import sympy as sp

HERE = Path(__file__).resolve().parent
LOW_SOURCE = HERE / "product-low.py"


@lru_cache(None)
def engine():
    source = LOW_SOURCE.read_text()
    prefix, marker, _ = source.partition("\nidentities=[]")
    if not marker:
        raise RuntimeError("The expected definition boundary in product-low.py changed")
    module = types.ModuleType("product_low_definitions")
    module.__file__ = str(LOW_SOURCE)
    exec(compile(prefix, str(LOW_SOURCE), "exec"), module.__dict__)
    return module


@dataclass(frozen=True)
class Monomial:
    factors: tuple[tuple[int, int], ...] = ()
    periods: tuple[int, int, int] = (0, 0, 0)

    @property
    def weight(self):
        return sum(w for w, _ in self.factors) + sum(
            p * w for p, w in zip(self.periods, (2, 3, 5))
        )

    @property
    def name(self):
        parts = [f"G[{w},{n}]" for w, n in self.factors]
        for power, weight in zip(self.periods, (2, 3, 5)):
            parts.extend([f"zeta{weight}"] * power)
        return "*".join(parts) or "1"

    def record(self):
        return {
            "name": self.name,
            "factors": [list(factor) for factor in self.factors],
            "period_powers": list(self.periods),
        }


def monomial(factors=(), periods=(0, 0, 0)):
    return Monomial(tuple(sorted(tuple(factor) for factor in factors)), tuple(periods))


@lru_cache(None)
def monomial_signature(item):
    low = engine()
    vectors = [low.G(w, n) for w, n in item.factors]
    if any(item.periods):
        vectors.append({((), item.periods): Q(1)})
    return low.product(*vectors)


def reduced_generators():
    logs = [(1, n) for n in range(1, 4)]
    dilogs = [(2, n) for n in (2, 4, 6)]
    trilogs = [(3, n) for n in (3, 4, 7, 8, 11, 12)]
    result = [monomial([(4, n)]) for n in range(1, 26)]
    result += [monomial([ell, tri]) for ell in logs for tri in trilogs]
    result += [monomial(pair) for pair in itertools.combinations_with_replacement(dilogs, 2)]
    result += [monomial(pair + (di,))
               for pair in itertools.combinations_with_replacement(logs, 2)
               for di in dilogs]
    result += [monomial(word) for word in itertools.combinations_with_replacement(logs, 4)]
    result += [monomial([di], (1, 0, 0)) for di in dilogs]
    result += [monomial(pair, (1, 0, 0))
               for pair in itertools.combinations_with_replacement(logs, 2)]
    result += [monomial([ell], (0, 1, 0)) for ell in logs]
    result += [monomial((), (2, 0, 0))]
    return result


def direct_generators():
    logs = [(1, n) for n in range(1, 4)]
    twos = [(2, n) for n in range(1, 7)]
    threes = [(3, n) for n in range(1, 13)]
    result = [monomial([(4, n)]) for n in range(1, 26)]
    result += [monomial([ell, tri]) for ell in logs for tri in threes]
    result += [monomial(pair) for pair in itertools.combinations_with_replacement(twos, 2)]
    result += [monomial(pair + (two,))
               for pair in itertools.combinations_with_replacement(logs, 2)
               for two in twos]
    result += [monomial(word) for word in itertools.combinations_with_replacement(logs, 4)]
    result += [monomial([two], (1, 0, 0)) for two in twos]
    result += [monomial(pair, (1, 0, 0))
               for pair in itertools.combinations_with_replacement(logs, 2)]
    result += [monomial([ell], (0, 1, 0)) for ell in logs]
    result += [monomial((), (2, 0, 0))]
    return result


def add_coordinate(target, coefficient, source):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + coefficient * value
        if not target[key]:
            del target[key]


class EvenFourNormalForm:
    def __init__(self):
        low = engine()
        self.basis = []
        self.basis_signature = []
        self.pivot = {}
        for item in reduced_generators():
            signature = monomial_signature(item)
            remainder, coordinate = self.reduce_signature(signature)
            if not remainder:
                continue
            index = len(self.basis)
            leading_key = min(remainder)
            leading = remainder[leading_key]
            row = low.scale(1 / leading, remainder)
            representation = {n: -c / leading for n, c in coordinate.items()}
            representation[index] = 1 / leading
            self.basis.append(item)
            self.basis_signature.append(signature)
            self.pivot[leading_key] = (row, representation)

    def reduce_signature(self, signature):
        low = engine()
        remainder = dict(signature)
        coordinate = {}
        while remainder:
            key = min(remainder)
            if key not in self.pivot:
                break
            row, representation = self.pivot[key]
            leading = remainder[key]
            remainder = low.add((1, remainder), (-leading, row))
            add_coordinate(coordinate, leading, representation)
        return remainder, coordinate

    def normal_form(self, factors=(), periods=(0, 0, 0)):
        item = monomial(factors, periods)
        if item.weight != 4:
            raise ValueError(f"Expected weight four, got {item.weight}")
        remainder, coordinate = self.reduce_signature(monomial_signature(item))
        if remainder:
            raise ValueError("The requested monomial is outside the constructed even span")
        return coordinate


@lru_cache(None)
def normal_form_engine():
    return EvenFourNormalForm()


def normal_form(factors=(), periods=(0, 0, 0)):
    """Return zero-based independent-basis coordinates as exact Fractions."""
    return normal_form_engine().normal_form(factors, periods)


def signature_key_record(key):
    word, periods = key
    return {"word": list(word), "period_powers": list(periods)}


def sparse_record(vector):
    return {str(index): str(coefficient) for index, coefficient in sorted(vector.items())}


def build_result():
    normal = normal_form_engine()
    direct = direct_generators()
    relations = []
    for item in direct:
        relations.append({**item.record(), "coordinate": sparse_record(
            normal.normal_form(item.factors, item.periods))})
    zeta4 = normal.normal_form((), (2, 0, 0))
    relations.append({"name": "zeta4", "coordinate": sparse_record(
        {key: Q(2, 5) * value for key, value in zeta4.items()})})

    keys = sorted(set().union(*(signature.keys() for signature in normal.basis_signature)))
    key_index = {key: index for index, key in enumerate(keys)}
    signatures = [{key_index[key]: value for key, value in signature.items()}
                  for signature in normal.basis_signature]
    pivot_keys = sorted(normal.pivot)
    evaluation = sp.Matrix([[signature.get(key, Q(0))
                            for signature in normal.basis_signature] for key in pivot_keys])
    inverse = evaluation.inv()
    symbol_rank = engine().rank(
        [(item.name, signature) for item, signature in zip(normal.basis, normal.basis_signature)],
        symbol_only=True,
    )["rank"]
    return {
        "source_sha256": hashlib.sha256(engine().SOURCE.read_bytes()).hexdigest(),
        "definition_source_sha256": hashlib.sha256(LOW_SOURCE.read_bytes()).hexdigest(),
        "scope": "Even weight-four algebra generated by supplied even G through weight four and zeta2,zeta3; no weight-six signature constructed.",
        "rank": len(normal.basis), "symbol_rank": symbol_rank,
        "reduced_generator_count": len(reduced_generators()),
        "direct_monomial_count": len(direct), "zeta4_alias_count": 1,
        "basis": [item.record() for item in normal.basis],
        "relation": relations,
        "signature_key": [signature_key_record(key) for key in keys],
        "basis_signature": [sparse_record(signature) for signature in signatures],
        "pivot_signature_key": [signature_key_record(key) for key in pivot_keys],
        "coordinate_from_pivot_signature": [
            {str(column): str(inverse[row, column]) for column in range(inverse.cols)
             if inverse[row, column]} for row in range(inverse.rows)
        ],
        "coordinate_indexing": "All basis and signature indices are zero based. If v is the vector of selected pivot signature coefficients, coordinates = coordinate_from_pivot_signature times v. This reconstruction is injective on the stated generated span; full-signature residuals test membership.",
    }


if __name__ == "__main__":
    result = build_result()
    (HERE / "product-fit-lower.json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"Even weight-four rank {result['rank']}; symbol rank {result['symbol_rank']}; "
          f"{result['direct_monomial_count']} monomial reductions plus zeta4 alias; "
          f"{len(result['signature_key'])} nonzero signature coordinates.")
