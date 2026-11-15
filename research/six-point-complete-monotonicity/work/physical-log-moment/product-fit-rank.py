"""Exact product-space rank by compressed coproduct and boundary recursion.

No complete symbol words are constructed. Lower normal forms are computed only
for the finite derivative closure of the requested eighty generators.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import re
import time

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'four-loop-scan/system-exact.json'
SPACE = HERE / 'product-space.json'
started = time.monotonic()
data = json.loads(SOURCE.read_text())
space = json.loads(SPACE.read_text())
z2, z3, z5 = sp.symbols('z2 z3 z5')
periods = (z2, z3, z5)
letters = list(data['matrix'])
incoming = defaultdict(list)
weights = {}
for weight, offset in enumerate(data['offset']):
    count = data['count'][weight] if 'count' in data else 0
    if not count:
        end = data['offset'][weight + 1] if weight + 1 < len(data['offset']) else len(data['boundary'])
        count = end - offset
    for index in range(offset, offset + count):
        weights[index] = weight
for letter, rows in data['matrix'].items():
    for target, parent, coefficient in rows:
        incoming[target].append((letters.index(letter), parent, Q(coefficient)))


def clean(vector):
    return {key: value for key, value in vector.items() if value}


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + coefficient * value
        if not target[key]:
            del target[key]


def mono(factors=(), powers=(0, 0, 0)):
    return tuple(sorted(index for index in factors if index)), powers


def parse_factor(factor):
    match = re.fullmatch(r'G\[(\d+),(\d+)\]', factor)
    if match:
        weight, index = map(int, match.groups())
        return data['offset'][weight] + index - 1, None
    match = re.fullmatch(r'Z\[(2|3|5)\]', factor)
    if match:
        return None, (2, 3, 5).index(int(match.group(1)))
    raise ValueError(factor)


def parse_product(factors):
    indices = []
    powers = [0, 0, 0]
    for factor in factors:
        index, period = parse_factor(factor)
        if index is not None:
            indices.append(index)
        else:
            powers[period] += 1
    return mono(indices, tuple(powers))


def weight_of(monomial):
    factors, powers = monomial
    return sum(weights[index] for index in factors) + sum(a * b for a, b in zip(powers, (2, 3, 5)))


@lru_cache(None)
def derivative(monomial):
    factors, powers = monomial
    out = defaultdict(Q)
    for position, index in enumerate(factors):
        other = factors[:position] + factors[position + 1:]
        for letter, parent, coefficient in incoming[index]:
            out[letter, mono(other + (parent,), powers)] += coefficient
    return clean(out)


@lru_cache(None)
def boundary_factor(index):
    raw = re.sub(r'Z\[(\d+)\]', r'z\1', data['boundary'][index]['exact'])
    expression = sp.sympify(raw).subs({sp.Symbol('z4'): sp.Rational(2, 5) * z2**2,
                                     sp.Symbol('z6'): sp.Rational(8, 35) * z2**3})
    return {power: Q(value) for power, value in sp.Poly(expression, *periods).terms() if value}


@lru_cache(None)
def boundary(monomial):
    factors, powers = monomial
    out = {powers: Q(1)}
    for index in factors:
        next_out = defaultdict(Q)
        for left, lc in out.items():
            for right, rc in boundary_factor(index).items():
                next_out[tuple(a + b for a, b in zip(left, right))] += lc * rc
        out = clean(next_out)
    return out


products = [(entry['id'], parse_product(entry['factors'])) for entry in space['product']]
supplied = [(name, parse_product([name])) for name in space['additional_supplied_weight6']]
top = products + supplied
closure = defaultdict(set)
pending = [monomial for _, monomial in top]
while pending:
    monomial = pending.pop()
    weight = weight_of(monomial)
    if monomial in closure[weight]:
        continue
    closure[weight].add(monomial)
    pending.extend(child for _, child in derivative(monomial))
print('CLOSURE', {weight: len(closure[weight]) for weight in sorted(closure)}, flush=True)


class Reducer:
    """Incremental exact row reduction, with coordinates in independent rows."""

    def __init__(self):
        self.pivots = {}
        self.names = []
        self.relations = []

    def insert(self, name, original):
        vector = dict(original)
        coordinates = {}
        while vector:
            key = min(vector)
            if key not in self.pivots:
                coefficient = vector[key]
                vector = {k: v / coefficient for k, v in vector.items()}
                # Pivot = (new original row - previously removed rows)/coefficient.
                row = {len(self.names): 1 / coefficient}
                add_scaled(row, coordinates, -1 / coefficient)
                self.pivots[key] = vector, row
                self.names.append(name)
                return {len(self.names) - 1: Q(1)}
            pivot, row = self.pivots[key]
            coefficient = vector[key]
            add_scaled(vector, pivot, -coefficient)
            add_scaled(coordinates, row, coefficient)
        self.relations.append((name, coordinates))
        return coordinates


normal = {}
grade_data = []
basis_monomials = {}
for weight in sorted(closure):
    reducer = Reducer()
    ordered = [monomial for _, monomial in top] if weight == 6 else sorted(closure[weight])
    for position, monomial in enumerate(ordered):
        vector = {(-1,) + powers: value for powers, value in boundary(monomial).items()}
        for (letter, child), coefficient in derivative(monomial).items():
            add_scaled(vector, {(letter, coordinate): value for coordinate, value in normal[child].items()}, coefficient)
        name = top[position][0] if weight == 6 else position
        normal[monomial] = reducer.insert(name, vector)
    grade_data.append({'weight': weight, 'monomial_count': len(closure[weight]),
                       'rank': len(reducer.names), 'seconds_total': time.monotonic() - started})
    basis_monomials[weight] = ([dict(top)[name] for name in reducer.names] if weight == 6
                              else [ordered[index] for index in reducer.names])
    print('GRADE', grade_data[-1], flush=True)
    if weight == 6:
        top_reducer = reducer

primitive = json.loads((HERE.parent / 'joint-mellin/cubic-primitive.json').read_text())['functional']
primitive_values = {name: '0' for name, _ in products}
primitive_values.update({name: str(primitive[index]) for index, (name, _) in enumerate(supplied)})
relations = []
for name, coordinates in top_reducer.relations:
    relation = {name: Q(1)}
    for index, coefficient in coordinates.items():
        relation[top_reducer.names[index]] = -coefficient
    relations.append({key: str(value) for key, value in relation.items() if value})
    assert sum(Q(primitive_values[key]) * value for key, value in relation.items()) == 0
product_rank = sum(name.startswith('P') for name in top_reducer.names)
symbol_normal = {}
for weight in sorted(closure):
    symbol_reducer = Reducer()
    ordered = [monomial for _, monomial in top] if weight == 6 else sorted(closure[weight])
    for position, monomial in enumerate(ordered):
        vector = {(-1, 0, 0, 0): value for powers, value in boundary(monomial).items()
                  if powers == (0, 0, 0)}
        for (letter, child), coefficient in derivative(monomial).items():
            add_scaled(vector, {(letter, coordinate): value for coordinate, value in symbol_normal[child].items()}, coefficient)
        name = top[position][0] if weight == 6 else position
        symbol_normal[monomial] = symbol_reducer.insert(name, vector)
symbol_relations = []
for name, coordinates in symbol_reducer.relations:
    relation = {name: Q(1)}
    for index, coefficient in coordinates.items():
        relation[symbol_reducer.names[index]] = -coefficient
    symbol_relations.append({key: str(value) for key, value in relation.items() if value})
result = {
    'method': 'Recursive nine-letter coproduct plus boundary-period monomials; compressed exact lower normal forms; no full word expansion',
    'source_sha256': {'system-exact.json': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                      'product-space.json': hashlib.sha256(SPACE.read_bytes()).hexdigest()},
    'grade': grade_data,
    'combined_count': len(top), 'combined_rank': len(top_reducer.names),
    'product_count': len(products), 'product_rank': product_rank,
    'supplied_count': len(supplied), 'supplied_rank': len(supplied),
    'intersection_dimension': product_rank + len(supplied) - len(top_reducer.names),
    'symbol_rank': len(symbol_reducer.names), 'symbol_basis': symbol_reducer.names,
    'symbol_relation': symbol_relations,
    'basis': top_reducer.names, 'relation': relations,
    'primitive_on_basis': {name: primitive_values[name] for name in top_reducer.names},
    'coordinates': {name: {top_reducer.names[index]: str(value) for index, value in normal[monomial].items()}
                    for name, monomial in top},
    'seconds_total': time.monotonic() - started,
}
(HERE / 'product-fit-rank.json').write_text(json.dumps(result, indent=2) + '\n')

# Export the already computed compressed coalgebra for differential work.
dimensions = [len(basis_monomials[weight]) for weight in range(7)]
offsets = [sum(dimensions[:weight]) for weight in range(7)]
original_label = {data['offset'][weight] + index - 1: f'G[{weight},{index}]'
                  for weight, count in enumerate(data['dimension'])
                  for index in range(1, count + 1)}
original_odd = {data['offset'][weight] + index - 1
                for weight, indices in {3: [13], 4: [26, 27], 5: range(49, 55),
                                        6: range(100, 113)}.items()
                for index in indices}


def expression_label(monomial):
    factors, powers = monomial
    labels = [original_label[index] for index in factors]
    labels += [f'Z[{period}]' if power == 1 else f'Z[{period}]^{power}'
               for period, power in zip((2, 3, 5), powers) if power]
    return '*'.join(labels) or '1'


def boundary_label(monomial):
    terms = []
    for powers, coefficient in boundary(monomial).items():
        labels = [str(coefficient)]
        labels += [f'Z[{period}]' if power == 1 else f'Z[{period}]^{power}'
                   for period, power in zip((2, 3, 5), powers) if power]
        terms.append('*'.join(labels))
    return '+'.join(terms) or '0'


compressed_matrix = {letter: [] for letter in letters}
compressed_basis = []
compressed_boundary = []
for weight in range(7):
    for position, monomial in enumerate(basis_monomials[weight]):
        global_index = offsets[weight] + position
        factors, powers = monomial
        compressed_basis.append({'global_index': global_index, 'weight': weight,
                                 'index': position + 1, 'expression': expression_label(monomial),
                                 'original_global_factors': list(factors), 'period_powers': list(powers),
                                 'parity': (-1) ** sum(index in original_odd for index in factors)})
        compressed_boundary.append({'weight': weight, 'index': position + 1,
                                    'exact': boundary_label(monomial),
                                    'period_terms': [[list(power), str(value)] for power, value in boundary(monomial).items()]})
        reduced = defaultdict(Q)
        for (letter, child), coefficient in derivative(monomial).items():
            for lower, value in normal[child].items():
                reduced[letter, lower] += coefficient * value
        for (letter, lower), value in sorted(clean(reduced).items()):
            compressed_matrix[letters[letter]].append([global_index, offsets[weight - 1] + lower, str(value)])

system = {
    'method': result['method'], 'source_sha256': result['source_sha256'],
    'dimension': dimensions, 'offset': offsets,
    'matrix_convention': 'Each letter maps to [higher_global_index,lower_global_index,rational_string]; all global indices are zero-based. Basis indices within weight are one-based.',
    'matrix': compressed_matrix, 'basis': compressed_basis, 'boundary': compressed_boundary,
    'generator': [{'id': name, 'expression': expression_label(monomial),
                   'coordinates': [[offsets[6] + index, str(value)] for index, value in normal[monomial].items()]}
                  for name, monomial in top],
    'closure_normal_form': [
        {'weight': weight, 'expression': expression_label(monomial),
         'original_global_factors': list(monomial[0]), 'period_powers': list(monomial[1]),
         'coordinates': [[offsets[weight] + index, str(value)] for index, value in normal[monomial].items()]}
        for weight in range(7) for monomial in sorted(closure[weight])
    ],
}
(HERE / 'product-fit-system.json').write_text(json.dumps(system, indent=2) + '\n')
print('RESULT', {key: result[key] for key in ['combined_rank', 'product_rank', 'intersection_dimension', 'seconds_total']}, flush=True)
print('SYSTEM', dimensions, 'entries', sum(map(len, compressed_matrix.values())), flush=True)
for relation in relations:
    print('RELATION', relation, flush=True)
