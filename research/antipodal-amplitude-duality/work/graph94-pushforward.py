# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact outer angular reduction for the causally completed graph-94 six-cut."""
from itertools import combinations
from pathlib import Path
import json
import sympy as sp


def main():
    directory=Path(__file__).resolve().parent
    alpha,r,z,sigma,Q=sp.symbols("alpha r z sigma Q",nonzero=True)
    lam=alpha**2/(1+alpha**2)
    chi=r**2/(1+r**2)
    rho=sigma*chi
    eta=((alpha-r)**2+(alpha+r)**2*z**2)/((1+alpha**2)*(1+r**2)*(1+z**2))
    eta_complement=((1+alpha*r)**2+(1-alpha*r)**2*z**2)/((1+alpha**2)*(1+r**2)*(1+z**2))
    assert sp.cancel(eta+eta_complement-1)==0
    centre=lam+(1-2*lam)*chi
    oscillation=2*alpha*r/((1+alpha**2)*(1+r**2))
    cosine=(1-z*z)/(1+z*z)
    assert sp.cancel(eta-centre+oscillation*cosine)==0
    assert sp.cancel(centre**2-oscillation**2-(chi-lam)**2)==0

    # Keep the actual six-cut numerator, normalized by B Q^2 M.
    A=sigma*Q*lam
    C=sigma*Q*(1-lam)
    B=(1-sigma)*Q
    M=rho*Q
    numerator_ratio=((A-C)*M+B*(A-(A+C)*eta))/M
    simple=Q*(alpha**2-1)/(alpha**2+1)+2*B*alpha*(1-z*z)/((1+alpha**2)*r*(1+z*z))
    assert sp.cancel(numerator_ratio-simple)==0

    # Every azimuth letter factors over rational functions of r and alpha.
    ra=(alpha-r)/(alpha+r)
    rb=(1+alpha*r)/(1-alpha*r)
    punctures=[sp.Integer(0),sp.I,-sp.I,sp.I*ra,-sp.I*ra,sp.I*rb,-sp.I*rb]
    allowed=sp.Poly(r*(1+r*r)*(r*r-alpha*alpha)*(1-alpha*alpha*r*r),r,domain=sp.QQ_I.frac_field(alpha))
    differences=[]
    factor_set=set()
    for i,j in combinations(range(len(punctures)),2):
        difference=sp.factor(punctures[i]-punctures[j])
        numerator,denominator=sp.fraction(sp.cancel(difference))
        for expression in (numerator,denominator):
            for factor,power in sp.factor_list(expression,extension=sp.I)[1]:
                if sp.degree(factor,r)>0:
                    polynomial=sp.Poly(factor,r,domain=sp.QQ_I.frac_field(alpha)).monic()
                    assert allowed.rem(polynomial).is_zero
                    factor_set.add(str(polynomial.as_expr()))
        differences.append({"pair":[i,j],"difference":str(difference)})
    for expression in (eta,eta_complement):
        numerator,denominator=sp.fraction(sp.cancel(expression))
        for factor,power in sp.Poly(numerator,z,domain=sp.QQ_I.frac_field(alpha,r)).factor_list()[1]:
            assert factor.degree()==1
    outer_h=[sp.factor(rho),sp.factor(1-rho),sp.factor(1+rho)]
    assert sp.cancel((1-rho)-(1+(1-sigma)*r*r)/(1+r*r))==0

    # The normalized four-dimensional azimuth average of the leading rational
    # numerator/box prefactor is piecewise rational, not a quartic root.
    x,l,A0,B0,C0,Q0=sp.symbols("chi lambda A B C Q",positive=True)
    average=(Q0*(2*l-1)+B0*(l+(1-2*l)*x)/x)/sp.Symbol("Delta")-B0/x
    expected_low=(Q0-2*C0)/(l-x)
    expected_high=(Q0-2*C0)/(x-l)-2*B0/x
    replacements={l:A0/(A0+C0),Q0:A0+B0+C0}
    assert sp.cancel((average.subs("Delta",l-x)-expected_low).subs(replacements,simultaneous=True))==0
    assert sp.cancel((average.subs("Delta",x-l)-expected_high).subs(replacements,simultaneous=True))==0

    result={
        "scope":"Coefficientwise MPL closure of the completed graph94 causal six-cut under dimensional regularization; not a claim about the original isolated seven-cut cycle",
        "external":{"sigma":"(s12+s13)/q2=1-v","lambda":"s12/(s12+s13)","alpha2":"s12/s13=u/w"},
        "physical_domain":"0<sigma,lambda<1; r,z in(0,infinity)",
        "rho":str(rho),"eta":str(eta),"one_minus_eta":str(eta_complement),
        "actual_numerator_over_B_Q2_M":str(sp.factor(simple)),
        "azimuth_puncture":[str(point) for point in punctures],
        "all21_pair_difference":differences,"outer_azimuth_factor":sorted(factor_set),
        "outer_azimuth_alphabet":"r,1+r^2,alpha-r,alpha+r,1-alpha*r,1+alpha*r",
        "outer_h_letter":list(map(str,outer_h)),
        "full_outer_alphabet":"r,1+r^2,alpha-r,alpha+r,1-alpha*r,1+alpha*r,1+(1-sigma)*r^2,1+(1+sigma)*r^2",
        "pole_field":"Q(u,v)(i,sqrt(u/w),sqrt(v),sqrt(2-v)); w=1-u-v",
        "physical_collision":{"eta_zero":"r=alpha,z=0; y=p2; rho=u",
                              "eta_one":"r=1/alpha,z=infinity; y=p3; zero-mass box regular there"},
        "azimuth_discriminant":"(chi-lambda)^2",
        "leading_rational_azimuth_mean":{"chi_below_lambda":"(Q-2*s13)/(lambda-chi)",
                                           "chi_above_lambda":"(Q-2*s13)/(chi-lambda)-2*s23/chi"},
        "epsilon_measure_letters":"r,z,1+r^2,1+z^2",
        "integration_order":["restore and integrate causal zero-mass box k","positive a phase","positive h phase","outer azimuth z","outer polar r"],
        "caution":"No particular finite Laurent coefficient of the whole six-cut is numerically evaluated; closure follows from the exact finite alphabet and endpoint prescription",
    }
    (directory/"graph94-pushforward.json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key not in ("all21_pair_difference",)})


if __name__=="__main__":
    main()
