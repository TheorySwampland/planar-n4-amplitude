"""Exact rational-spinor triple-cut target and routing diagnostic.

Conventions: <ij>=det(lambda_i,lambda_j), [ij]=det(tilde_i,tilde_j),
s_ij=<ij>[ji], lambda_-i=lambda_i, tilde_-i=-tilde_i.
Overall amplitude i and cut-measure factors are stripped consistently.
"""

from fractions import Fraction as Q
from pathlib import Path
import json


def determinant(first, second):
    return first[0]*second[1]-first[1]*second[0]


class SpinorPoint:
    def __init__(self, spinor):
        self.spinor = {name:(tuple(map(Q,left)),tuple(map(Q,right)))
                       for name,(left,right) in spinor.items()}
        for name in ("a","b","c"):
            left,right = self.spinor[name]
            self.spinor["-"+name] = (left,tuple(-value for value in right))

    def angle(self, first, second):
        return determinant(self.spinor[first][0],self.spinor[second][0])

    def square(self, first, second):
        return determinant(self.spinor[first][1],self.spinor[second][1])

    def invariant(self, momenta):
        return sum(self.angle(first,second)*self.square(second,first)
                   for index,first in enumerate(momenta) for second in momenta[index+1:])

    def sandwich(self, first, momenta, second):
        return sum(self.angle(first,middle)*self.square(middle,second) for middle in momenta)

    def momentum_sum(self, momenta):
        return tuple(sum(self.spinor[name][0][i]*self.spinor[name][1][j] for name in momenta)
                     for i in range(2) for j in range(2))


def source_form_factor(point):
    """Primary-source expression, with crossed cut legs substituted literally."""
    angle,square,sandwich,invariant = point.angle,point.square,point.sandwich,point.invariant
    i,j,k,l = "-a","-b","-c","3"
    first = sandwich(k,[i,j],l)**3/(invariant([l,i,j])*square(l,i)*square(i,j)*sandwich(k,[l,i],j))
    second = sandwich(i,[j,k],l)**3/(invariant([j,k,l])*square(j,k)*square(k,l)*sandwich(i,[k,l],j))
    third = angle(i,k)**4*invariant([i,j,k,l])**2/(invariant([k,l,i])*angle(k,l)*angle(l,i)*sandwich(k,[l,i],j)*sandwich(i,[k,l],j))
    return first,second,third


def compact_kernel(point):
    angle,square,invariant = point.angle,point.square,point.invariant
    q = ["1","2","3"]
    qij = lambda first,second: point.sandwich(first,q,second)
    qa,qb,qc = (invariant(q+[leg]) for leg in ("a","b","c"))
    form = (
        qij("c","3")**3/(qc*square("3","a")*square("a","b")*qij("c","b")),
        qij("a","3")**3/(qa*square("b","c")*square("c","3")*qij("a","b")),
        angle("a","c")**4*invariant(q)**2/(qb*angle("c","3")*angle("3","a")*qij("c","b")*qij("a","b")),
    )
    amplitude = square("1","2")**3/(square("2","c")*square("c","b")*square("b","a")*square("a","1"))
    first = angle("1","2")*angle("2","3")*angle("3","1")/(angle("a","b")*angle("b","c")*angle("c","3")*angle("3","a"))*amplitude
    factor = angle("2","3")*angle("3","1")/(angle("2","c")*angle("c","b")*angle("b","a")*angle("a","1"))
    return form,(first,)+tuple(factor*term for term in form)


def main():
    spinor = {
        "1":((1,0),(1,0)),"2":((0,1),(0,1)),"3":((1,1),(1,2)),
        "a":((1,2),(Q(1,3),3)),"b":((1,5),(Q(-13,3),-7)),"c":((1,7),(3,4)),
    }
    point = SpinorPoint(spinor)
    assert point.momentum_sum(["1","2","a","b","c"]) == (0,0,0,0)
    assert point.momentum_sum(["-a","-b","-c","3"]) == point.momentum_sum(["1","2","3"])
    form,terms = compact_kernel(point)
    assert form == source_form_factor(point)
    for name in spinor:
        scaled = dict(spinor)
        left,right = scaled[name]
        scaled[name] = (tuple(2*value for value in left),tuple(Q(value)/2 for value in right))
        assert compact_kernel(SpinorPoint(scaled))[1] == terms

    q = ["1","2","3"]
    qa,qb = point.invariant(q+["a"]),point.invariant(q+["b"])
    numerator = point.invariant(q)*point.invariant(["1","2"])*point.invariant(["2","3"])
    # (c-p3)^2 uses a separately crossed p3 label.
    point.spinor["-3"] = (point.spinor["3"][0],tuple(-value for value in point.spinor["3"][1]))
    denominator = point.invariant(["c","2"])*point.invariant(["c","-3"])*point.invariant(["a","b"])
    routing_a,routing_b = numerator/(denominator*qa),numerator/(denominator*qb)
    average = (routing_a+routing_b)/2
    assert average-routing_a == numerator*(qa-qb)/(2*denominator*qa*qb)
    assert average != routing_a and average != routing_b
    record = {
        "scope":"Four-dimensional oriented connected triple-cut rational target; no candidate dual lift is assumed",
        "source":"arXiv:1201.4170v2, equations3.7,3.9,3.10",
        "spinor":{name:[[str(value) for value in left],[str(value) for value in right]] for name,(left,right) in point.spinor.items() if not name.startswith("-")},
        "invariant":{"q2":str(point.invariant(q)),"u":"1/4","v":"1/4","w":"1/2"},
        "cut_conservation":True,"compact_formula_matches_source":True,"little_group_invariance":True,
        "sewn_term":[str(value) for value in terms],"sewn_kernel":str(sum(terms)),
        "routing":{"A=(q+a)^2":str(qa),"B=(q+b)^2":str(qb),
                   "single_a":str(routing_a),"single_b":str(routing_b),"required_average":str(average),
                   "average_minus_single_a":str(average-routing_a)},
    }
    directory = Path(__file__).resolve().parent
    (directory/"triple-cut-kernel.json").write_text(json.dumps(record,indent=2)+"\n")
    print({key:value for key,value in record.items() if key != "spinor"})


if __name__ == "__main__":
    main()
