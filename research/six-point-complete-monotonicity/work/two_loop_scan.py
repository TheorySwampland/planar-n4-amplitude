#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["mpmath>=1.3,<1.4"]
# ///
"""Bivariate Taylor-jet exploration of the specified two-loop amplitude.

GSVV arXiv:1006.5703v2, eqs. (2)-(6), restricted to the real region P.
Jets use u=u0*(1-s), v=v0*(1-t); positive coefficients are the CM signs.
The algorithm uses exact truncated-series recurrences at arbitrary precision,
not finite differences. This is exploratory numerical evidence, not intervals.
"""

import argparse
import json
import time
from pathlib import Path

from mpmath import mp


class Algebra:
    def __init__(self, order):
        self.order = order
        self.keys = [(i, d-i) for d in range(order+1) for i in range(d+1)]
        self.index = {k: i for i, k in enumerate(self.keys)}
        self.degree = [sum(k) for k in self.keys]
        self.splits = [
            [(self.index[p, q], self.index[i-p, j-q])
             for p in range(i+1) for q in range(j+1)]
            for i, j in self.keys
        ]

    def constant(self, value):
        return Jet(self, [mp.mpf(value)] + [mp.mpf(0)]*(len(self.keys)-1))

    def variable(self, center, axis):
        result = self.constant(center)
        result.c[self.index[(1, 0) if axis == 0 else (0, 1)]] = -mp.mpf(center)
        return result


class Jet:
    def __init__(self, alg, coefficients):
        self.alg, self.c = alg, coefficients

    def __add__(self, other):
        if not isinstance(other, Jet):
            other = self.alg.constant(other)
        return Jet(self.alg, [a+b for a, b in zip(self.c, other.c)])

    __radd__ = __add__

    def __neg__(self):
        return Jet(self.alg, [-a for a in self.c])

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.alg, [a*other for a in self.c])
        return Jet(self.alg, [
            mp.fsum(self.c[i]*other.c[j] for i, j in pairs
                    if self.c[i] and other.c[j])
            for pairs in self.alg.splits
        ])

    __rmul__ = __mul__

    def inverse(self):
        out = [1/self.c[0]]
        for k in range(1, len(self.c)):
            out.append(-mp.fsum(self.c[i]*out[j]
                                for i, j in self.alg.splits[k] if i)/self.c[0])
        return Jet(self.alg, out)

    def __truediv__(self, other):
        return self * (other.inverse() if isinstance(other, Jet) else 1/mp.mpf(other))

    def __rtruediv__(self, other):
        return self.inverse()*other

    def __pow__(self, exponent):
        if exponent == 0:
            return self.alg.constant(1)
        if exponent < 0:
            return self.inverse()**(-exponent)
        half = self**(exponent//2)
        return half*half*(self if exponent % 2 else 1)

    def euler(self):
        return Jet(self.alg, [d*a for d, a in zip(self.alg.degree, self.c)])

    def inverse_euler(self, constant):
        return Jet(self.alg, [constant] + [self.c[k]/self.alg.degree[k]
                                          for k in range(1, len(self.c))])

    def log(self):
        return (self.euler()/self).inverse_euler(mp.log(self.c[0]))

    def sqrt(self):
        out = [mp.sqrt(self.c[0])]
        for k in range(1, len(self.c)):
            out.append((self.c[k] - mp.fsum(out[i]*out[j]
                        for i, j in self.alg.splits[k] if i and j))/(2*out[0]))
        return Jet(self.alg, out)

    def polylogs(self, maximum=4):
        result = [None, -(1-self).log()]
        log_derivative = self.euler()/self
        for n in range(2, maximum+1):
            result.append((result[-1]*log_derivative).inverse_euler(
                mp.polylog(n, self.c[0])))
        return result


def amplitude2(u, v, w):
    """Return (E2, R2, h2), with h2=[a²] log E, in the prescribed convention."""
    xyz = (u, v, w)
    delta = (1-u-v-w)**2 - 4*u*v*w
    # This stable form of x+ avoids subtracting nearly equal positive numbers.
    xminus = (u+v+w-1-delta.sqrt())/(2*u*v*w)
    xplus = 1/(u*v*w*xminus)
    j = (xminus/xplus).log()/2
    lsum = u.alg.constant(0)
    li2sum = u.alg.constant(0)
    li4sum = u.alg.constant(0)
    for x in xyz:
        xp, xm = x*xplus, x*xminus
        pp, pm = xp.polylogs(), xm.polylogs()
        ip, im = (1/xp).polylogs(), (1/xm).polylogs()
        logproduct = (xp*xm).log()
        l4 = logproduct**4/384
        for m in range(4):
            n = 4-m
            ell = (pp[n]+pm[n]-(-1)**n*(ip[n]+im[n]))/2
            l4 += (-1)**m * logproduct**m * ell/(2**m*mp.factorial(m))
        lsum += l4
        p = (1-1/x).polylogs()
        li2sum += p[2]
        li4sum += p[4]
    r2 = lsum-li4sum/2-li2sum**2/8+j**4/24+mp.pi**2*j**2/12+mp.pi**4/72
    e2 = lsum-li4sum/2+j**4/24+mp.pi**2*j**2/12+mp.pi**4/72-mp.zeta(2)*li2sum/2
    return e2, r2, e2-li2sum**2/8


def point_record(point, order, pair, digits):
    mp.dps = digits
    xyz = [mp.mpf(x) for x in point]
    delta = (1-sum(xyz))**2-4*mp.fprod(xyz)
    if not (all(x > 0 for x in xyz) and sum(xyz) < 1 and delta > 0):
        raise ValueError(f"Point is outside P: {point}")
    alg = Algebra(order)
    jets = [alg.constant(x) for x in xyz]
    for axis, coordinate in enumerate(pair):
        jets[coordinate] = alg.variable(xyz[coordinate], axis)
    start = time.monotonic()
    e2, r2, h2 = amplitude2(*jets)
    lowest = min(range(len(e2.c)), key=lambda k: e2.c[k])
    negative = [{"degree": alg.keys[k], "value": mp.nstr(a, 30)}
                for k, a in enumerate(e2.c) if a < 0]
    return {
        "point": point, "pair": pair, "order": order, "digits": digits,
        "delta": mp.nstr(delta, 20), "seconds": time.monotonic()-start,
        "E2": mp.nstr(e2.c[0], 40), "R2": mp.nstr(r2.c[0], 40),
        "coefficient_count": len(e2.c), "negative": negative,
        "h2": mp.nstr(h2.c[0], 40),
        "h2_negative": [{"degree": alg.keys[k], "value": mp.nstr(a, 30)}
                        for k, a in enumerate(h2.c) if a < 0],
        "minimum": {"degree": alg.keys[lowest], "value": mp.nstr(e2.c[lowest], 30)},
        "coefficient": [{"degree": key, "value": mp.nstr(a, 40),
                         "h2_value": mp.nstr(b, 40)}
                        for key, a, b in zip(alg.keys, e2.c, h2.c)]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=12)
    parser.add_argument("--digits", type=int, default=80)
    parser.add_argument("--point", nargs=3, action="append")
    parser.add_argument("--pair", nargs=2, type=int, default=[0, 1])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    points = args.point or [["0.1", "0.1", "0.1"]]
    result = []
    for point in points:
        record = point_record(point, args.order, args.pair, args.digits)
        result.append(record)
        print(json.dumps({k: v for k, v in record.items() if k != "coefficient"}), flush=True)
        if args.output:
            args.output.write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
