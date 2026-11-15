# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Prove three additional logarithmic identities in the shared 17/18 field."""

from pathlib import Path
import json

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    data = json.loads((directory/"qbar-fiber-metadata.json").read_text())
    u,v,t = sp.symbols("u v t")
    names = {"u":u,"v":v}
    parse = lambda value: sp.sympify(value,locals=names)
    q = parse(data["parameter"]["q"])
    s17 = parse(data["polynomial"]["17"]["S"]["expression"])
    s18 = parse(data["polynomial"]["18"]["S"]["expression"])
    shared = data["shared_quadratic_extension"]
    a = parse(shared["A"]["expression"])
    b = parse(shared["B"]["expression"])
    domain = sp.QQ.frac_field(u,v)
    polynomial = sp.Poly(t*t-s17*t-q,t,domain=domain)
    def poly(expression):
        return sp.Poly(expression,t,domain=domain).rem(polynomial)
    def multiply(*factors):
        result = poly(1)
        for factor in factors:
            result = (result*factor).rem(polynomial)
        return result
    alpha,beta = poly(t),poly(a+b*t)
    p17,p18 = 1+s17-q,1+s18-q
    r17,r18 = u*u+u*s17-q,u*u+u*s18-q
    records = (
        ("R1", "-A17-3*A18+2*B17+6*B18",
         multiply(*([alpha+poly(1)]*2+[beta+poly(1)]*6)),
         multiply(alpha,*([beta]*3)), p17*p18**3/q**2,
         "-2*Q+P17+3*P18"),
        ("R4", "-4*A17+2*B17+6*C17",
         multiply(*([alpha+poly(1)]*2+[alpha+poly(u)]*6)),
         multiply(*([alpha]*4)), p17*r17**3/q**2,
         "-2*Q+P17+3*R17"),
        ("R5", "A17-A18-2*B17+2*C18",
         multiply(alpha,*([beta+poly(u)]*2)),
         multiply(beta,*([alpha+poly(1)]*2)), r18/p17,
         "R18-P17"),
    )
    output = {"scope":"Exact multiplicative relations, modulo nonzero constant logarithms",
              "field":"Q(u,v)[t]/(t^2-S17*t-q)","relation":{}}
    for name,left,numerator,denominator,right,logright in records:
        expected = multiply(poly(sp.cancel(right)),denominator)
        sign = 1 if (numerator-expected).is_zero else -1
        assert (numerator-sign*expected).is_zero, name
        result = {"log_left":left,"log_right":logright,
                  "rational_product":str(sp.factor(sign*right)),
                  "constant_sign":sign,"exact_remainder_zero":True}
        output["relation"][name] = result
        print(name,result)
    (directory/"qbar-shared-fiber-relation.json").write_text(json.dumps(output,indent=2)+"\n")


if __name__ == "__main__":
    main()
