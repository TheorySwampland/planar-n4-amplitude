"""Read-only dependency inventory of the primary hexagon ancillary files."""

from collections import defaultdict
from pathlib import Path
import hashlib
import itertools
import json
import re

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'source/1509.08127v1'
LOWER = HERE / 'source/1308.2276v2/R63.tex'
FILES = ['OddHexagonBasisWeight6.m', 'EvenHexagonBasisWeight6.m', 'OddHexagonBasisWeight7.m',
         'IntegrabilityRelations.m', 'NMHV4L.tex']
letters = ['u', 'v', 'w', '1-u', '1-v', '1-w', 'yu', 'yv', 'yw']


def without_comments(text):
    return re.sub(r'\(\*.*?\*\)', '', text, flags=re.S)


def named_calls(text):
    out = defaultdict(set)
    for name, a, b, c in re.findall(r'([A-Za-z][A-Za-z0-9]*)\[([uvw]),\s*([uvw]),\s*([uvw])\]', text):
        out[name].add(a + b + c)
    return {name: sorted(orientations) for name, orientations in sorted(out.items())}


def inspect_ancillary(filename, head, coefficient):
    text = without_comments((SOURCE / filename).read_text())
    assignment = list(re.finditer(head + r'\[([^\]]+)\]\s*=', text))
    entries = {}
    for index, match in enumerate(assignment):
        end = assignment[index + 1].start() if index + 1 < len(assignment) else len(text)
        body = text[match.end():end]
        entries[match.group(1).replace(' ', '')] = {
            'named_dependency': named_calls(body),
            'representative_coefficients': sorted(set(map(int, re.findall(coefficient + r'\[(\d+)\]', body))))
        }
    hpl = defaultdict(set)
    for word, variable in re.findall(r'HPL\[\{([0-9, ]+)\},\s*1\s*-\s*([uvw])\]', text):
        hpl[len(word.split(','))].add(tuple(map(int, word.split(','))))
    return {
        'coproduct_entries': entries,
        'named_dependency': named_calls(text),
        'hpl_word': {str(weight): [list(word) for word in sorted(words)] for weight, words in sorted(hpl.items())},
        'hpl_argument': ['1-u', '1-v', '1-w'],
        'zeta_indices': sorted(set(map(int, re.findall(r'\\\[Zeta\]\[(\d+)\]', text))))
    }


def orbit_entries(prefix, groups):
    result = []
    for names, size, y_degree in groups:
        representatives = [''.join(p) for p in itertools.permutations('uvw')] if size == 6 else (['uvw', 'vwu', 'wuv'] if size == 3 else ['uvw'])
        for index in names:
            result.append({'name': prefix + str(index), 'orbit_size': size, 'maximum_y_degree': y_degree,
                           'chosen_orientations': representatives, 'boundary_111': '0'})
    return sorted(result, key=lambda entry: int(entry['name'][1:]))


orbits_a = orbit_entries('A', [(range(1, 3), 6, 3), (range(3, 8), 3, 3),
                             (range(8, 10), 1, 3), ([10], 3, 1), ([11], 1, 1)])
orbits_c = orbit_entries('C', [(range(1, 4), 6, 5), (range(4, 11), 3, 5),
                             (range(11, 16), 6, 3), (range(16, 27), 3, 3),
                             ([27], 3, 1), ([28], 1, 1)])
orbits_b = orbit_entries('B', [(range(1, 3), 6, 4), (range(3, 5), 3, 4),
                             (range(5, 7), 6, 2), (range(7, 12), 3, 2)])
lower_metadata = {
    'Phi6': {'weight': 3, 'parity': -1, 'orbit_size': 1, 'symmetry': 'Fully symmetric; pure odd numerator convention requires matching to tPhi6.', 'boundary_111': '0'},
    'F1': {'weight': 4, 'parity': -1, 'orbit_size': 3, 'symmetry': 'Symmetric in the last two arguments.', 'boundary_111': '0'},
    'Omega2': {'weight': 4, 'parity': 1, 'orbit_size': 3, 'symmetry': 'Symmetric in the first two arguments.', 'boundary_111': '-6*Z[4]'},
    'G': {'weight': 5, 'parity': -1, 'orbit_size': 1, 'symmetry': 'Fully symmetric; this head is distinct from the later G[weight,index] notation.', 'boundary_111': '0'},
    'H1': {'weight': 5, 'parity': -1, 'orbit_size': 3, 'symmetry': 'Symmetric under first-third exchange.', 'boundary_111': '0'},
    'J1': {'weight': 5, 'parity': -1, 'orbit_size': 3, 'symmetry': 'Symmetric under first-third exchange.', 'boundary_111': '0'},
    'K1': {'weight': 5, 'parity': -1, 'orbit_size': 3, 'symmetry': 'Symmetric under first-third exchange.', 'boundary_111': '0'},
    'M1': {'weight': 5, 'parity': 1, 'orbit_size': 6, 'symmetry': 'Six permutations; one combined alternating relation with Qep and lower products.', 'boundary_111': '0'},
    'Qep': {'weight': 5, 'parity': 1, 'orbit_size': 6, 'symmetry': 'Six permutations; one combined alternating relation with M1 and lower products.', 'boundary_111': '0'},
    'Nt': {'weight': 5, 'parity': 1, 'orbit_size': 1, 'symmetry': 'Only uvw occurs. Proposed alias of fully symmetric source N remains to be checked.', 'boundary_111': '0 if the alias Nt=N is confirmed', 'alias_status': 'No explicit Nt definition found in either primary manuscript or ancillary header.'},
    'Ot': {'weight': 5, 'parity': 1, 'orbit_size': 1, 'symmetry': 'Only uvw occurs. Proposed alias of fully symmetric source O remains to be checked.', 'boundary_111': '0 if the alias Ot=O is confirmed', 'alias_status': 'No explicit Ot definition found in either primary manuscript or ancillary header.'}
}

text = without_comments((SOURCE / 'IntegrabilityRelations.m').read_text())
equations = [line.strip() for line in text.splitlines() if '==' in line]
pairs = [(a, b) for a in letters for b in letters]
variables = sp.symbols('x:81')
rows = []
parsed = []
for equation in equations:
    def replace(match):
        pair = tuple(part.replace(' ', '') for part in match.groups())
        return str(variables[pairs.index(pair)])
    lhs, rhs = equation.split('==')
    expression = sp.expand(sp.sympify(re.sub(r'F\[([^,]+),([^\]]+)\]', replace, lhs))
                           - sp.sympify(re.sub(r'F\[([^,]+),([^\]]+)\]', replace, rhs)))
    row = [expression.coeff(variable) for variable in variables]
    rows.append(row)
    parsed.append({'source': equation, 'terms': [[list(pair), str(value)] for pair, value in zip(pairs, row) if value]})

result = {
    'scope': 'Dependency and orbit inventory only; no generic closure, function matching, or differential fit.',
    'source_sha256': {name: hashlib.sha256((SOURCE / name).read_bytes()).hexdigest() for name in FILES},
    'lower_source_sha256': hashlib.sha256(LOWER.read_bytes()).hexdigest(),
    'weight6': inspect_ancillary('OddHexagonBasisWeight6.m', 'AuvwCoproductEntries', 'a'),
    'weight6_even': inspect_ancillary('EvenHexagonBasisWeight6.m', 'BuvwCoproductEntries', 'b'),
    'weight7': inspect_ancillary('OddHexagonBasisWeight7.m', 'CuvwCoproductEntries', 'c'),
    'lower_named_function': lower_metadata,
    'A_orbit': orbits_a, 'A_irreducible_count': sum(entry['orbit_size'] for entry in orbits_a),
    'C_orbit': orbits_c, 'C_irreducible_count': sum(entry['orbit_size'] for entry in orbits_c),
    'B_dependency_orbit': orbits_b, 'B_non_HPL_irreducible_count': sum(entry['orbit_size'] for entry in orbits_b),
    'orbit_evidence': 'NMHV4L.tex appendix A tables w6_basis and w7_basis; these tables give orbit sizes and y grades. They do not explicitly state the stabilizing transposition for A/B/C three-cycles.',
    'B_ancillary_status': 'EvenHexagonBasisWeight6.m is now present with all nine BuvwCoproductEntries. It introduces no new lower named-function head or HPL word. Its header extraction example ends with d[_]->0 rather than b[_]->0; extraction must use the actual b[n] coefficients.',
    'boundary_rule': 'NMHV4L.tex appendix A fixes all new basis functions to zero at111. Lower R63.tex appendixB fixes all named basis functions to zero except Omega2=-6*zeta4. Raw HPLs at1-u vanish at111.',
    'integrability': {'equation_count': len(rows), 'rank': int(sp.Matrix(rows).rank()),
                      'double_entry_count': len(pairs), 'letter_order': letters, 'equation': parsed},
    'open_import_requirement': ['Confirm Nt=N and Ot=O by exact lower coaction/integrability normalization.',
                                'Match Phi6 pure numerator to the later G[3,13] convention.',
                                'Import the now available even weight-six B coproducts and normalized lower dependencies before recursively importing the C sector.',
                                'Reduce the M1/Qep alternating relation with its lower-product correction.',
                                'Establish explicit A/B/C transposition action from the normalized lower coproducts before reducing arbitrary reflected calls.']
}
(HERE / 'full-basis-inventory.json').write_text(json.dumps(result, indent=2) + '\n')
print('A/C/B counts', result['A_irreducible_count'], result['C_irreducible_count'], result['B_non_HPL_irreducible_count'])
print('Integrability count/rank', len(rows), result['integrability']['rank'])
print('Named lower dependencies', list(lower_metadata))
