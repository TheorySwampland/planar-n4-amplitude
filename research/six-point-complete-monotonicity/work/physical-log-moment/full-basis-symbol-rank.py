"""Maximal-symbol quotient of a saved compressed coproduct system.

Only the weight-zero constant boundary is retained. No differential equation
and no complete coproduct word is evaluated or constructed.
"""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import time

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'full-basis-system.json'
started = time.monotonic()
data = json.loads(SOURCE.read_text())
letters = list(data['matrix'])
by_weight = defaultdict(list)
basis_by_gid = {}
for row in data['basis']:
    by_weight[row['weight']].append(row)
    basis_by_gid[row['global_index']] = row
incoming = defaultdict(list)
for letter, rows in data['matrix'].items():
    for high, low, coefficient in rows:
        incoming[high].append((letter, low, Q(coefficient)))
boundary = {row['global_index']: row['period_terms'] for row in data['boundary']}


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] = target.get(key, Q(0)) + coefficient * value
        if not target[key]:
            del target[key]


class Reducer:
    def __init__(self):
        self.pivots = {}
        self.representatives = []
        self.relations = []

    def insert(self, gid, original):
        vector = dict(original)
        coordinates = {}
        while vector:
            key = min(vector)
            if key not in self.pivots:
                coefficient = vector[key]
                pivot = {k: v / coefficient for k, v in vector.items()}
                row = {len(self.representatives): 1 / coefficient}
                add_scaled(row, coordinates, -1 / coefficient)
                self.pivots[key] = pivot, row
                self.representatives.append(gid)
                return {len(self.representatives) - 1: Q(1)}
            pivot, row = self.pivots[key]
            coefficient = vector[key]
            add_scaled(vector, pivot, -coefficient)
            add_scaled(coordinates, row, coefficient)
        self.relations.append((gid, coordinates))
        return coordinates


normal = {}
symbol_basis = []
symbol_matrix = {letter: [] for letter in letters}
dimensions = []
offsets = []
grade = []
kernel = []
for weight in sorted(by_weight):
    offset = len(symbol_basis)
    offsets.append(offset)
    reducer = Reducer()
    features = {}
    for row in sorted(by_weight[weight], key=lambda item: item['global_index']):
        gid = row['global_index']
        vector = {}
        if weight == 0:
            constant = sum(Q(value) for powers, value in boundary[gid] if powers == [0, 0, 0])
            if constant:
                vector[(-1, -1)] = constant
        for letter, lower, coefficient in incoming[gid]:
            for coordinate, value in normal[lower].items():
                key = (letters.index(letter), coordinate)
                vector[key] = vector.get(key, Q(0)) + coefficient * value
                if not vector[key]:
                    del vector[key]
        features[gid] = vector
        local = reducer.insert(gid, vector)
        normal[gid] = {offset + coordinate: value for coordinate, value in local.items()}
    for local, gid in enumerate(reducer.representatives):
        global_index = offset + local
        row = basis_by_gid[gid]
        parity = row.get('parity')
        if parity is None:
            signs = {symbol_basis[lower]['parity'] * (-1 if letter >= 6 else 1)
                     for letter, lower in features[gid] if letter >= 0}
            assert len(signs) == 1
            parity = signs.pop()
        symbol_basis.append({'global_index': global_index, 'weight': weight,
                             'representative_basis_global': gid,
                             'expression': row['expression'], 'parity': parity})
        for (letter, lower), value in features[gid].items():
            if letter >= 0:
                symbol_matrix[letters[letter]].append([global_index, lower, str(value)])
    for gid, coordinates in reducer.relations:
        relation = {gid: Q(1)}
        for coordinate, value in coordinates.items():
            relation[reducer.representatives[coordinate]] = -value
        kernel.append({'weight': weight,
                       'coordinates': [[index, str(value)] for index, value in sorted(relation.items()) if value]})
    dimensions.append(len(reducer.representatives))
    grade.append({'weight': weight, 'original_dimension': len(by_weight[weight]),
                  'symbol_dimension': len(reducer.representatives),
                  'kernel_dimension': len(reducer.relations),
                  'seconds_total': time.monotonic() - started})
    print('GRADE', grade[-1], flush=True)


def project(coordinates):
    result = {}
    for gid, coefficient in coordinates:
        add_scaled(result, normal[gid], Q(coefficient))
    return [[gid, str(value)] for gid, value in sorted(result.items())]


generators = []
for entry in data['generator']:
    row = dict(entry)
    row['coordinates'] = project(entry['coordinates'])
    generators.append(row)
result = {
    'scope': 'Maximal-symbol quotient only. Positive-weight boundary periods are set to zero; the weight-zero unit is retained. No differential recomputation or fit.',
    'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'dimension': dimensions, 'offset': offsets, 'grade': grade,
    'letter_order': letters,
    'matrix_convention': 'Sparse [higher_symbol_global,lower_symbol_global,rational_string]; symbol global indices start at zero and are weight-contiguous.',
    'symbol_basis': symbol_basis, 'matrix': symbol_matrix,
    'normal_form': [{'basis_global': gid,
                     'coordinates': [[coordinate, str(value)] for coordinate, value in sorted(normal[gid].items())]}
                    for gid in sorted(normal)],
    'generator': generators, 'period_zero_kernel': kernel,
    'top_basis_count': len(by_weight[max(by_weight)]), 'top_symbol_rank': dimensions[-1],
    'top_basis_kernel': [entry for entry in kernel if entry['weight'] == max(by_weight)],
    'elapsed_seconds': time.monotonic() - started,
}
(HERE / 'full-basis-symbol-system.json').write_text(json.dumps(result, indent=2) + '\n')
print('RESULT', dimensions, 'top kernel', len(result['top_basis_kernel']),
      'seconds', result['elapsed_seconds'], flush=True)
