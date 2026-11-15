# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Extract the finite source's Q3/Q4minus Gram block exactly."""

from collections import Counter
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def load_module(name,path):
    spec=spec_from_file_location(name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


q=load_module("triangle_q3",HERE/"qbar-triangle-q3.py")
q4=load_module("triangle_q4",HERE/"qbar-triangle-q4.py")
a,b=q.a,q.b


def q4minus():
    la=q.letter(a*b)
    lb=q.letter((1-a)*(1-b))
    da=q.letter(a/b)
    db=q.letter((1-a)/(1-b))
    l2m=q.add((q.li(2,a),1),(q.li(2,b),-1))
    l2p=q.add((q.li(2,a),1),(q.li(2,b),1))
    l3cm=q.add((q.li(3,1-a),1),(q.li(3,1-b),-1))
    l3cp=q.add((q.li(3,1-a),1),(q.li(3,1-b),1))
    G=q4.G
    gd=q.add((G((1/a,1/b)),1),(G((1/b,1/a)),-1))
    result=q.add(
        (G((0,0,1/a,1/b)),-1),(G((0,0,1/b,1/a)),1),
        (G((0,1/a,0,1/a)),F(1,2)),(G((0,1/b,0,1/b)),F(-1,2)),
        (G((0,1/b,1/a,1/a)),F(1,2)),(G((0,1/a,1/b,1/b)),F(-1,2)),
        (G((0,1/b,1/a,1/b)),F(1,2)),(G((0,1/a,1/b,1/a)),F(-1,2)),
        (G((0,1/b,1/b,1/a)),F(1,2)),(G((0,1/a,1/a,1/b)),F(-1,2)),
        (q.mul(q.power(la,2),gd),F(1,8)),
        (q.mul(q.mul(la,lb),gd),F(1,4)),
        (q.mul(l2m,l2p),F(-1,4)),
        (q.mul(la,q.add((G((1/a,1/a,1/b)),1),(G((1/b,1/b,1/a)),-1))),F(-1,2)),
        (q.add((q.li(4,1-b),1),(q.li(4,1-a),-1)),F(1,2)),
        (q.add((q.li(4,a),1),(q.li(4,b),-1)),2),
        (q.mul(l2m,q.power(db,2)),F(1,16)),
        (q.mul(da,q.power(lb,3)),F(1,48)),
        (q.mul(q.mul(l2m,la),lb),F(-1,12)),
        (q.mul(q.mul(l2p,db),lb),F(1,8)),
        (q.mul(l3cm,lb),F(1,4)),
        (q.mul(l2m,q.power(lb,2)),F(1,16)),
        (q.mul(l3cp,db),F(1,4)),
        (q.mul(db,q.power(la,3)),F(1,24)),
        (q.mul(q.mul(db,q.power(la,2)),lb),F(1,48)),
        (q.mul(q.mul(db,la),q.power(lb,2)),F(1,8)),
        (q.mul(q.mul(q.power(db,2),da),lb),F(1,16)),
    )
    if q.substitute(result,[{1:1},{0:1},{3:1},{2:1},{4:1}]) != q.add((result,-1)):
        raise ValueError("Q4minus parity is not odd")
    return result


def serialize(symbol):
    return [[list(word),str(value)] for word,value in sorted(symbol.items())]


def main():
    data=json.loads((HERE/"qbar-source-assembly.json").read_text())
    d3=json.loads((HERE/"qbar-triangle-q3.json").read_text())
    d4=json.loads((HERE/"qbar-triangle-q4.json").read_text())
    old_images=[
        {2:1,8:1,3:-1},{11:1,3:-1,7:-1},{10:1,3:-1},
        {6:1,9:1,3:-1,7:-1},{12:1,3:-1,7:-1},
    ]
    Q3=q.substitute({tuple(word):F(value) for word,value in d3["q3_symbol"]},old_images)
    Q4m=q4minus()
    Q4m_old=q.substitute(Q4m,old_images)
    gram3={word:value for word,value in Q3.items() if 12 in word}
    pivot=next(iter(gram3))
    tail_m={word[:-1]:value for word,value in Q4m_old.items() if word[-1]==12}
    gram_coefficient=tail_m.get(pivot,0)/gram3[pivot]
    if any(12 in word for word in q.add((tail_m,1),(Q3,-gram_coefficient))):
        raise ValueError("Q4minus final-Gram tail has an extra Gram component")
    sources={
        name:{tuple(word):F(value,data["common_denominator"])
              for word,value in coefficients["0"]}
        for name,coefficients in data["component_log_coefficient"].items()
    }
    output={
        "scope":"Regulator-free finite weight4 source Gram normal form, at maximal symbol",
        "q4minus_source":"Chavez-Duhr arXiv:1209.2722v1 equation87; positiveweight constants omitted",
        "q4minus_alphabet":d3["q3_alphabet"],
        "q4minus_symbol":serialize(Q4m),
        "q4minus_final_gram_q3_coefficient":str(gram_coefficient),
        "old_alphabet":data["basis"],"component":{},
    }
    for name,target in sources.items():
        raw_tails={}
        for last in sorted({word[-1] for word in target}):
            tail={word[:-1]:value for word,value in target.items() if word[-1]==last and 12 in word[:-1]}
            coefficient=tail.get(pivot,0)/gram3[pivot]
            if q.add((tail,1),(gram3,-coefficient)):
                raise ValueError(f"Extra Gram-dependent differential tail in {name}:{last}")
            if coefficient:
                raw_tails[last]=coefficient
        q4_coefficient=raw_tails.get(12,F(0))/gram_coefficient if gram_coefficient else F(0)
        remainder=q.add((target,1),(Q4m_old,-q4_coefficient))
        log_vector={}
        for last in sorted({word[-1] for word in remainder}):
            tail={word[:-1]:value for word,value in remainder.items() if word[-1]==last and 12 in word[:-1]}
            coefficient=tail.get(pivot,0)/gram3[pivot]
            if q.add((tail,1),(gram3,-coefficient)):
                raise ValueError(f"Q4 subtraction created new Gram tail in {name}")
            if coefficient:
                log_vector[(last,)]=coefficient
        if (12,) in log_vector:
            raise ValueError("Gram logarithm was not removed before the Q3 product")
        product=q.mul(Q3,log_vector)
        residual=q.add((remainder,1),(product,-1))
        if any(12 in word[:-1] for word in residual):
            raise ValueError(f"Gram survives before final position in {name}")
        gram_tail={word[:-1]:value for word,value in residual.items() if word[-1]==12}
        if any(12 in word for word in gram_tail):
            raise ValueError("Residual Gram tail still contains Gram")
        if q.add((residual,1),(product,1),(Q4m_old,q4_coefficient)) != target:
            raise ValueError("Finite-source normal form failed exact reconstruction")
        output["component"][name]={
            "input_words":len(target),"original_q3_gram_tail_coefficient":{str(k):str(v) for k,v in raw_tails.items()},
            "q4minus_coefficient":str(q4_coefficient),"q3_log_factor":serialize(log_vector),
            "residual_words":len(residual),"residual_symbol":serialize(residual),
            "residual_final_gram_tail":serialize(gram_tail),"gram_tail_words":len(gram_tail),
            "reconstruction":True,
        }
    W4={tuple(word):F(value) for word,value in d4["w4_old_symbol"]}
    even_sum=q.add((sources["even1"],1),(sources["even4"],1),(W4,-2))
    if any(12 in word for word in even_sum):
        raise ValueError("Even sum retains Gram after 2W4 subtraction")
    output["even_sum_gram_free"]={"definition":"E1_0+E4_0-2W4","symbol":serialize(even_sum),"word_count":len(even_sum)}
    (HERE/"qbar-finite-gram.json").write_text(json.dumps(output,indent=2)+"\n")
    print({"q4minus_words":len(Q4m),"q4minus_final_gram_q3":str(gram_coefficient),
           "component":{name:{k:item[k] for k in ("input_words","q4minus_coefficient","residual_words","gram_tail_words")}
                        for name,item in output["component"].items()},
           "even_sum_words":len(even_sum)})


if __name__=="__main__":
    main()
