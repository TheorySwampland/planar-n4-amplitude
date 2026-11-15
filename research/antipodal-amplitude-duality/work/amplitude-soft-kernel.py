# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Nearest-pole reduction of the one-gluon correlated OPE sector.

Published ancillary expressions are parsed as data, not executed.
This does not equate the sector with the complete amplitude at every loop.
"""

import hashlib
import json
from pathlib import Path
import re

import sympy as sp
from sympy.parsing.mathematica import parse_mathematica


def main():
    directory = Path(__file__).resolve().parent
    source = directory/"source/arxiv-1310.5735v2"
    text = (source/"MHV_full.m").read_text()
    x,y,ell = sp.symbols("x y ell", positive=True)
    tau,sigma,ht,hs = sp.symbols("tau sigma hat_tau hat_sigma", real=True)
    z = sp.symbols("z")

    def h_leading(n,loop):
        match = re.search(r"h\["+str(n)+r",\s*"+str(loop)+r"\]\s*=\s*(.*?)(?=\nh\[|\Z)", text, re.S)
        assert match is not None
        expression = match.group(1).strip().rstrip(";")
        def hpl(item):
            indices = [int(value.strip()) for value in item.group(1).split(",")]
            assert all(value > 0 for value in indices)
            return "(-x)" if len(indices)==1 else "0"
        expression = re.sub(r"HPL\[\{([^}]+)\},\s*-x\]",hpl,expression)
        assert "HPL" not in expression
        expression = expression.replace("Log[x]","ell")
        result = parse_mathematica(expression)
        result = result.subs({sp.Symbol("x"):y*y,sp.Symbol("ell"):ell})
        return sp.expand(result).coeff(y,1).subs(ell,-2*hs)

    h01,h02,h12 = h_leading(0,1),h_leading(0,2),h_leading(1,2)
    assert sp.expand(h01+2*hs+1)==0
    assert sp.expand(h12-4*(1+hs))==0
    one = sp.expand(2*h01)
    two_raw = sp.expand(2*(h02+ht*h12))
    two_bds = sp.Rational(2,3)*sp.pi**2*(2*hs+1)
    two_remainder = sp.expand(two_raw-two_bds)
    correlated = sp.expand(two_remainder.subs({ht:tau+sigma,hs:tau-sigma}))
    assert sp.expand(correlated-(8*(tau*tau-sigma*sigma)+16*tau+12-sp.Rational(2,3)*sp.pi**2))==0

    # Local one-loop measure and anomalous energy at u=i/2.
    measure = -sp.pi/((sp.I*z+z*z)*sp.I*sp.sinh(sp.pi*z))
    local_measure = sp.series(measure,z,0,1).removeO()
    local_measure = local_measure.coeff(z,-2)/z**2+local_measure.coeff(z,-1)/z
    assert sp.simplify(local_measure-(z**-2+sp.I*z**-1))==0
    residue = sp.residue(measure*sp.exp(2*sp.I*z*hs),z,0)
    assert sp.simplify(residue-sp.I*(2*hs+1))==0
    # gamma_1(i/2)=2 and gamma_1'(i/2)=2i follow from psi recurrences.
    gamma_at_pole = 2*(sp.polygamma(0,1)+sp.polygamma(0,2)-2*sp.polygamma(0,1))
    gamma_derivative = 2*sp.I*(sp.polygamma(1,1)-sp.polygamma(1,2))
    assert sp.simplify(gamma_at_pole-2)==0
    assert sp.simplify(gamma_derivative-2*sp.I)==0

    record = {
        "scope":"One-gluon leading-twist sector only; full higher-twist uniformity is not assumed",
        "source":"https://arxiv.org/html/1310.5735v2, equations (14)–(23), (37)–(38), anc/MHV_full.m",
        "hash":{name:hashlib.sha256((source/name).read_bytes()).hexdigest()
                for name in ("source.tar","WL_OPE07.tex","MHV_full.m")},
        "coordinate":"hat_tau=tau+sigma, hat_sigma=tau-sigma, phi=0, T=exp(-tau)",
        "coupling":"g^2=lambda/(4*pi)^2",
        "h_leading":{"h01":str(h01),"h02":str(h02),"h12":str(h12)},
        "coefficient_of_g2_T2_in_r":str(one.subs(hs,tau-sigma)),
        "coefficient_of_g4_T2_in_r":str(two_raw),
        "coefficient_of_g4_T2_in_R":str(correlated),
        "all_loop_highest_hat_tau_term":"-2^L*(-hat_tau)^(L-1)/(L-1)!*(2*hat_sigma+L)*T^2",
        "pole_k_power":"T^(2*k+2)*exp(2*k*sigma), k=0,1,...",
        "exact_checks":True,
    }
    (directory/"amplitude-soft-kernel.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps(record,indent=2))


if __name__=="__main__":
    main()
