"""Exact two-source cokernel certificate from the saved symbol fit matrix.

This reads only full-basis-symbol-fit-matrix.json. No differential operator,
function normal form, or fit-matrix construction is imported.
"""

from pathlib import Path
import hashlib
import json
import time

try:
    from flint import fmpq as Q
    ARITHMETIC = 'FLINT exact rational'
except ImportError:
    from fractions import Fraction as Q
    ARITHMETIC = 'Python Fraction exact rational'

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'full-basis-symbol-fit-matrix.json'
started = time.monotonic()
data = json.loads(SOURCE.read_text())
rows = data['row']
width = len(data['column'])


def add_scaled(target, other, coefficient):
    for key, value in other.items():
        target[key] = target.get(key, Q(0)) + coefficient * value
        if not target[key]:
            del target[key]


def scaled(vector, coefficient):
    return {key: value * coefficient for key, value in vector.items() if value * coefficient}


def pair_rank(vectors):
    if not vectors:
        return 0
    first = vectors[0]
    if any(first[0] * row[1] - first[1] * row[0] for row in vectors[1:]):
        return 2
    return 1


pivots = {}
quotient = []
kernel_rows = 0
for index, original in enumerate(rows):
    vector = {int(column): Q(value) for column, value in original['A'] if Q(value)}
    rhs = [Q(value) for value in original['rhs']]
    witness = {index: Q(1)}
    while vector:
        pivot = min(vector)
        if pivot not in pivots:
            coefficient = vector[pivot]
            vector = scaled(vector, 1 / coefficient)
            rhs = [value / coefficient for value in rhs]
            witness = scaled(witness, 1 / coefficient)
            pivots[pivot] = (vector, rhs, witness)
            break
        other, other_rhs, other_witness = pivots[pivot]
        coefficient = vector[pivot]
        add_scaled(vector, other, -coefficient)
        rhs = [left - coefficient * right for left, right in zip(rhs, other_rhs)]
        add_scaled(witness, other_witness, -coefficient)
    else:
        kernel_rows += 1
        if any(rhs) and pair_rank([entry['rhs'] for entry in quotient] + [rhs]) > len(quotient):
            quotient.append({'rhs': rhs, 'witness': witness, 'source_row': index})
            print('COKERNEL RANK', len(quotient), 'at row', index, 'A rank so far', len(pivots),
                  'seconds', time.monotonic() - started, flush=True)
    if (index + 1) % 50 == 0:
        print('ROWS', index + 1, 'A rank', len(pivots), 'seconds', time.monotonic() - started, flush=True)


def evaluate_witness(witness):
    left = {}
    right = [Q(0), Q(0)]
    for row_index, coefficient in witness.items():
        row = rows[row_index]
        add_scaled(left, {int(column): Q(value) for column, value in row['A']}, coefficient)
        right = [x + coefficient * Q(y) for x, y in zip(right, row['rhs'])]
    return left, right


def encode_witness(witness):
    left, right = evaluate_witness(witness)
    assert not left
    return {'row_combination': [[index, str(value)] for index, value in sorted(witness.items())],
            'A_residual_nonzero_count': len(left), 'source_image': [str(value) for value in right]}


rank = len(pivots)
cokernel_rank = len(quotient)
result = {
    'scope': 'Exact rational cokernel of the two saved right-hand sides; no operator or fit matrix recomputation.',
    'input_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'saved_input_metadata': {key: data[key] for key in ['point', 'root', 'symbol_system_sha256', 'full_matrix_sha256']},
    'arithmetic': ARITHMETIC, 'row_count': len(rows), 'column_count': width,
    'rank_A': rank, 'rank_augmented_two_sources': rank + cokernel_rank,
    'cokernel_source_rank': cokernel_rank, 'A_nullity': width - rank,
    'left_kernel_dimension': len(rows) - rank,
    'source_order': ['b10', 'b01'],
    'selected_left_witness': [encode_witness(entry['witness']) for entry in quotient],
    'selected_witness_trigger_row': [entry['source_row'] for entry in quotient],
}
if cokernel_rank == 2:
    (a, b), (c, d) = [entry['rhs'] for entry in quotient]
    determinant = a * d - b * c
    dual_first = scaled(quotient[0]['witness'], d / determinant)
    add_scaled(dual_first, quotient[1]['witness'], -b / determinant)
    dual_second = scaled(quotient[0]['witness'], -c / determinant)
    add_scaled(dual_second, quotient[1]['witness'], a / determinant)
    result['two_source_determinant'] = str(determinant)
    result['dual_left_witness'] = [encode_witness(dual_first), encode_witness(dual_second)]
    assert [entry['source_image'] for entry in result['dual_left_witness']] == [['1', '0'], ['0', '1']]
    result['combination_kernel_basis'] = []
    result['combination_kernel_dimension'] = 0
    result['conclusion'] = 'A*x=alpha*b10+beta*b01 is compatible only for alpha=beta=0.'
else:
    combinations = [[-quotient[0]['rhs'][1], quotient[0]['rhs'][0]]] if cokernel_rank else [[Q(1), Q(0)], [Q(0), Q(1)]]
    result['combination_kernel_basis'] = [[str(value) for value in vector] for vector in combinations]
    result['combination_kernel_dimension'] = len(combinations)

    def solve_combination(alpha, beta, free_column=None):
        solution = {free_column: Q(1)} if free_column is not None else {}
        for pivot in sorted(pivots, reverse=True):
            vector, rhs, _ = pivots[pivot]
            value = alpha * rhs[0] + beta * rhs[1]
            value -= sum(coefficient * solution.get(column, Q(0)) for column, coefficient in vector.items() if column != pivot)
            if value:
                solution[pivot] = value
        return solution

    free_columns = [column for column in range(width) if column not in pivots]
    homogeneous = [solve_combination(Q(0), Q(0), column) for column in free_columns]
    result['surviving_particular_solution'] = [
        {'source_combination': [str(value) for value in pair],
         'coordinates': [[column, str(value)] for column, value in sorted(solve_combination(*pair).items())]}
        for pair in combinations]
    result['homogeneous_kernel'] = [[[column, str(value)] for column, value in sorted(vector.items())] for vector in homogeneous]
    result['primitive_first33_homogeneous_projection'] = [
        [[column, str(value)] for column, value in sorted(vector.items()) if column < 33] for vector in homogeneous]
result['elapsed_seconds'] = time.monotonic() - started
(HERE / 'full-basis-combination-symbol.json').write_text(json.dumps(result, indent=2) + '\n')
print('RESULT', {key: result[key] for key in ['rank_A', 'rank_augmented_two_sources', 'cokernel_source_rank',
                                             'combination_kernel_dimension', 'elapsed_seconds']}, flush=True)
