"""Finite monomial and integer checks only. No PDE transport or subdivision."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import hashlib
from bulk import logrows

ROOT = Path(__file__).resolve().parent


def plus(x,y):
    assert len(x) == len(y)
    return tuple(a+b for a,b in zip(x,y))


def times(a,b):
    out = Counter()
    for x,u in a.items():
        for y,v in b.items():
            out[plus(x,y)] += u*v
    return out


def scale(a,n):
    return Counter({k:n*v for k,v in a.items()})


def order(a):
    assert a and min(a.values()) > 0
    least = tuple(map(min,zip(*a)))
    assert a[least] > 0
    return least


def bulk(perm):
    t = [None]*4
    for i,p in enumerate(perm):
        t[p] = Counter({tuple([1]*i + [0]*(3-i)):1})
    S = sum(t,Counter())
    p = [scale(t[1],2)+t[2]+t[3], t[2]+t[3], t[3]]
    q = [scale(S,2)-v for v in p]
    r = [scale(t[0],2)+scale(t[1],2)+t[2], scale(t[0],2)+t[2], scale(t[0],2)]
    D = times(q[2],r[2])+times(p[0],p[1])
    assert times(times(q[0],q[1]),q[2])+times(times(p[0],p[1]),p[2]) == scale(times(S,D),2)
    for i in range(3):
        assert times(r[(i+1)%3],r[(i+2)%3])+times(p[i],q[i]) == D
    powers = [order(v) for v in p+q+r+[D]]
    assert max(sum(k) for v in p+q+r+[D] for k in v) <= 6
    assert all(2*(a[6]+a[7]+a[8]) >= 3*a[9] for a in zip(*powers))
    return list(zip(*powers))


def face(perm):
    t = [None]*3
    for i,p in enumerate(perm):
        t[p] = Counter({tuple([1]*i+[0]*(2-i)):1})
    S = sum(t,Counter())
    assert times(t[1]+t[2],t[0]+t[1]) == times(t[0],t[2])+times(t[1],S)
    powers = [order(v) for v in t+[t[1]+t[2],t[0]+t[1],S]]
    assert all(a[0]+a[4] >= 2*a[5] for a in zip(*powers))


def integer_test():
    system = ROOT/"bulk/system.txt"
    assert hashlib.sha256(system.read_bytes()).hexdigest() == "dd3e599d596b40b880b2509044658846d1c24036d6e55da40d8f77a528ba401b"
    rows = iter(system.read_text().splitlines())
    assert next(rows) == "0 1 10 36 56 62 63"
    data = []
    counts = Counter()
    for level in range(5):
        for _ in range(int(next(rows))):
            target,source,den,*m = map(int,next(rows).split())
            assert len(m) == 9 and 0 < den < 2**51 and max(map(abs,m)) < 2**51
            # The ten independent dlog factors of (7.5).
            op = [-a for a in m[:3]]
            op += [m[i]+m[3+(i+1)%3]+m[3+(i+2)%3]-m[6+i] for i in range(3)]
            op += [-a for a in m[6:]]+[sum(m[6:])-sum(m[3:6])]
            assert max(map(abs,op)) < 2**52
            data.append((m,op))
            counts[target] += 1
    assert max(counts.values()) <= 26
    entries = [list(map(int,row.split())) for row in rows]
    assert len(entries) == 63 and all(abs(n)<2**51 and 0<d<2**51 for n,d in entries)
    worst = 0
    for perm in permutations(range(4)):
        axes = bulk(perm)
        directions = [logrows.resid(perm[:j]) for j in (1,2,3)]
        for m,op in data:
            zs = []
            assert len(directions) == len(axes) == 3
            for direct,coeff in zip(directions,axes):
                assert len(m) == len(direct) == 9 and len(op) == len(coeff) == 10
                z = sum(x*y for x,y in zip(m,direct))
                assert z == -sum(x*y for x,y in zip(op,coeff))
                assert sum(abs(x*y) for x,y in zip(m,direct)) < 2**63
                zs.append(z)
            worst = max(worst,sum(map(abs,zs)))
    assert worst < 2**53
    for perm in permutations(range(3)):
        face(perm)
    log = ROOT/"bulk/log.txt"
    assert logrows.make() == log.read_bytes()
    assert hashlib.sha256(log.read_bytes()).hexdigest() == logrows.DIGEST
    print("24 bulk charts, 6 face charts. Unit factors, powers of W and four-loop rows agree.")
    print(len(data), "four-loop edges, maximum indegree", max(counts.values()),
          "maximum sum of absolute residue numerators", worst)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    integer_test()
