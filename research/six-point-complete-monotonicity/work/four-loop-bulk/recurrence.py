#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0", "gmpy2>=2.2,<2.3"]
# ///
"""Exact arbitrary fixed-pair projections of the physical four-loop Taylor series.

No finite coefficient box or numerical sign scan is performed. The output for
(I,J) is an exact polynomial-times-HPL function t^(I+J)*sum_n c_(I,J,n)t^n.
All transverse kernels use explicit finite binomial sums, without square roots.
"""

import argparse
from collections import defaultdict
from functools import cache
import hashlib
import importlib.util
import json
from math import comb, factorial
from pathlib import Path
import time

from gmpy2 import mpq
import sympy as sp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
PREPARED = WORK/"four-loop-scan"/"system.json"
EXACT = WORK/"four-loop-scan"/"system-exact.json"
OLD_DERIVE = WORK/"four-loop-bulk-line"/"derive.py"
OLD_PROJECTION = WORK/"four-loop-bulk-line"/"hpl.json"
FACE = WORK/"four-loop-face"/"initial.json"
spec = importlib.util.spec_from_file_location("bulk_line_exact_algebra",OLD_DERIVE)
algebra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(algebra)


@cache
def inverse_root_bernstein(i,j):
    """Coefficients of (1-t)^m in [alpha^i beta^j]/R."""
    if i<0 or j<0:
        return ()
    return tuple(factorial(i+j)//(factorial(m)**2*factorial(i-m)*factorial(j-m))
                 for m in range(min(i,j)+1))


def odd_u(i,j):
    """Ordinary t-polynomial for the y_u radial kernel coefficient."""
    out = defaultdict(int)
    for r in range(i):
        p = i-1-r
        a,b,c = (inverse_root_bernstein(p,j),inverse_root_bernstein(p-1,j),
                 inverse_root_bernstein(p,j-1))
        for m in range(max(len(a),len(b),len(c),0)):
            coefficient = ((a[m] if m<len(a) else 0)-(b[m] if m<len(b) else 0)
                           +(c[m] if m<len(c) else 0))
            assert coefficient>=0
            for k in range(m+1):
                out[r+k] -= coefficient*comb(m,k)*(-1)**k
    return {power:value for power,value in out.items() if value}


def odd_w(i,j):
    """Mixed transverse y_w kernel; its (0,0) term is handled separately."""
    out = defaultdict(int)
    for m in range(1,min(i,j)+1):
        coefficient = 2*factorial(i+j-1)//(factorial(m-1)*factorial(m)*factorial(i-m)*factorial(j-m))
        for k in range(m):
            out[k] += coefficient*comb(m-1,k)*(-1)**k
    return {power:value for power,value in out.items() if value}


def polynomial_integral(function,kernel):
    out = defaultdict(mpq)
    for (power,word,zeta),coefficient in function.items():
        for shift,multiplier in kernel.items():
            for (new_power,new_word),factor in algebra.primitive(power+shift,word).items():
                out[new_power,new_word,zeta] += coefficient*multiplier*factor
    return algebra.clean(out)


def decode(rows):
    out = {}
    for row in rows:
        for (_,_,zeta),coefficient in algebra.constant(row["coefficient"]).items():
            out[row["power"],row["word"],zeta] = coefficient
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--i",type=int,default=2)
    parser.add_argument("--j",type=int,default=2)
    args = parser.parse_args()
    I,J = args.i,args.j
    if min(I,J)<1:
        raise ValueError("The requested bulk pair must have two positive indices")
    start = time.monotonic()
    source = json.loads(PREPARED.read_text())
    exact = json.loads(EXACT.read_text())
    top = source["offset"][8]
    assert top==441 and source["amplitude"]["4"]==[[top,"1"]]
    combination = [
        {"1-u":1,"1-v":1,"1-w":1}, {"w":-1,"yw":1},
        {"u":-1,"yu":-1}, {"v":-1,"yv":-1},
        {"yu":1}, {"yv":1}, {"yw":1},
    ]
    matrix = []
    for factors in combination:
        rows = [defaultdict(mpq) for _ in range(top+1)]
        for letter,factor in factors.items():
            for row,parent,coefficient in source["matrix"][letter]:
                rows[row][parent] += factor*mpq(coefficient)
        matrix.append([[item for item in row.items() if item[1]] for row in rows])
    sectors = [(i,j) for i in range(I+1) for j in range(J+1)]
    sector_index = {ij:k for k,ij in enumerate(sectors)}
    kernel = []
    for di in range(1,I+1):kernel.append((di,0,2,{di-1:1}))
    for dj in range(1,J+1):kernel.append((0,dj,3,{dj-1:1}))
    for di in range(1,I+1):
        for dj in range(1,J+1):
            kernel.extend([(di,dj,4,odd_u(di,dj)),(di,dj,5,odd_u(dj,di)),
                           (di,dj,6,odd_w(di,dj))])
    basis = {}
    statistics = []
    for weight in range(9):
        low = source["offset"][weight]
        high = low+source["dimension"][weight]
        for row in range(low,high):
            lower = {}
            def applied(mode,ij):
                key = mode,ij
                if key not in lower:
                    out = defaultdict(mpq)
                    for parent,factor in matrix[mode][row]:
                        algebra.add_to(out,basis[parent][sector_index[ij]],factor)
                    lower[key] = algebra.clean(out)
                return lower[key]
            result = []
            for i,j in sectors:
                out = defaultdict(mpq)
                if i==j==0 and row<top:
                    algebra.add_to(out,algebra.constant(exact["boundary"][row]["exact"]))
                for mode in (0,1):
                    algebra.add_to(out,algebra.integrate(applied(mode,(i,j)),mode))
                for di,dj,mode,polynomial in kernel:
                    if di<=i and dj<=j:
                        algebra.add_to(out,polynomial_integral(applied(mode,(i-di,j-dj)),polynomial))
                result.append(algebra.clean(out))
            basis[row] = result
        statistics.append({"weight":weight,"state_count":high-low,
                           "rational_monomial_terms":sum(len(f) for row in range(low,high) for f in basis[row]),
                           "seconds":time.monotonic()-start})
        print(json.dumps(statistics[-1]),flush=True)
        basis = {row:value for row,value in basis.items() if row>=low}
    target = basis[top][sector_index[I,J]]
    checks = {}
    if I>=1 and J>=1:
        old = json.loads(OLD_PROJECTION.read_text())
        assert basis[top][sector_index[1,1]] == decode(old["expression"])
        checks["exact_existing_11_projection_identity"] = True
    for n in range(I+J):
        assert algebra.coefficient(target,n)==0,(I,J,n)
    checks["vanishes_below_degree_i_plus_j"] = True
    if (I,J)==(2,2):
        face = next(row["exact"] for row in json.loads(FACE.read_text())["result"]
                    if row["i"]==row["j"]==2)
        assert sp.expand(algebra.coefficient(target,4)-sp.sympify(face))==0
        checks["exact_c220_face_normalization"] = True
    encoded = algebra.encode(target)
    assert all(row["power"]<=I+J and len(row["word"])<=8 for row in encoded)
    record = {
        "target_pair":[I,J],
        "function":f"[alpha^{I} beta^{J}] E4(1-alpha*t,1-beta*t,1-t)=t^{I+J} sum_n c_({I},{J},n)t^n",
        "physical_coupling":"E4=euvw[4]/16; alpha,beta are radial parameters, unrelated to coupling a",
        "unused_constant":"Weight-eight additive constant omitted; every nonconstant transverse sector is unchanged",
        "scope":"Exact fixed-pair generating function and arbitrary-index recurrence; no finite Taylor sign scan or bulk theorem",
        "sector_count":len(sectors),"expression_term_count":len(encoded),
        "maximum_polynomial_power":max(row["power"] for row in encoded),
        "maximum_hpl_word_length":max(len(row["word"]) for row in encoded),
        "checks":checks,"weight_stat":statistics,"expression":encoded,
        "source_sha256":{str(path.relative_to(WORK)):hashlib.sha256(path.read_bytes()).hexdigest()
                         for path in (PREPARED,EXACT,OLD_DERIVE,OLD_PROJECTION,FACE)},
        "seconds":time.monotonic()-start,
    }
    (BASE/f"recurrence-projection-{I}-{J}.json").write_text(json.dumps(record,indent=2)+"\n")
    kernels = {
        "target_rectangle":[I,J],"matrix_combination":combination,
        "unshifted_kernel":[{"mode":0,"kernel":"1/t"},{"mode":1,"kernel":"1/(1-t)"}],
        "transverse_kernel":[{"shift":[di,dj],"mode":mode,
                              "polynomial":{str(power):value for power,value in sorted(polynomial.items())}}
                             for di,dj,mode,polynomial in kernel],
        "generic_inverse_root_formula":"r_ij(t)=sum_m (i+j)!/(m!^2(i-m)!(j-m)!)*(1-t)^m",
        "new_coefficient_values_evaluated":False,
    }
    (BASE/f"recurrence-kernel-{I}-{J}.json").write_text(json.dumps(kernels,indent=2)+"\n")
    print(json.dumps({key:value for key,value in record.items()
                      if key not in ("expression","source_sha256","weight_stat")},indent=2),flush=True)


if __name__=="__main__":main()
