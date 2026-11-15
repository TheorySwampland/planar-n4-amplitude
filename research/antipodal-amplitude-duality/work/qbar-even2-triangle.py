# /// script
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Seek a small single-valued triangle representation of the even2 conic part."""

from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("triangle_q3",HERE/"qbar-triangle-q3.py")
q = module_from_spec(spec)
spec.loader.exec_module(q)
a,b = q.a,q.b


def main():
    source = json.loads((HERE/"qbar-source-assembly.json").read_text())
    target = {tuple(word):F(value,source["common_denominator"])
              for word,value in source["component_log_coefficient"]["even2"]["1"]}
    old_images = [{2:1,8:1,3:-1},{11:1,3:-1,7:-1},{10:1,3:-1},
                  {6:1,9:1,3:-1,7:-1},{12:1,3:-1,7:-1}]
    la = q.letter(a*b)
    lb = q.letter((1-a)*(1-b))
    p3 = q.add((q.li(3,a),1),(q.li(3,b),1),
               (q.mul(la,q.add((q.li(2,a),1),(q.li(2,b),1))),F(-1,2)),
               (q.mul(q.power(la,2),lb),F(-1,12)))
    reflected = q.substitute(p3,[{2:1},{3:1},{0:1},{1:1},{4:1}])
    triangle = q.add((q.li(2,a),2),(q.li(2,b),-2),
                     (q.mul(la,q.letter((1-a)/(1-b))),1))
    old_triangle = q.substitute(triangle,old_images)
    candidates = {
        "P3(a,b)":q.substitute(p3,old_images),
        "P3(1-a,1-b)":q.substitute(reflected,old_images),
        "T2 log(a/b)":q.substitute(q.mul(triangle,q.letter(a/b)),old_images),
        "T2 log[(1-a)/(1-b)]":q.substitute(q.mul(triangle,q.letter((1-a)/(1-b))),old_images),
        "T2 log[x^2 v/(u w)]":q.mul(old_triangle,{(7,):F(2),(2,):F(1),(1,):F(-1),(6,):F(-1)}),
    }
    reduction = json.loads((HERE/"qbar-single-log-even.json").read_text())
    images = {int(index):expr for index,expr in reduction["substitution"].items()}
    conic_letters = {"x+u","vx-w","vx-uw"}
    def conic_part(symbol):
        transformed = q.substitute(symbol,images)
        return {word:value for word,value in transformed.items() if conic_letters.intersection(word)}
    projected = {name:conic_part(symbol) for name,symbol in candidates.items()}
    target_projected = conic_part(target)
    words = sorted(set(target_projected).union(*(set(S) for S in projected.values())))
    matrix = sp.Matrix([[S.get(word,0) for S in projected.values()] for word in words])
    rhs = sp.Matrix([target_projected.get(word,0) for word in words])
    rank = matrix.rank()
    augmented_rank = matrix.row_join(rhs).rank()
    result = {"candidate":list(candidates),"conic_word_count":len(target_projected),
              "candidate_rank":rank,"augmented_rank":augmented_rank,
              "fit_exists":rank == augmented_rank}
    if rank == augmented_rank:
        solution,parameters = matrix.gauss_jordan_solve(rhs)
        solution = solution.subs({parameter:0 for parameter in parameters})
        residual = target
        for coefficient,S in zip(solution,candidates.values()):
            residual = q.add((residual,1),(S,-F(coefficient)))
        transformed = q.substitute(residual,images)
        if any(conic_letters.intersection(word) for word in transformed):
            raise ValueError("Conic fitting residual is nonzero")
        result["coefficient"] = {name:str(value) for name,value in zip(candidates,solution)}
        result["rational_tau_remainder"] = [[list(word),str(value)] for word,value in sorted(transformed.items())]
        result["remainder_old_alphabet"] = [[list(word),str(value)] for word,value in sorted(residual.items())]
        result["remainder_word_count"] = len(transformed)
    (HERE/"qbar-even2-triangle.json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key not in {"rational_tau_remainder","remainder_old_alphabet"}})


if __name__ == "__main__":
    main()
