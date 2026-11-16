# /// script
# dependencies = ["sympy==1.14.0", "mpmath==1.3.0"]
# ///
"""Positive-energy one-mass-box double cut and its q-channel pushforward."""
from pathlib import Path
import json
import sympy as sp
import mpmath as mp


def main():
    directory=Path(__file__).resolve().parent
    M,Q,s,t,rho,x,T,xi,eps=sp.symbols("M Q s t rho x T xi eps")
    A=M-t
    B=M-s
    assert sp.expand(A*B-M*(M-s-t)-s*t)==0
    angular_xi=s*t/(A*B)
    assert sp.cancel(1-angular_xi-M*(M-s-t)/(A*B))==0

    # An independent exact six-dimensional angular evaluation fixes the
    # normalization of the two-lightlike-denominator formula.
    k=1-2*xi
    first=(1-k)*(-(k+1)+2*sp.log(2/(1-k)))
    second=(1+k)*(1-k)
    angular_six=sp.simplify(4*sp.pi**2*(first+second)/(1-k*k))
    expected_six=-4*sp.pi**2*sp.log(xi)/(1-xi)
    assert sp.simplify(sp.expand_log(angular_six-expected_six,force=True))==0

    alpha=(1-rho)**2/rho
    xi_x=sp.factor(alpha*x*(1-x)/(1+alpha*x*(1-x)))
    assert sp.cancel(1+alpha*x*(1-x)-(rho+(1-rho)*x)*(1-(1-rho)*x)/rho)==0
    transform=(rho+(1-rho)*x)/(1-(1-rho)*x)
    inverse=(T-rho)/((1-rho)*(1+T))
    assert sp.cancel(transform.subs(x,inverse)-T)==0
    assert sp.cancel(transform.subs(x,1-x)-1/transform)==0
    assert sp.cancel(xi_x.subs(x,inverse)-(T-rho)*(1-rho*T)/(T*(1+rho)**2))==0
    assert sp.cancel((1-xi_x).subs(x,inverse)-rho*(T+1)**2/(T*(1+rho)**2))==0
    poles=(sp.Integer(0),sp.Integer(1),-rho/(1-rho),1/(1-rho))
    resultants=set()
    for i in range(len(poles)):
        for j in range(i):
            numerator,denominator=sp.fraction(sp.cancel(poles[i]-poles[j]))
            for polynomial in (numerator,denominator):
                for factor,power in sp.factor_list(polynomial)[1]:
                    resultants.add(str(sp.Poly(factor,rho).monic().as_expr()))
    assert resultants=={"rho","rho - 1","rho + 1"}
    tau,u=sp.symbols("tau u")
    x_tau=tau/(1+tau)
    cut_s=-(Q-M)*x_tau
    cut_t=-(Q-M)*(1-x_tau)
    # Substitute M after the s,t replacement to include it inside cut_s,t.
    xi_tau=sp.factor(angular_xi.subs({s:cut_s,t:cut_t},simultaneous=True).subs(M,u*Q))
    assert sp.cancel(xi_tau-(1-u)**2*tau/((tau+u)*(1+u*tau)))==0
    cut_letter1=sp.factor(((M-cut_s)**2/(cut_s*cut_t)).subs(M,u*Q))
    cut_letter4=sp.factor(((M-cut_t)**2/(cut_s*cut_t)).subs(M,u*Q))
    assert sp.cancel(sp.diff(cut_letter1,tau)/cut_letter1-(-1/tau+2/(tau+u)))==0
    assert sp.cancel(sp.diff(cut_letter4,tau)/cut_letter4-(-1/tau+2*u/(1+u*tau)))==0
    assert sp.cancel(sp.diff(x_tau,tau)/(cut_s*cut_t)-1/((Q-M)**2*tau))==0
    weight1=((1+u)*x-u)/(u+(1-u)*x)
    weight4=((1+u)*x-1)/(1-(1-u)*x)
    assert sp.cancel(((tau-u)/(tau+u)).subs(tau,x/(1-x))-weight1)==0
    assert sp.cancel(((u*tau-1)/(1+u*tau)).subs(tau,x/(1-x))-weight4)==0

    # The general coefficient identity follows from the Pochhammer ratio;
    # these finite checks validate its exact nested-sum implementation.
    coefficient_checks=[]
    for n in range(1,9):
        coefficient=sp.rf(-eps,n)**2/(sp.rf(1-eps,n)*sp.factorial(n))
        product=eps**2/sp.Integer(n)**2*sp.prod(1-eps/sp.Integer(k) for k in range(1,n))/(1-eps/sp.Integer(n))
        assert sp.cancel(coefficient-product)==0
        coefficient_checks.append(n)

    # L(alpha)=int log(1+alpha*x*(1-x))/[x*(1-x)] dx.
    # Factorization gives L=-2Li2(1-rho)-2Li2(1-1/rho).
    # Differentiate with log identities on 0<rho<1; rho=1 fixes the constant.
    derivative=-2*sp.log(rho)/(1-rho)+2*sp.log(1/rho)/(rho*(rho-1))
    derivative=derivative.subs(sp.log(1/rho),-sp.log(rho))
    assert sp.simplify(derivative-2*sp.log(rho)/rho)==0

    mp.mp.dps=45
    numerical=[]
    rho0=mp.mpf("0.25")
    alpha0=(1-rho0)**2/rho0
    expected=-3*mp.zeta(2)-mp.log(rho0)**2
    for epsilon in (mp.mpf("-0.02"),mp.mpf("-0.01"),mp.mpf("-0.005")):
        endpoint=mp.gamma(1-epsilon)*mp.gamma(1+epsilon)
        def integrand(xx):
            ww=xx*(1-xx)
            argument=1/(1+alpha0*ww)
            difference=(1+alpha0*ww)**epsilon*mp.hyp2f1(-epsilon,-epsilon,1-epsilon,argument)-endpoint
            return ww**(-1-2*epsilon)*difference
        remainder=2*mp.quad(integrand,[0,mp.mpf("0.125"),mp.mpf("0.5")])
        integral=endpoint*mp.beta(-2*epsilon,-2*epsilon)+remainder
        finite=-integral/epsilon-1/epsilon**2
        numerical.append({"epsilon":str(epsilon),"finite_coefficient":mp.nstr(finite,25),
                          "error_to_limit":mp.nstr(finite-expected,15)})
    errors=[abs(mp.mpf(row["error_to_limit"])) for row in numerical]
    assert errors[2]<errors[1]<errors[0]

    result={
        "scope":"Specified positive-energy a and h two-particle phase-space cycles in graph94's rational box routing",
        "dimension":"D=4-2epsilon",
        "measure":"d^D a delta_+(a^2) delta_+((c-a)^2), without 2pi factors",
        "kinematic_variable":{"M":"c^2","Q":"q^2","s":"(c-q+h)^2","t":"(c-h)^2"},
        "physical_domain":"0<M<Q; s<0,t<0; Q=M-s-t",
        "xi":str(angular_xi),
        "a_cut":"-pi^(1-epsilon)*Gamma(1-epsilon)/[epsilon*Gamma(1-2epsilon)*s*t]*(M*xi)^(-epsilon)*2F1(-epsilon,-epsilon;1-epsilon;1-xi)",
        "six_dimensional_angular_check":str(angular_six),
        "hypergeometric_expansion":"1+sum_{w>=2} epsilon^w sum_{j=0}^{w-2} (-1)^j Li_{w-j,1^j}(1-xi)",
        "Pochhammer_exact_checks":coefficient_checks,
        "h_cycle":{"s":"-(Q-M)*x","t":"-(Q-M)*(1-x)","range":"0<x<1",
                   "measure":"pi^(1-epsilon)*Q^(-epsilon)/[2*Gamma(1-epsilon)]*[x*(1-x)]^(-epsilon) dx"},
        "joint_cycle":"Gamma_c^positive times Gamma_q^positive at fixed c; not an arbitrary elliptic fiber cycle",
        "joint_integral":"-pi^(2-2epsilon)*(Q-M)^(-2-2epsilon)/[2*epsilon*Gamma(1-2epsilon)]*I_epsilon(alpha)",
        "I_epsilon":"int_0^1 [x(1-x)]^(-1-2epsilon)*(1+alpha*x(1-x))^epsilon*2F1(-epsilon,-epsilon;1-epsilon;1/[1+alpha*x(1-x)]) dx",
        "alpha":str(alpha),
        "joint_expansion":"pi^(2-2epsilon)*(Q-M)^(-2-2epsilon)/[2*Gamma(1-2epsilon)]*[epsilon^-2-3*zeta(2)-log(M/Q)^2+O(epsilon)]",
        "convergence_strip":"-1<Re(epsilon)<0 at fixed 0<M/Q<1",
        "x_alphabet":[str(value) for value in poles],
        "external_collision_factor":sorted(resultants),
        "compact_coordinate":{"T":str(transform),"x":str(inverse),"range":"rho<T<1/rho","reflection":"T->1/T"},
        "source_boundary_bridge":{"boundary":"y=p2, c=p1+p2, rho=s12/q2=u",
                                  "tau":"x/(1-x)=s/t=h.p3/[(q-h).p3]",
                                  "T":"(tau+u)/(1+u*tau)=(M-s)/(M-t)",
                                  "xi_in_tau":str(xi_tau),
                                  "source_kernel1":"dlog[(M-s)^2/(s*t)]",
                                  "source_kernel4":"dlog[(M-t)^2/(s*t)]",
                                  "phase_times_box_prefactor":"dx/(s*t)=dtau/[(Q-M)^2*tau]",
                                  "four_term_polar_weight":{"E4":str(weight4),"E1":str(-weight1),"T1":"-1","O1":"1"},
                                  "caution":"Kinematic boundary realization only; no physical coefficient or fermionic-sewing identification asserted"},
        "finite_coefficient_numeric_check":{"rho":"1/4","target":mp.nstr(expected,25),"sample":numerical},
        "caution":"This computes the specified product of positive-energy cycles; compatibility with the entire heptacut's relative cycle and the remaining k,y pushforward must be supplied separately",
    }
    (directory/"graph94-pushforward-box.json").write_text(json.dumps(result,indent=2)+"\n")
    print({key:value for key,value in result.items() if key not in ("finite_coefficient_numeric_check",)})
    print(result["finite_coefficient_numeric_check"])


if __name__=="__main__":
    main()
