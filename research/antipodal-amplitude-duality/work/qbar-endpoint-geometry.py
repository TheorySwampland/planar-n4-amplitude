"""Exact leading powers in endpoint regions of the finite twistor insertion."""

import json
from pathlib import Path
import sympy as sp


eps, tau, u, v, T = sp.symbols("eps tau u v T")
w = 1-u-v


def leading(expression, path, jacobian=1):
    expression = sp.cancel(expression.subs(tau, path) * jacobian)
    if expression == 0:
        return {"power": None, "coefficient": "0"}
    numerator, denominator = sp.fraction(expression)
    pn, pd = sp.Poly(numerator, eps), sp.Poly(denominator, eps)
    an = min(m[0] for m, _ in pn.terms())
    ad = min(m[0] for m, _ in pd.terms())
    cn = pn.coeff_monomial(eps**an)
    cd = pd.coeff_monomial(eps**ad)
    return {"power": an-ad, "coefficient": str(sp.factor(cn/cd))}


def balances(expression):
    expression = sp.factor(expression)
    answer = set()
    for part in sp.fraction(expression):
        if part == 0:
            continue
        for factor, _ in sp.factor_list(part)[1]:
            terms = [m for m, _ in sp.Poly(factor, eps, tau).terms()]
            for i, j in terms:
                for k, l in terms:
                    if j == l:
                        continue
                    a = sp.Rational(k-i, j-l)
                    values = [m+a*n for m, n in terms]
                    if values.count(min(values)) > 1:
                        answer.add(a)
    return sorted(answer)


def main():
    directory = Path(__file__).resolve().parent
    raw = json.loads((directory / "qbar-endpoint-exact.json").read_text())
    parsed = {key: [sp.sympify(s.replace("^", "**")) for s in values] for key, values in raw.items()}
    tree = sp.factor(eps**2 * sum(a-b for a,b in zip(parsed["ordinary"], parsed["boundary"])) / 2)
    rational = [sp.factor(eps**2*(a-b)) for a,b in zip(parsed["ordinary"],parsed["boundary"])]
    odd = [sp.factor(eps**2*(a+b)) for a,b in zip(parsed["ordinary"],parsed["boundary"])]
    functions = {
        **{f"u{i+1}":x for i,x in enumerate(parsed["u"])},
        **{f"v{i+1}":x for i,x in enumerate(parsed["v"])},
        **{f"even{i+1}":x for i,x in enumerate(rational)},
        **{f"odd{i+1}":x for i,x in enumerate(odd)},
        "tree": tree,
        "triangle1_trace": eps**2*parsed["triangle_trace"][0],
        "triangle2_trace": eps**2*parsed["triangle_trace"][1],
    }
    paths = {f"tau=eps^{a}*T":eps**a*T for a in [-3,-2,-1,0,1,2,3]}
    paths["left_balanced_adjacent"] = eps*(u+v)/v+eps**2*T
    twistors = [sp.Matrix(z) for z in (
        (1,0,0,0),(0,1,0,0),(1,1,u+v,v),
        (1+eps*tau,1-eps+eps**2,u+v+eps*tau,v+eps**2)
    )]
    def twistor(k):
        j,m=(k-1)%4,(k-1)//4
        z=twistors[j]
        return z+sp.Matrix([0,0,m*z[0],m*z[1]])
    def region(k):
        a,b=twistor(k-1),twistor(k)
        return sp.Matrix.hstack(a[2:4,0],b[2:4,0])*sp.Matrix.hstack(a[0:2,0],b[0:2,0]).inv()
    momenta={"p3":(region(4)-region(3)).applyfunc(sp.factor),
             "p4":(region(5)-region(4)).applyfunc(sp.factor)}
    additional_pole=sp.factor(sp.Matrix.hstack(*(twistor(k) for k in [2,3,4,0])).det())
    result = {"exact_tree":str(tree),"region":{},"newton_balance":{}}
    result["additional_prefactor_four_bracket_2340"] = str(additional_pole)
    for name,path in paths.items():
        result["region"][name] = {
            "path":str(path),
            "kinematic":{k:leading(f,path) for k,f in functions.items() if k.startswith(("u","v"))},
            "normalized_prefactor_measure":{
                k:leading(f,path,sp.diff(path,T))
                for k,f in functions.items() if not k.startswith(("u","v"))
            },
            "soft_distance":{
                "1-v1":leading(1-parsed["v"][0],path),
                "1-v4":leading(1-parsed["v"][3],path),
            },
            "momentum":{
                label:[[leading(momentum[i,j],path) for j in range(2)] for i in range(2)]
                for label,momentum in momenta.items()
            },
        }
    for name,f in functions.items():
        result["newton_balance"][name] = [str(a) for a in balances(f)]
    (directory / "qbar-endpoint-geometry.json").write_text(json.dumps(result,indent=2)+"\n")
    for name in ["tau=eps^1*T","tau=eps^-1*T","left_balanced_adjacent","tau=eps^-2*T"]:
        print(name,json.dumps(result["region"][name]["normalized_prefactor_measure"]["tree"]))
    print("Additional prefactor four-bracket:",additional_pole)


if __name__ == "__main__":
    main()
