"""Even weight-five appendix functions, with exact period-aware coproducts.

Source: arXiv:1308.2276v2, Appendix B, M1, N, O, and Q_ep subsections.
All four named functions have zero boundary value at (1,1,1).
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
MODULE_NAME = 'full_basis_normalization'
if MODULE_NAME not in sys.modules:
    spec = importlib.util.spec_from_file_location(MODULE_NAME, HERE / 'full-basis-normalization.py')
    norm = importlib.util.module_from_spec(spec)
    sys.modules[MODULE_NAME] = norm
    spec.loader.exec_module(norm)
else:
    norm = sys.modules[MODULE_NAME]
Function = norm.Function
H, omega, F1 = norm.H, norm.omega, norm.F1
log, phi = norm.log, norm.phi
z2, z3, z4 = norm.z2, norm.z3, norm.z4
variables = norm.variables
coproduct_function = norm.coproduct_function


@lru_cache(None)
def M1_entries(a, b, c):
    """Nine coproducts of M1(u_a,u_b,u_c); omitted entries vanish."""
    assert {a, b, c} == {0, 1, 2}
    la, lb, lc = log[a], log[b], log[c]

    def antisymmetric_piece(a, b, c):
        la, lb, lc = log[a], log[b], log[c]
        return (-omega(a, b, c) + 2 * lb * (H(3, a) + H((2, 1), a))
                + 2 * la * H((2, 1), b)
                - (H(2, a) - la**2 / 2) * (H(2, b) + lb**2 / 2)
                + la * lb * (H(2, a) + H(2, b) + H(2, c) - 2 * z2)
                + 2 * z3 * lc)

    one_minus_a = (antisymmetric_piece(a, b, c) - antisymmetric_piece(a, c, b)
                   + omega(b, c, a) + 2 * H(4, c) + 2 * H((3, 1), c)
                   - 6 * H((2, 1, 1), c) - 2 * lc * (H(3, c) + H((2, 1), c))
                   - (H(2, b) + lb**2 / 2) * (H(2, c) + lc**2 / 2) - H(2, c)**2
                   + ((lb - lc)**2 - 4 * z2) * H(2, a) + 2 * z3 * la + 6 * z4)
    last = (-2 * (H((3, 1), a) - H((3, 1), b) - H((3, 1), c)
                  + (la + lb - lc) * (H(3, a) - z3)
                  + lc * H((2, 1), b) + lb * H((2, 1), c))
            - (H(2, a) - H(2, b) - H(2, c) - lb * lc + 2 * z2)**2 / 2
            + lb**2 * lc**2 / 2 + 5 * z4)
    return {'1-' + variables[a]: one_minus_a, variables[c]: last,
            '1-' + variables[b]: -last, 'y' + variables[c]: -F1(a)}


@lru_cache(None)
def M1(a, b, c):
    return coproduct_function(M1_entries(a, b, c))


def _N_piece(a, b, c):
    lb, lc = log[b], log[c]
    return (omega(b, c, a) + 2 * H(4, b) + 2 * H((3, 1), b)
            - 6 * H((2, 1, 1), b) - 2 * lb * (H(3, b) + H((2, 1), b))
            - H(2, b)**2 - (H(2, b) + lb**2 / 2) * (H(2, c) + lc**2 / 2)
            + 6 * z4)


@lru_cache(None)
def N_entries():
    result = {}
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        rational = _N_piece(a, b, c) + _N_piece(a, c, b)
        result[variables[a]] = rational
        result['1-' + variables[a]] = -rational
    return result


@lru_cache(None)
def N():
    return coproduct_function(N_entries())


def _O_piece(a, b, c):
    la, lb, lc = log[a], log[b], log[c]
    return (-omega(a, b, c) + 2 * H((3, 1), b) + (3 * la - 2 * lc) * H((2, 1), b)
            + 2 * lb * H((2, 1), a) - H(2, b)**2 / 2
            + la * lb * (H(2, a) + H(2, b)) + (la - lb) * lc * H(2, b)
            + lb**2 * H(2, a) / 2 - lc**2 * H(2, b) / 2 + la**2 * lb**2 / 4)


@lru_cache(None)
def O_entries():
    result = {}
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        la, lb, lc = log[a], log[b], log[c]
        rational = (_O_piece(a, b, c) + _O_piece(a, c, b) + omega(b, c, a)
                    - 2 * H(2, b) * H(2, c) - lb * lc * H(2, a) - lb**2 * lc**2 / 4
                    + 2 * z2 * (H(2, b) + H(2, c) - la * (lb + lc) + lb * lc) - 6 * z4)
        result['1-' + variables[a]] = rational
    return result


@lru_cache(None)
def O():
    return coproduct_function(O_entries())


@lru_cache(None)
def Qep_entries(a, b, c):
    """Q_ep entries; even components are transcribed after scaling by 256/128."""
    assert {a, b, c} == {0, 1, 2}
    la, lb, lc = log[a], log[b], log[c]
    ha, hb, hc = H(2, a), H(2, b), H(2, c)
    middle = (8 * omega(a, b, c) + 16 * omega(b, c, a)
              + 8 * H(4, a) + 24 * H(4, b) + 16 * H(4, c) - 24 * H((3, 1), a)
              - 24 * H((2, 1, 1), a) - 36 * H((2, 1, 1), b) - 48 * H((2, 1, 1), c)
              + 8 * la * H(3, b) - 16 * la * H(3, c)
              - 24 * la * H((2, 1), b) + 16 * la * H((2, 1), c)
              + 8 * lb * H(3, a) - 24 * lb * H(3, b)
              - 56 * lb * H((2, 1), a) + 16 * lb * H((2, 1), c)
              - 8 * lc * H(3, a) - 8 * lc * H(3, b)
              + 24 * lc * H((2, 1), a) + 24 * lc * H((2, 1), b) - 16 * lc * H((2, 1), c)
              + 8 * ha**2 - 6 * hb**2 - 4 * hb * hc + 4 * hc**2
              + 4 * la**2 * ha + 4 * la**2 * hc
              - 24 * la * lb * ha - 24 * la * lb * hb - 8 * la * lb * hc
              + 8 * la * lc * ha + 8 * la * lc * hc
              - 16 * lb**2 * ha + 6 * lb**2 * hb - 2 * lb**2 * hc
              + 16 * lb * lc * ha + 24 * lb * lc * hb + 8 * lb * lc * hc
              - 2 * lc**2 * hb - 2 * la**2 * lb**2 + 4 * la**2 * lb * lc
              - 12 * la * lb**2 * lc + 5 * lb**2 * lc**2
              - z2 * (32 * ha + 22 * hb + 16 * hc + 8 * la**2 - 48 * la * lb
                      + 16 * la * lc - 6 * lb**2 + 48 * lb * lc) + 56 * z3 * lb) / 256
    last = (-4 * omega(b, c, a) + 4 * omega(c, a, b)
            + 4 * H(4, a) - 4 * H(4, b) + 12 * H((3, 1), a) - 12 * H((3, 1), b)
            - 12 * H((2, 1, 1), a) + 12 * H((2, 1, 1), b)
            + 4 * la * H(3, b) - 8 * la * H(3, c) - 4 * la * H((2, 1), b)
            - 4 * lb * H(3, a) + 8 * lb * H(3, c)
            - 12 * lb * H((2, 1), a) + 16 * lb * H((2, 1), b)
            + 4 * lc * H(3, a) - 2 * lc * H(3, b)
            - 4 * lc * H((2, 1), a) + 6 * lc * H((2, 1), b)
            - 2 * ha**2 + 2 * hb**2 + 8 * hb * hc + 2 * la**2 * ha + 2 * la**2 * hb
            - 8 * la * lb * ha - 8 * la * lb * hb - 4 * la * lc * hb
            + 6 * lb**2 * ha + 6 * lb**2 * hb + 4 * lb**2 * hc
            - 4 * lb * lc * ha + 6 * lb * lc * hb - 2 * lc**2 * ha + 2 * lc**2 * hb
            + 2 * la**2 * lb * lc - la**2 * lc**2 - 6 * la * lb**2 * lc
            + 3 * lb**3 * lc + lb**2 * lc**2
            + z2 * (8 * ha - 8 * hb - 8 * hc - 4 * la**2 + 16 * la * lb - 12 * lb**2)
            - 8 * z3 * lc) / 128
    odd = (F1(a) + F1(b) - 2 * F1(c) + (la - 3 * lb) * phi) / 64
    return {variables[b]: middle, '1-' + variables[b]: -middle,
            variables[c]: last, '1-' + variables[c]: -last,
            'y' + variables[b]: odd, 'y' + variables[c]: odd}


@lru_cache(None)
def Qep(a, b, c):
    return coproduct_function(Qep_entries(a, b, c))


def _E_rat(a, b):
    la, lb = log[a], log[b]
    return ((H(2, b) + lb**2 / 2) * (Q(5, 3) * (H(3, a) + H((2, 1), a))
            + la * H(2, a) / 3 - la**3 / 2)
            - 4 * H(2, b) * (2 * H((2, 1), a) + la * H(2, a))
            - 2 * lb * (H(4, a) + 5 * H((3, 1), a) - 3 * H((2, 1, 1), a)
            - H(2, a)**2 / 2 + la * (H(3, a) - H((2, 1), a)) + 4 * z2 * H(2, a)))


def alternating_relation():
    def term(a, b, c):
        return M1(a, b, c) - Q(64, 3) * Qep(a, b, c) + 2 * log[a] * omega(a, b, c) + _E_rat(a, b)
    return sum(term(a, b, c) - term(b, a, c) for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))


def integrability_residual(function, equations):
    """F^{a,b} is obtained by the signature prefix (b,a)."""
    double = defaultdict(dict)
    for (word, periods), value in function.signature.items():
        if len(word) >= 2:
            double[word[1], word[0]][word[2:], periods] = value
    nonzero = []
    for index, equation in enumerate(equations):
        residual = defaultdict(Q)
        for pair, coefficient in equation['terms']:
            for key, value in double[tuple(pair)].items():
                residual[key] += Q(coefficient) * value
        residual = {key: value for key, value in residual.items() if value}
        if residual:
            nonzero.append({'equation': index + 1, 'terms': len(residual),
                            'first': repr(next(iter(residual.items())))})
    return nonzero


def encode_signature(function):
    return [[list(word), list(periods), str(value)]
            for (word, periods), value in sorted(function.signature.items())]


if __name__ == '__main__':
    inventory = json.loads((HERE / 'full-basis-inventory.json').read_text())
    equations = inventory['integrability']['equation']
    functions = {f'M1{a}{b}{c}': M1(a, b, c) for a, b, c in itertools.permutations(range(3))}
    functions.update({f'Qep{a}{b}{c}': Qep(a, b, c) for a, b, c in itertools.permutations(range(3))})
    functions.update({'N': N(), 'O': O()})
    result = {'source_sha256': hashlib.sha256((HERE / 'source/1308.2276v2/R63.tex').read_bytes()).hexdigest(),
              'normalization_sha256': hashlib.sha256((HERE / 'full-basis-normalization.py').read_bytes()).hexdigest(),
              'convention': 'Exact signatures of weight-five even functions; first word letter is the last coproduct entry. All boundary111 values zero.',
              'alias_status': 'Nt=N and Ot=O are not asserted here; primary higher-weight integrability or a mapping must confirm them.',
              'function': {}}
    for name, function in functions.items():
        residual = integrability_residual(function, equations)
        boundary = [row for row in encode_signature(function) if not row[0]]
        result['function'][name] = {'term_count': len(function.signature), 'boundary': boundary,
                                    'integrability_residual': residual, 'signature': encode_signature(function)}
        print(name, 'terms', len(function.signature), 'integrability', len(residual), 'boundary', boundary, flush=True)
    relation = alternating_relation()
    result['M1_Qep_alternating_relation_residual_terms'] = len(relation.signature)
    print('ALTERNATING RELATION', len(relation.signature), flush=True)
    (HERE / 'full-basis-even.json').write_text(json.dumps(result, indent=2) + '\n')
    if any(value['integrability_residual'] or value['boundary'] for value in result['function'].values()) or relation.signature:
        raise SystemExit('Nonzero exact residual; inspect the JSON before using the import.')
