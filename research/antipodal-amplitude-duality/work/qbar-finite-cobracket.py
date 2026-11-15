# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Formal delta22 obstruction and wedge decomposition for a finite source sum."""

from collections import defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import json

import sympy as sp

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("triangle_q3",HERE/"qbar-triangle-q3.py")
q=module_from_spec(spec)
spec.loader.exec_module(q)


def delta22(symbol):
    result=defaultdict(F)
    for (a,b,c,d),value in symbol.items():
        if a==b or c==d:
            continue
        first=tuple(sorted((a,b)))
        second=tuple(sorted((c,d)))
        if first==second:
            continue
        sign=(1 if (a,b)==first else -1)*(1 if (c,d)==second else -1)
        sign*=1 if first<second else -1
        result[tuple(sorted((first,second)))]+=sign*value
    return {word:value for word,value in result.items() if value}


def decompose(tensor):
    pairs=sorted({pair for word in tensor for pair in word})
    index={pair:i for i,pair in enumerate(pairs)}
    matrix=sp.zeros(len(pairs))
    for (first,second),value in tensor.items():
        i,j=index[first],index[second]
        matrix[i,j]=value
        matrix[j,i]=-value
    original=matrix.copy()
    terms=[]
    while any(matrix):
        support=[sum(value!=0 for value in matrix.row(i)) for i in range(matrix.rows)]
        i,j=min(
            ((i,j) for i in range(matrix.rows) for j in range(i+1,matrix.cols) if matrix[i,j]),
            key=lambda ij:(support[ij[0]]+support[ij[1]],abs(matrix[ij[0],ij[1]]),ij),
        )
        pivot=matrix[i,j]
        left=matrix[:,i]/pivot
        right=matrix[:,j]
        matrix-=left*right.T-right*left.T
        terms.append((left,right))
    reconstruction=sp.zeros(len(pairs))
    for left,right in terms:
        reconstruction+=left*right.T-right*left.T
    if reconstruction!=original:
        raise ValueError("Wedge factorization failed exact reconstruction")
    rank=original.rank()
    if rank!=2*len(terms):
        raise ValueError("Wedge count does not attain the alternating rank")
    def vector(v):
        return [[list(pairs[i]),str(value)] for i,value in enumerate(v) if value]
    return {
        "pair_basis":[list(pair) for pair in pairs],"alternating_rank":rank,
        "minimal_formal_wedge_count":len(terms),
        "wedge_factorization":[{"left":vector(left),"right":vector(right)} for left,right in terms],
        "reconstruction":True,
    }


def main():
    source=json.loads((HERE/"qbar-finite-gram.json").read_text())
    alphabet=json.loads((HERE/"qbar-finite-even.json").read_text())
    original={tuple(word):F(value) for word,value in source["even_sum_gram_free"]["symbol"]}
    images={int(index):{letter:F(exponent) for letter,exponent in image.items()}
            for index,image in alphabet["substitution"].items()}
    symbol=q.substitute(original,images)
    conic_letters={"x+u","vx-w","vx-uw"}
    full=delta22(symbol)
    conic={word:value for word,value in full.items() if any(conic_letters.intersection(pair) for pair in word)}
    result={
        "scope":"Formal pair-wedge cobracket of E1_0+E4_0-2W4; no physical cyclic projection applied",
        "normalization":"delta22(a b c d)=(a wedge b) wedge(c wedge d), canonical unordered pairs",
        "extended_tau_alphabet":sorted({letter for word in symbol for letter in word}),
        "symbol_word_count":len(symbol),
        "conic_symbol_word_count":sum(bool(conic_letters.intersection(word)) for word in symbol),
        "conic_letter":sorted(conic_letters),"sector":{},
    }
    for name,tensor in (("full",full),("conic_projection",conic)):
        sector=decompose(tensor)
        sector["cobracket"]=[[[list(pair) for pair in word],str(value)] for word,value in sorted(tensor.items())]
        sector["nonzero_cobracket_count"]=len(tensor)
        result["sector"][name]=sector
    (HERE/"qbar-finite-cobracket.json").write_text(json.dumps(result,indent=2)+"\n")
    print({"symbol_words":len(symbol),"conic_words":result["conic_symbol_word_count"],
           "sector":{name:{key:sector[key] for key in
                     ("nonzero_cobracket_count","alternating_rank","minimal_formal_wedge_count")}
                     for name,sector in result["sector"].items()}})


if __name__=="__main__":
    main()
