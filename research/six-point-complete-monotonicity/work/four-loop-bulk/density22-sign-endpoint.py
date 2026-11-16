"""Bounded endpoint reuse for the saved W22 density only."""

from pathlib import Path
from collections import defaultdict
from math import factorial
import hashlib
import importlib.util
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
ENGINE = HERE / 'density-sign-endpoint.py'
SOURCE = HERE / 'density/w22.json'
spec = importlib.util.spec_from_file_location('density_endpoint_bound', ENGINE)
endpoint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(endpoint)
L = endpoint.L


def origin_certificate(expression):
    radius = sp.Rational(1, 4096)
    grouped = defaultdict(lambda: sp.S.Zero)
    for entry in expression:
        for (degree, tail), value in endpoint.remove_trailing_zero(entry['word']).items():
            grouped[entry['power'], degree, tail] += sp.sympify(entry['coefficient']) * (-1)**degree * sp.Rational(value.numerator, value.denominator)
    by_tail = defaultdict(dict)
    for (power, degree, tail), coefficient in grouped.items():
        by_tail[degree, tail][power] = endpoint.coefficient_lower_bound(coefficient)
    lower = sp.S.Zero
    high_degree_bound = sp.S.Zero
    for (degree, tail), coefficients in by_tail.items():
        if not tail and 0 in coefficients:
            lower += coefficients.pop(0) * L**degree
        coefficients = {power: value for power, value in coefficients.items() if value}
        if not coefficients:
            continue
        minimum = min(coefficients)
        bound = coefficients[minimum] + sum(min(value, 0) * radius**(power - minimum)
            for power, value in coefficients.items() if power != minimum)
        if bound >= 0:
            continue
        for power, coefficient in coefficients.items():
            if coefficient >= 0:
                continue
            factor = radius**power * (radius / (1 - radius) if tail else 1)
            if degree > 5:
                assert not tail and power >= 1 and degree == 6
                # A*exp(-p*A) decreases forA>=log4096>8; log4096<9.
                factor *= 9
                high_degree_bound += coefficient * factor
                lower += coefficient * factor * L**5
            else:
                lower += coefficient * factor * L**degree
    lower = sp.expand(lower)
    shifted = sp.expand(lower.subs(L, L + 8))
    assert all(value > 0 for value in sp.Poly(shifted, L).all_coeffs())
    return {'radius': str(radius), 'lower_polynomial': str(lower),
            'shift': '8', 'shifted_lower_polynomial': str(shifted),
            'shifted_coefficients_strictly_positive': True,
            'degree_six_reduction': 'r^p*A^6<=9*delta^p*A^5 forp>=1 andr<=delta=1/4096.',
            'degree_six_lower_A5_coefficient': str(high_degree_bound),
            'log_radius_bound': '8<log4096<9 from2/3<log2<3/4.',
            'conclusion': 'W22(r)>0 for0<r<=1/4096.'}


def main():
    data = json.loads(SOURCE.read_text())
    polynomials = endpoint.density_endpoint_data(data['expression'])
    reflection = {
        'pair': [2, 2], 'definition': 'W22(1-q)=sum q^power H_word(q)*coefficient',
        'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'endpoint_table_sha256': hashlib.sha256((HERE / 'density/endpoint.json').read_bytes()).hexdigest(),
        'formula': 'H_w(1-q)=sum_k (-1)^k H_swap(w[:k])(q)*endpoint(w[k:])',
        'expression': endpoint.reflected_density(data['expression'])
    }
    (HERE / 'density22-sign-reflected.json').write_text(json.dumps(reflection, indent=2) + '\n')
    endpoint.certify_period_intervals()
    origin = origin_certificate(data['expression'])
    lower = endpoint.polynomial_lower_bound(polynomials['threshold_polynomial'])
    assert all(value > 0 for value in sp.Poly(lower, L).all_coeffs())
    remainder = polynomials['threshold_remainder_majorant']
    taylor = sum(sp.Rational(12)**power / factorial(power) for power in range(49))
    assert taylor > 160000
    margin = lower.subs(L, 12) - remainder.subs(L, 12) / 160000
    assert margin > 0
    threshold = {'log_threshold': '12', 'lower_polynomial': str(lower),
                 'positive_polynomial_coefficients': True, 'exponential_lower_bound': '160000',
                 'exp12_taylor_lower': str(taylor), 'lower_margin_at12': str(margin),
                 'analytic_radius': 'exp(-12)', 'rational_radius': '1/262144',
                 'monotonicity': 'ForL>=12, dlog(exp(-L)R1/P1_lower)/dL<=-1+5/L-P1_lower_prime/P1_lower<0.',
                 'rational_cutoff_proof': 'log262144=18log2>12.',
                 'conclusion': 'W22(r)>0 for1-1/262144<=r<1.'}
    result = {
        'pair': [2, 2], 'scope': 'Exact endpoint polynomials and analytic positive tails for the saved density W22; no other pair or interior scan.',
        'source_sha256': reflection['source_sha256'],
        'endpoint_engine_sha256': hashlib.sha256(ENGINE.read_bytes()).hexdigest(),
        'log_convention': 'Origin L=-log r; threshold L=-log(1-r).',
        **{key: str(value) for key, value in polynomials.items()},
        'origin_leading_coefficient': str(sp.Poly(polynomials['origin_polynomial'], L).LC()),
        'threshold_leading_coefficient': str(sp.Poly(polynomials['threshold_polynomial'], L).LC()),
        'remainder_convention': '|W22-P0|<=r*R0 for0<r<=1/2; |W22-P1|<=(1-r)*R1 for1/2<=r<1.',
        'period_interval': {str(period): [str(value) for value in bounds]
                            for period, bounds in endpoint.period_intervals.items()},
        'origin_certificate': origin, 'threshold_certificate': threshold,
        'reflection_file': 'density22-sign-reflected.json',
        'reflection_term_count': len(reflection['expression'])
    }
    (HERE / 'density22-sign-endpoint.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ['origin_leading_coefficient', 'threshold_leading_coefficient',
                                                  'reflection_term_count']}, indent=2))
    print('Threshold lower margin at12:', margin)
    print('Endpoint intervals: (0,1/4096] and [1-1/262144,1).')


if __name__ == '__main__':
    main()
