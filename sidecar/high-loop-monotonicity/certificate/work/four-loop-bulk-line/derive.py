#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0", "gmpy2>=2.2,<2.3"]
# ///
"""Exact four-sector radial HPL restriction for c_(1,1,n) of physical E4.

Use (u,v,w)=(1-a*t,1-b*t,1-t) modulo a^2=b^2=0. Every dlog
kernel uses dt/t, dt/(1-t), or dt. The ab coefficient is t^2 times
sum_n c_(1,1,n)*t^n. Polynomial-times-HPL integration is exact.
"""

from collections import defaultdict
from functools import cache
import hashlib
import json
from pathlib import Path
import re
import time

from gmpy2 import mpq
import sympy as sp

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
PREPARED = WORK/"four-loop-scan"/"system.json"
EXACT = WORK/"four-loop-scan"/"system-exact.json"
LINE = WORK/"four-loop-line"/"hpl.json"
FACE = WORK/"four-loop-face"/"initial.json"
Z = sp.symbols("z2 z3 z5 z7")
ZERO_POWERS = (0,0,0,0)


def parse(text):
    text = re.sub(r"Z\[(\d+)\]",r"z\1",text).replace("^","**")
    value = sp.sympify(text).subs({sp.Symbol("z4"):2*Z[0]**2/5,
                                 sp.Symbol("z6"):8*Z[0]**3/35})
    return sp.Poly(sp.expand(value),*Z)


def constant(text):
    return {(0,"",powers):mpq(int(c.p),int(c.q))
            for powers,c in parse(text).terms() if c}


def add_to(out,function,factor=mpq(1)):
    if not factor:
        return
    for key,value in function.items():
        out[key] += factor*value


def clean(function):
    return {key:value for key,value in function.items() if value}


@cache
def primitive(power,word):
    """Integral from 0 to t of t^power H_word(t) dt; power>=0."""
    out = defaultdict(mpq)
    divisor = power+1
    out[power+1,word] += mpq(1,divisor)
    if not word:
        return dict(out)
    if word[0] == "0":
        for key,value in primitive(power,word[1:]).items():
            out[key] -= value/divisor
    else:
        out[0,"1"+word[1:]] -= mpq(1,divisor)
        for k in range(power+1):
            for key,value in primitive(k,word[1:]).items():
                out[key] += value/divisor
    return clean(out)


@cache
def integrate_term(mode,power,word):
    if mode == 2:
        return primitive(power,word)
    if mode == 0:
        if power:
            return primitive(power-1,word)
        if not word:
            raise ArithmeticError("Uncancelled logarithmic constant at t=0")
        return {(0,"0"+word):mpq(1)}
    out = defaultdict(mpq,{(0,"1"+word):mpq(1)})
    for k in range(power):
        for key,value in primitive(k,word).items():
            out[key] -= value
    return clean(out)


def integrate(function,mode):
    out = defaultdict(mpq)
    for (power,word,zeta),coefficient in function.items():
        for (new_power,new_word),factor in integrate_term(mode,power,word).items():
            out[new_power,new_word,zeta] += coefficient*factor
    return clean(out)


def matrix_apply(row,sector,basis):
    out = defaultdict(mpq)
    for parent,factor in row:
        add_to(out,basis[parent][sector],factor)
    return clean(out)


def polynomial(coefficients):
    return sp.expand(sum(sp.Rational(int(value.numerator),int(value.denominator))
                         *sp.prod(z**p for z,p in zip(Z,powers))
                         for powers,value in coefficients.items()))


def encode(function):
    grouped = defaultdict(lambda:defaultdict(mpq))
    for (power,word,powers),value in function.items():
        grouped[power,word][powers] += value
    return [{"power":power,"word":word,"coefficient":str(polynomial(coefficients))}
            for (power,word),coefficients in sorted(grouped.items()) if any(coefficients.values())]


@cache
def hpl_coefficient(word,n):
    if n < 0:
        return mpq(0)
    if not word:
        return mpq(int(n==0))
    if n==0:
        return mpq(0)
    if word[0]=="0":
        return hpl_coefficient(word[1:],n)/n
    return sum((hpl_coefficient(word[1:],k) for k in range(n)),mpq(0))/n


def coefficient(function,n):
    out = defaultdict(mpq)
    for (power,word,zeta),value in function.items():
        out[zeta] += value*hpl_coefficient(word,n-power)
    return polynomial(clean(out))


def main():
    start = time.monotonic()
    system = json.loads(PREPARED.read_text())
    exact = json.loads(EXACT.read_text())
    top = system["offset"][8]
    assert top==441 and system["amplitude"]["4"]==[[top,"1"]]
    factors = [
        {"1-u":1,"1-v":1,"1-w":1},
        {"w":-1,"yw":1},
        {"u":-1,"yu":-1},
        {"v":-1,"yv":-1},
        {"yu":-2,"yv":-2,"yw":2},
    ]
    matrix = []
    for combination in factors:
        rows = [defaultdict(mpq) for _ in range(top+1)]
        for letter,factor in combination.items():
            for row,parent,value in system["matrix"][letter]:
                rows[row][parent] += factor*mpq(value)
        matrix.append([[item for item in row.items() if item[1]] for row in rows])
    # Sectors are 1,a,b,ab. The unused top additive constant is immaterial.
    basis = {}
    count_by_weight = []
    for weight in range(9):
        low = system["offset"][weight]
        high = low+system["dimension"][weight]
        for row in range(low,high):
            result = []
            for sector in range(4):
                out = defaultdict(mpq)
                if sector==0 and row<top:
                    add_to(out,constant(exact["boundary"][row]["exact"]))
                for mode in (0,1):
                    add_to(out,integrate(matrix_apply(matrix[mode][row],sector,basis),mode))
                if sector in (1,3):
                    add_to(out,integrate(matrix_apply(matrix[2][row],0 if sector==1 else 2,basis),2))
                if sector in (2,3):
                    add_to(out,integrate(matrix_apply(matrix[3][row],0 if sector==2 else 1,basis),2))
                if sector==3:
                    add_to(out,integrate(matrix_apply(matrix[4][row],0,basis),2))
                result.append(clean(out))
            basis[row] = result
        stat = {"weight":weight,"state_count":high-low,
                "terms":sum(len(function) for row in range(low,high) for function in basis[row]),
                "seconds":time.monotonic()-start}
        count_by_weight.append(stat)
        print(json.dumps(stat),flush=True)
        # A coproduct lowers weight by exactly one; retain only this weight.
        basis = {row:function for row,function in basis.items() if row>=low}
    target = basis[top]
    line = json.loads(LINE.read_text())["HPL"]
    expected_line = {}
    for word,value in line.items():
        if word:
            for (_,_,powers),value in constant(value).items():
                expected_line[0,word,powers] = value
    assert target[0] == expected_line, "The zero-transverse physical line must agree exactly"
    assert target[1] == target[2], "Physical u-v symmetry must survive the transverse extraction"
    assert coefficient(target[3],0)==0 and coefficient(target[3],1)==0
    face_first = next(row["exact"] for row in json.loads(FACE.read_text())["result"]
                      if row["i"]==row["j"]==1)
    assert sp.expand(coefficient(target[3],2)-sp.sympify(face_first))==0
    record = {
        "function":"B(t)=[a*b] E4(1-a*t,1-b*t,1-t)=t^2 sum_n c_(1,1,n) t^n",
        "physical_target":"H4(1,1,1-t)=d_t(B(t)/t^2)",
        "coupling":"E4=euvw[4]/16 in the task coupling a; radial parameters named a,b are unrelated",
        "branch":"sqrtDelta=t*sqrt((1-a-b)^2-4*a*b*(1-t)), positive near a=b=0,t>0",
        "kernel_matrix":{"dt/t":factors[0],"dt/(1-t)":factors[1],
                         "a*dt":factors[2],"b*dt":factors[3],"a*b*dt":factors[4]},
        "source_sha256":{str(path.relative_to(WORK)):hashlib.sha256(path.read_bytes()).hexdigest()
                         for path in (PREPARED,EXACT,LINE,FACE)},
        "checks":{"zeroth_sector_exact_line_identity":True,"u_v_symmetry":True,
                  "constant_and_linear_transverse_zero":True,"face_c110_match":True},
        "weight_stat":count_by_weight,
        "expression":encode(target[3]),
        "normalization_coefficient_c110":str(coefficient(target[3],2)),
        "first_bulk_coefficient_c111":str(coefficient(target[3],3)),
        "seconds":time.monotonic()-start,
    }
    (BASE/"hpl.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({key:value for key,value in record.items() if key not in ("expression","source_sha256","weight_stat")},indent=2),flush=True)
    print("Polynomial-times-HPL terms:",len(record["expression"]),flush=True)


if __name__=="__main__":
    main()
