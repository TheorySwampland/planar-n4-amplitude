# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Newton balances of the exact active-letter zero divisors and tree poles."""

from fractions import Fraction
from pathlib import Path
import json
import sympy as sp

u,v,eps,tau,eta=sp.symbols("u v eps tau eta")


def balances(expression,variable):
    numerator=sp.fraction(sp.cancel(expression))[0]
    support=[monomial for monomial,coefficient in sp.Poly(numerator,eps,variable).terms() if coefficient!=0]
    candidate=set()
    for m,n in support:
        for p,q in support:
            if n!=q:
                candidate.add(Fraction(p-m,n-q))
    result=[]
    for value in sorted(candidate):
        weights=[Fraction(m)+value*n for m,n in support]
        if weights.count(min(weights))>1:
            result.append(str(value))
    return result


def main():
    directory=Path(__file__).resolve().parent
    raw=json.loads((directory/"qbar-left-remainder-divisor.json").read_text())
    root_raw=json.loads((directory/"qbar-left-remainder-root-divisor.json").read_text())
    raw=list(dict.fromkeys(raw+root_raw))
    expressions=[sp.sympify(expression.replace("^","**"),locals={"u":u,"v":v,"eps":eps,"tau":tau}) for expression in raw]
    records=[]
    for expression in expressions:
        shifted=sp.cancel(expression.subs(tau,eps*(u+v)/v+eta))
        records.append({"divisor":str(expression),"unshifted_balance":balances(expression,tau),
                        "shifted_balance":balances(shifted,eta)})
    tree=sp.sympify(json.loads((directory/"qbar-endpoint-geometry.json").read_text())["exact_tree"],
                    locals={"u":u,"v":v,"eps":eps,"tau":tau})
    denominator=sp.factor_list(sp.denom(tree),tau,eps,u,v)[1]
    tree_factors=[{"factor":str(factor),"power":power} for factor,power in denominator]
    channel=eps*(u+v)-tau*v
    residue=sp.factor(sp.limit((tau-eps*(u+v)/v)*tree,tau,eps*(u+v)/v))
    result={"divisor_count":len(records),"divisor":records,"tree_denominator":tree_factors,
            "tree_physical_channel_residue":str(residue),
            "tree_residue_soft_limit":str(sp.limit(residue,eps,0))}
    (directory/"qbar-left-remainder-balance.json").write_text(json.dumps(result,indent=2)+"\n")
    print("Unshifted balances:",sorted({value for row in records for value in row["unshifted_balance"]},key=Fraction))
    print("Shifted balances:",sorted({value for row in records for value in row["shifted_balance"]},key=Fraction))
    print("Tree denominator:",tree_factors)
    print("Physical residue:",residue,"; soft limit:",sp.limit(residue,eps,0))


if __name__=="__main__":
    main()
