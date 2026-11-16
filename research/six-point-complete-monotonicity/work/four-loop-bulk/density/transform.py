#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact binary HPL discontinuities with associator branch constants retained.

mu_w(r) = Disc H_w(1/r)/(2*pi*i), upper-minus-lower in the original argument.
The output basis consists of real HPLs H_v(r), including trailing-zero words.
All endpoint periods through weight six reduce exactly to Q[z2,z3,z5].
"""

from collections import defaultdict
from functools import cache
import hashlib
import importlib.util
import itertools
import json
from math import factorial
from pathlib import Path
import time

import sympy as sp

BASE = Path(__file__).resolve().parent
BULK = BASE.parent
WORK = BULK.parent
MZV_SOURCE = WORK/"four-loop-face"/"principal_mzv.py"
spec = importlib.util.spec_from_file_location("density_exact_mzv",MZV_SOURCE)
mzv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mzv)
z2,z3,z5 = sp.symbols("z2 z3 z5")
MAXIMUM = 7


def words(maximum):
    return ["".join(word) for n in range(maximum+1) for word in itertools.product("01",repeat=n)]


def clean(data):
    return {key:coefficient for key,value in data.items()
            if (coefficient:=sp.expand(value))!=0}


@cache
def endpoint(word):
    """Tangentially regularized H_word(1), exact through word length six."""
    if not word:
        return sp.S.One
    if len(word)>6:
        raise ValueError("The exact endpoint table is prepared only through weight six")
    if set(word)=={"0"} or set(word)=={"1"}:
        return sp.S.Zero
    if word[-1]=="0":
        expansion=mzv.shuffle(word[:-1],"0").copy()
        multiplicity=expansion.pop(word)
        return sp.expand(-sum(c*endpoint(w) for w,c in expansion.items())/multiplicity)
    if word[0]=="1":
        expansion=mzv.shuffle("1",word[1:]).copy()
        multiplicity=expansion.pop(word)
        return sp.expand(-sum(c*endpoint(w) for w,c in expansion.items())/multiplicity)
    return mzv.known[mzv.comp(word)]


def multiply(left,right,maximum=MAXIMUM):
    out=defaultdict(lambda:sp.S.Zero)
    for a,ca in left.items():
        for b,cb in right.items():
            if len(a)+len(b)<=maximum:
                out[a+b]+=ca*cb
    return clean(out)


def substitute_letters(series):
    """Noncommutative substitution e0 -> e1-e0, e1 -> e1."""
    out=defaultdict(lambda:sp.S.Zero)
    for word,value in series.items():
        choices=[("0","1") if letter=="0" else ("1",) for letter in word]
        for target in itertools.product(*choices):
            joined="".join(target)
            out[joined]+=(-1)**joined.count("0")*value
    return clean(out)


def inverse(series,maximum=6):
    assert series.get("")==1
    out={"":sp.S.One}
    for word in words(maximum)[1:]:
        value=-sum(series.get(word[:k],0)*out.get(word[k:],0)
                   for k in range(1,len(word)+1))
        if (value:=sp.expand(value))!=0:
            out[word]=value
    assert multiply(series,out,maximum)=={"":1}
    return out


@cache
def transformed_hpl(prefix):
    """Coefficients of H(r;e1-e0,e1) at a given output word."""
    choices=[("0",) if letter=="0" else ("0","1") for letter in prefix]
    sign=(-1)**prefix.count("0")
    return {"".join(word):sign for word in itertools.product(*choices)}


def discontinuities():
    phi=clean({word:endpoint(word) for word in words(6)})
    transformed=substitute_letters(phi)
    inv=inverse(transformed)
    sine={"1"*(2*k+1):(-1)**k*(6*z2)**k/sp.Integer(factorial(2*k+1)) for k in range(4)}
    connection=multiply(multiply(inv,sine),phi)
    result={"":{}}
    for word in words(MAXIMUM)[1:]:
        if word[-1]!="1":
            continue
        out=defaultdict(lambda:sp.S.Zero)
        for k in range(len(word)):
            coefficient=connection.get(word[k:],0)
            if coefficient:
                for real_word,factor in transformed_hpl(word[:k]).items():
                    out[real_word]+=factor*coefficient
        result[word]=clean(out)
    return result,phi,connection


def derivative(function):
    out=defaultdict(lambda:sp.S.Zero)
    for word,coefficient in function.items():
        if word:
            out[word[0],word[1:]]+=coefficient
    return clean(out)


def check_transform(table):
    for word,function in table.items():
        if not word:
            continue
        expected=defaultdict(lambda:sp.S.Zero)
        for tail,c in table[word[1:]].items():
            expected["0",tail]+=(-1 if word[0]=="0" else 1)*c
            if word[0]=="1":expected["1",tail]+=c
        assert derivative(function)==clean(expected),word
    for n in range(1,8):
        assert table["0"*(n-1)+"1"]=={"0"*(n-1):(-1)**(n-1)}
        expected={}
        for k in range((n-1)//2+1):
            coefficient=(-1)**k*(6*z2)**k/sp.Integer(factorial(2*k+1))
            for word in itertools.product("01",repeat=n-2*k-1):
                expected["".join(word)]=coefficient
        assert table["1"*n]==expected
    assert table["011"]=={"":z2,"00":-1,"01":-1}
    assert table["101"]=={"00":-1,"10":-1}


def expression(table,source,pair):
    data=json.loads(source.read_text())
    out=defaultdict(lambda:sp.S.Zero)
    for row in data["expression"]:
        coefficient=sp.sympify(row["coefficient"])
        power=sum(pair)-row["power"]
        assert power>=0
        for word,value in table[row["word"]].items():
            out[power,word]+=coefficient*value
    return [{"power":power,"word":word,"coefficient":str(coefficient)}
            for (power,word),coefficient in sorted(clean(out).items())]


def main():
    start=time.monotonic()
    table,phi,connection=discontinuities()
    check_transform(table)
    period_weights={z2:2,z3:3,z5:5}
    for word,terms in table.items():
        for real_word,value in terms.items():
            for powers,c in sp.Poly(value,z2,z3,z5).terms():
                assert len(real_word)+sum(p*w for p,w in zip(powers,(2,3,5)))==len(word)-1
    endpoint_record={"definition":"Tangentially regularized H_word(1), H0(1)=regH1(1)=0",
                     "MZV_source":str(MZV_SOURCE.relative_to(WORK)),
                     "MZV_source_sha256":hashlib.sha256(MZV_SOURCE.read_bytes()).hexdigest(),
                     "maximum_weight":6,"endpoint":{word:str(endpoint(word)) for word in words(6)}}
    (BASE/"endpoint.json").write_text(json.dumps(endpoint_record,indent=2)+"\n")
    record={
        "definition":"mu_word(r)=[H_word(1/r+i0)-H_word(1/r-i0)]/(2*pi*i)",
        "real_HPL_convention":"H_0(r)=log(r), H_1(r)=-log(1-r), derivative removes first letter",
        "formula":"mu = H(r;e1-e0,e1) * Phi(e1-e0,e1)^(-1) * sin(pi*e1)/pi * Phi(e0,e1)",
        "products":"Noncommutative concatenation; extract the original word coefficient",
        "period_reduction":"pi^2=6*z2; all endpoint MZVs throughweight6 reduced exactly by shuffle/stuffle/duality",
        "maximum_input_weight":7,"maximum_output_weight":6,
        "input_slot_count":len(table),"nonzero_scalar_entries":sum(len(v) for v in table.values()),
        "checks":{"all_differential_recursions":True,"classical_polylogs_through7":True,
                  "all_ones_log_powers_through7_including_pi2":True,"mu011_zeta2_constant":True,
                  "mu101_threshold_constant":True,"homogeneous_period_weight":True},
        "source_sha256":{str(MZV_SOURCE.relative_to(WORK)):hashlib.sha256(MZV_SOURCE.read_bytes()).hexdigest()},
        "connection":{word:str(value) for word,value in sorted(connection.items())},
        "transform":{word:{real_word:str(value) for real_word,value in sorted(terms.items())}
                     for word,terms in table.items()},
    }
    (BASE/"transform.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({key:value for key,value in record.items() if key not in ("connection","transform")}),flush=True)
    for pair,source in [((1,1),WORK/"four-loop-bulk-line"/"hpl.json"),
                        ((2,2),BULK/"recurrence-projection-2-2.json")]:
        rows=expression(table,source,pair)
        output={"pair":list(pair),"density":"W_ij(r)=r^(i+j)*DiscF_ij(1/r)/(2*pi*i)",
                "expression_convention":"sum coefficient*r^power*H_word(r); H_empty=1; 0<r<1",
                "coupling":"E4=euvw[4]/16 in the task coupling a",
                "source":str(source.relative_to(WORK)),"source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
                "transform_sha256":hashlib.sha256((BASE/"transform.json").read_bytes()).hexdigest(),
                "term_count":len(rows),"expression":rows,
                "scope":"Exact density only; no density sign or all-index positivity claimed"}
        (BASE/f"w{pair[0]}{pair[1]}.json").write_text(json.dumps(output,indent=2)+"\n")
        print(json.dumps({key:value for key,value in output.items() if key!="expression"}),flush=True)
    print("seconds",time.monotonic()-start,flush=True)


if __name__=="__main__":main()
