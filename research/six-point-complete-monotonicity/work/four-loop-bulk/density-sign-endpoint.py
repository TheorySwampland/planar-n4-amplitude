"""Exact density endpoint polynomials and explicit real-HPL remainder bounds.

The density inversion itself is an input from density/w11.json. A source-only
mode extracts the threshold polynomial directly from the saved F11 expression.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import argparse
import hashlib
import json

import sympy as sp

HERE = Path(__file__).resolve().parent
F_SOURCE = HERE.parent / 'four-loop-bulk-line/hpl.json'
DENSITY_SOURCE = HERE / 'density/w11.json'
MZV_SOURCE = HERE / 'density/mzv-reduction.json'
z2, z3, z5, L = sp.symbols('z2 z3 z5 L')
periods = (z2, z3, z5)
period_intervals = {z2: (sp.Rational(41, 25), sp.Rational(33, 20)),
                    z3: (sp.Rational(6, 5), sp.Rational(121, 100)),
                    z5: (sp.Rational(103, 100), sp.Rational(26, 25))}
mzv = {word: sp.sympify(value) for word, value in json.loads(MZV_SOURCE.read_text())['endpoint_by_word'].items()}


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] += coefficient * value


@lru_cache(None)
def remove_leading_one(word):
    """H_word=sum c*H_1^j*H_tail, with each nonempty tail starting in0."""
    if not word or word[0] == '0':
        return {(0, word): Q(1)}
    count = len(word) - len(word.lstrip('1'))
    shorter = word[1:]
    result = defaultdict(Q)
    for (power, tail), value in remove_leading_one(shorter).items():
        result[power + 1, tail] += value / count
    for position in range(count, len(shorter) + 1):
        other = shorter[:position] + '1' + shorter[position:]
        add_scaled(result, remove_leading_one(other), -Q(1, count))
    return {key: value for key, value in result.items() if value}


@lru_cache(None)
def remove_trailing_zero(word):
    """H_word=sum c*log(r)^j*H_tail, each nonempty tail ending in1."""
    if not word or word[-1] == '1':
        return {(0, word): Q(1)}
    count = len(word) - len(word.rstrip('0'))
    shorter = word[:-1]
    result = defaultdict(Q)
    for (power, tail), value in remove_trailing_zero(shorter).items():
        result[power + 1, tail] += value / count
    for position in range(len(shorter) + 1 - count):
        other = shorter[:position] + '0' + shorter[position:]
        add_scaled(result, remove_trailing_zero(other), -Q(1, count))
    return {key: value for key, value in result.items() if value}


@lru_cache(None)
def convergent_endpoint(word):
    assert not word or word[0] == '0'
    return sp.expand(sum(sp.Rational(value.numerator, value.denominator) * mzv[tail]
                         for (power, tail), value in remove_trailing_zero(word).items() if power == 0))


def source_threshold():
    combined = defaultdict(lambda: sp.S.Zero)
    for entry in json.loads(F_SOURCE.read_text())['expression']:
        combined[entry['word']] += sp.sympify(entry['coefficient'])
    polynomial = sp.S.Zero
    for word, coefficient in combined.items():
        for (power, tail), value in remove_leading_one(word).items():
            if power:
                polynomial += coefficient * sp.Rational(value.numerator, value.denominator) * convergent_endpoint(tail) * L**power
    polynomial = sp.expand(polynomial)
    discontinuity = sp.S.Zero
    for (power,), coefficient in sp.Poly(polynomial, L).terms():
        for odd in range(1, power + 1, 2):
            discontinuity += coefficient * comb(power, odd) * (-6 * z2)**((odd - 1) // 2) * L**(power - odd)
    return polynomial, sp.expand(discontinuity)


def coefficient_absolute_bound(expression):
    """Use0<zeta(2),zeta(3),zeta(5)<2; result is rational."""
    return sum(abs(coefficient) * 2**sum(powers)
               for powers, coefficient in sp.Poly(sp.expand(expression), *periods).terms())


def coefficient_lower_bound(expression):
    return sum(coefficient * sp.prod(period_intervals[period][0 if coefficient >= 0 else 1]**power
                                     for period, power in zip(periods, powers))
               for powers, coefficient in sp.Poly(sp.expand(expression), *periods).terms())


def polynomial_lower_bound(polynomial):
    return sp.expand(sum(coefficient_lower_bound(coefficient) * L**power
                         for (power,), coefficient in sp.Poly(polynomial, L).terms()))


def certify_period_intervals():
    for period, exponent in zip(periods, (2, 3, 5)):
        partial = sum(Q(1, index**exponent) for index in range(1, 257))
        tail = Q(1, (exponent - 1) * 256**(exponent - 1))
        lower, upper = period_intervals[period]
        assert partial > Q(int(lower.p), int(lower.q))
        assert partial + tail < Q(int(upper.p), int(upper.q))


def origin_fixed_interval_bound(expression, radius=sp.Rational(1, 4096), shift=8):
    grouped = defaultdict(lambda: sp.S.Zero)
    for entry in expression:
        for (degree, tail), value in remove_trailing_zero(entry['word']).items():
            grouped[entry['power'], degree, tail] += sp.sympify(entry['coefficient']) * (-1)**degree * sp.Rational(value.numerator, value.denominator)
    by_tail = defaultdict(dict)
    for (power, degree, tail), coefficient in grouped.items():
        by_tail[degree, tail][power] = coefficient_lower_bound(coefficient)
    lower = sp.S.Zero
    negative_terms = 0
    dropped_positive_polynomials = []
    for (degree, tail), coefficients in by_tail.items():
        if not tail and 0 in coefficients:
            lower += coefficients.pop(0) * L**degree
        coefficients = {power: value for power, value in coefficients.items() if value}
        if not coefficients:
            continue
        minimum = min(coefficients)
        polynomial_bound = coefficients[minimum] + sum(min(value, 0) * radius**(power - minimum)
            for power, value in coefficients.items() if power != minimum)
        if polynomial_bound >= 0:
            dropped_positive_polynomials.append({'degree': degree, 'word': tail,
                'minimum_power': minimum, 'factored_coefficient_lower_bound': str(polynomial_bound)})
            continue
        for power, coefficient in coefficients.items():
            if coefficient < 0:
                factor = radius**power * (radius / (1 - radius) if tail else 1)
                lower += coefficient * factor * L**degree
                negative_terms += 1
    lower = sp.expand(lower)
    shifted = sp.Poly(lower.subs(L, L + shift), L)
    assert all(coefficient > 0 for coefficient in shifted.all_coeffs())
    return {'radius': str(radius), 'lower_polynomial': str(lower),
            'shift': str(shift), 'shifted_lower_polynomial': str(shifted.as_expr()),
            'shifted_coefficients_strictly_positive': True,
            'negative_group_count': negative_terms,
            'positive_polynomial_group_dropped': dropped_positive_polynomials,
            'log_radius_bound': 'log4096=12log2>8, since integral_1^2 dx/x>2/3.',
            'conclusion': 'W11(r)>0 for0<r<=1/4096.'}


def reflected_density(expression):
    endpoints = {word: sp.sympify(value) for word, value in
                 json.loads((HERE / 'density/endpoint.json').read_text())['endpoint'].items()}
    result = defaultdict(lambda: sp.S.Zero)
    for entry in expression:
        power, word = entry['power'], entry['word']
        coefficient = sp.sympify(entry['coefficient'])
        for length in range(len(word) + 1):
            reflected_word = word[:length].translate(str.maketrans('01', '10'))
            endpoint = endpoints[word[length:]]
            for polynomial_power in range(power + 1):
                result[polynomial_power, reflected_word] += (coefficient * (-1)**(length + polynomial_power)
                    * comb(power, polynomial_power) * endpoint)
    return [{'power': power, 'word': word, 'coefficient': str(sp.expand(coefficient))}
            for (power, word), coefficient in sorted(result.items()) if sp.expand(coefficient) != 0]


def threshold_tail_certificate(polynomial, remainder):
    lower = polynomial_lower_bound(polynomial)
    assert all(value > 0 for value in sp.Poly(lower, L).all_coeffs())
    endpoint = sp.Integer(8)
    exponential_lower = sum(sp.Rational(8)**n / factorial(n) for n in range(33))
    assert exponential_lower > 2980
    margin = lower.subs(L, endpoint) - remainder.subs(L, endpoint) / 2980
    assert margin > 0
    assert endpoint >= sp.degree(remainder, L)
    return {'log_threshold': '8', 'endpoint_radius': 'exp(-8)',
            'lower_polynomial': str(lower), 'positive_polynomial_coefficients': True,
            'exponential_lower_bound': '2980', 'exp8_taylor_lower': str(exponential_lower),
            'lower_margin_at8': str(margin),
            'monotonicity': 'ForL>=8, dlog(exp(-L)R1/P1_lower)/dL<=-1+5/L-P1_lower_prime/P1_lower<0.',
            'conclusion': 'W11(r)>0 for1-exp(-8)<=r<1.'}


@lru_cache(None)
def convergent_uniform_bound(word):
    """Bound |H_word(r)| on1/2<=r<1 when word starts0; emptyword=1."""
    assert not word or word[0] == '0'
    return sum(abs(sp.Rational(value.numerator, value.denominator)) * (2 if tail else 1)
               for (power, tail), value in remove_trailing_zero(word).items())


@lru_cache(None)
def threshold_majorant(word):
    return sp.expand(sum(abs(sp.Rational(value.numerator, value.denominator))
                         * convergent_uniform_bound(tail) * L**power
                         for (power, tail), value in remove_leading_one(word).items()))


def integrated_log_polynomial(polynomial):
    """Return e^L integral_0^(e^-L) polynomial(-log q)dq."""
    return sp.expand(sum(coefficient * factorial(power)
                         * sum(L**degree / factorial(degree) for degree in range(power + 1))
                         for (power,), coefficient in sp.Poly(polynomial, L).terms()))


def density_endpoint_data(expression):
    origin = sp.S.Zero
    threshold = sp.S.Zero
    origin_remainder = sp.S.Zero
    threshold_remainder = sp.S.Zero
    for entry in expression:
        power, word = entry['power'], entry['word']
        coefficient = sp.sympify(entry['coefficient'])
        absolute = coefficient_absolute_bound(coefficient)
        if set(word) <= {'0'}:
            term = coefficient * (-L)**len(word) / factorial(len(word))
            if power == 0:
                origin += term
            else:
                origin_remainder += absolute * L**len(word) / factorial(len(word))
        else:
            origin_remainder += absolute * sum(2 * abs(sp.Rational(value.numerator, value.denominator)) * L**degree
                for (degree, tail), value in remove_trailing_zero(word).items())
        for (degree, tail), value in remove_leading_one(word).items():
            rational = sp.Rational(value.numerator, value.denominator)
            endpoint = convergent_endpoint(tail)
            threshold += coefficient * rational * endpoint * L**degree
            prefactor_error = power * coefficient_absolute_bound(endpoint)
            tail_error = 0 if not tail else 2 * integrated_log_polynomial(threshold_majorant(tail[1:]))
            threshold_remainder += absolute * abs(rational) * L**degree * (prefactor_error + tail_error)
    return {'origin_polynomial': sp.expand(origin), 'threshold_polynomial': sp.expand(threshold),
            'origin_remainder_majorant': sp.expand(origin_remainder),
            'threshold_remainder_majorant': sp.expand(threshold_remainder)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-only', action='store_true')
    args = parser.parse_args()
    source_polynomial, threshold = source_threshold()
    result = {'source_sha256': {'F11': hashlib.sha256(F_SOURCE.read_bytes()).hexdigest(),
                                'MZV': hashlib.sha256(MZV_SOURCE.read_bytes()).hexdigest()},
              'source_threshold_nonconstant_polynomial': str(source_polynomial),
              'threshold_density_polynomial_from_F11': str(threshold),
              'log_convention': 'Origin L=-log r. Threshold L=-log(1-r); replacing by log(r/(1-r)) changes only power-suppressed terms.',
              'threshold_leading_coefficient': str(sp.Poly(threshold, L).LC())}
    if not args.source_only:
        density = json.loads(DENSITY_SOURCE.read_text())
        endpoint_data = density_endpoint_data(density['expression'])
        assert sp.expand(endpoint_data['threshold_polynomial'] - threshold) == 0
        result['source_sha256']['density'] = hashlib.sha256(DENSITY_SOURCE.read_bytes()).hexdigest()
        reflection = {'definition': 'W11(1-q)=sum q^power H_word(q)*coefficient',
                      'source_sha256': result['source_sha256']['density'],
                      'formula': 'H_w(1-q)=sum_k (-1)^k H_swap(w[:k])(q)*endpoint(w[k:])',
                      'expression': reflected_density(density['expression'])}
        (HERE / 'density-sign-reflected.json').write_text(json.dumps(reflection, indent=2) + '\n')
        result.update({key: str(value) for key, value in endpoint_data.items()})
        result['remainder_convention'] = '|W-P0|<=r*R0(-log r) for0<r<=1/2; |W-P1|<=(1-r)*R1(-log(1-r)) for1/2<=r<1.'
        certify_period_intervals()
        result['period_interval'] = {str(period): [str(value) for value in bounds] for period, bounds in period_intervals.items()}
        result['period_bound_method'] = 'Exact sum through256 plus the integral upper bound1/((p-1)*256^(p-1)); no numeric zeta evaluation.'
        result['origin_certificate'] = origin_fixed_interval_bound(density['expression'])
        result['threshold_certificate'] = threshold_tail_certificate(endpoint_data['threshold_polynomial'], endpoint_data['threshold_remainder_majorant'])
    (HERE / 'density-sign-endpoint.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
