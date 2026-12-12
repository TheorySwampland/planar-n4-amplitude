"""Harmonic-tail envelopes for the pure and first-normal coefficients."""

from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import json
import math
HERE = Path(__file__).resolve().parent
SCALE = 10**35


def zeta():
    n = 1000
    z = {}
    for p in (2, 3, 5, 7):
        s = sum(Q(1, j**p) for j in range(1, n+1))
        lo = s + Q(1, (n+1)**(p-1)*(p-1))
        hi = s + Q(1, n**(p-1)*(p-1))
        z['z'+str(p)] = (Q(lo*SCALE//1, SCALE), Q(hi*SCALE//1+1, SCALE))
    for p in (5, 7):
        s = Q(0)
        h = Q(0)
        for j in range(1, 101):
            s += h/j**p
            h += Q(1, j**3)
        hi = s + z['z3'][1]/((p-1)*100**(p-1))
        z['z'+str(p)+'3'] = (Q(s*SCALE//1, SCALE), Q(hi*SCALE//1+1, SCALE))
    return z


def source():
    z = zeta()
    out = []
    for rows in json.loads((HERE/'line.json').read_text()):
        d = {}
        for p, w, y, v in rows:
            lo, hi = d.get((p, w), (Q(0), Q(0)))
            a = Q(v)
            lo += a*math.prod(z[i][int(a < 0)] for i in y)
            hi += a*math.prod(z[i][int(a > 0)] for i in y)
            d[p, w] = lo, hi
        out.append(d)
    return out


def mul(a, b):
    lo, hi = a
    assert lo >= 0 and hi >= lo
    return (lo if b[0] >= 0 else hi)*b[0], (hi if b[1] >= 0 else lo)*b[1]


class Tail:
    def __init__(self, m):
        self.m = m

    @lru_cache(None)
    def hs(self, w):
        """n [x^n] H_w enclosed by pairs of integers divided by SCALE."""
        assert w and w[-1] == '1'
        if w == '1':
            return [(SCALE, SCALE)]*(self.m+2)
        prev = self.hs(w[1:])
        lo, hi = 0, 0
        out = [(0, 0)]
        for n in range(1, self.m+2):
            a, b = prev[n]
            if w[0] == '0':
                out.append((a//n, (b+n-1)//n))
            else:
                out.append((lo, hi))
                lo += a//n
                hi += (b+n-1)//n
        return out

    @lru_cache(None)
    def span(self, w):
        """Nonnegative interval coefficients in the elementary symmetric basis."""
        m = self.m
        z = len(w)-len(w.lstrip('0'))
        if z:
            s = sum(b for a, b in self.span(w[z:]))
            return [(Q(0), s/m**z)]
        a, b = self.hs(w)[m]
        lo, hi = Q(a, SCALE), Q(b, SCALE)
        if w == '1':
            return [(lo, hi)]
        if w[1] == '1':
            return [(lo, hi)] + self.span(w[1:])
        v = w[1:].lstrip('0')
        r = len(w)-1-len(v)
        s = sum(b for a, b in self.span(v))
        return [(lo, hi + (1+Q(1, m))*s/m**r)]

    def tail(self, rows, shift):
        m = self.m
        r = [Q(0)]*11
        for (p, w), c in rows.items():
            if not w:
                continue
            t = self.span(w)
            assert shift-p in (0, 1)
            for j, (a, b) in enumerate(t):
                if shift == p:
                    r[j] += mul((a, b), c)[0]
                else:
                    r[j] += mul((a*m/(m+1), b), c)[0]
                    if j:
                        r[j-1] += min(0, b*c[0]/m)
        return r

    def coeff(self, rows, shift):
        a = [0]*(self.m+1)
        b = [0]*(self.m+1)
        den = 10**24
        for (p, w), c in rows.items():
            if not w:
                continue
            tab = self.hs(w)
            l = int(c[0]*den//1)
            h = int(c[1]*den//1+1)
            for n in range(1, self.m+1):
                i = n+shift-p
                lo, hi = mul(tab[i], (l, h))
                a[n] += lo//i
                b[n] += (hi+i-1)//i
        return [(Q(x, SCALE*den), Q(y, SCALE*den)) for x, y in zip(a, b)]


def check():
    c, d = source()
    m = 128
    h = Tail(m)
    out = {}
    for j, v in enumerate([c, d]):
        r = h.tail(v, j)
        degree = (9, 7)[j]
        assert min(r[:degree+1]) > 0 and not any(r[degree+1:])
        out['tail'+str(j)] = [int(x*1000//1) for x in r[:degree+1]]
    a = h.coeff(c, 0)
    b = h.coeff(d, 1)
    a[0] = c[0, '']
    assert all(a[j][0] > 0 if j == 1 or j > 41 else a[j][1] < 0 for j in range(1, m))
    assert all(b[j][0] > 0 for j in range(1, m))
    assert all(5*a[j][0]+2*b[j][0] > 0 for j in range(2, 42))
    assert a[41][1] < Q('-0.229') and a[42][0] > Q('0.0169')
    # Lower polynomial, with directed decimal endpoints.
    A = [int(v[0]*1000//1) for v in a[:42]]
    B = [int(v[0]*1000//1) for v in b[:42]]
    assert all(5*A[j]+2*B[j] > 0 for j in range(2, 42))
    out['line'] = A
    out['first'] = B[1:]
    for t in (Q(2), Q(15, 8)):
        p = [A[j]+B[j]*t-(Q(B[1], 2) if j == 2 else B[j-1]) for j in range(2, 42)]
        assert min(p) > 0 and sum(x*j*(j-1) for j, x in enumerate(p, 2)) > B[41]*42*41
        u = t/3
        v = A[0]+A[1]*t+B[1]*t*t/2+3*(sum(x*u**j for j, x in enumerate(p, 2))-B[41]*u**42)
        assert v > (166000 if t == 2 else 12000)
        out['bound'+str(t)] = str(v/1000)
    # A stronger lower model after the mixed proof.
    B = [Q(0)]+[Q(B[j])-Q(7000, j) for j in range(1, 42)]
    assert min(5*A[j]+2*B[j] for j in range(2, 42)) >= 3592
    for t in (Q(2), Q(19, 10)):
        p = [A[j]+B[j]*t-(B[1]/2 if j == 2 else B[j-1]) for j in range(2, 42)]
        assert min(p) > 0 and sum(x*j*(j-1) for j, x in enumerate(p, 2)) > B[41]*42*41
        u = t/3
        v = A[0]+A[1]*t+B[1]*t*t/2+3*(sum(x*u**j for j, x in enumerate(p, 2))-B[41]*u**42)
        assert v > (145000 if t == 2 else 22000)
        out['log_bound'+str(t)] = str(v/1000)
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    check()
