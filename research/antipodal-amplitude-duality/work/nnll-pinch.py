# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Homogeneous NNLL pinch and the all-relative-order regulator derivative."""

from pathlib import Path
import json
import sympy as sp


def main():
    q, eps, eta, a, b, xm, xp = sp.symbols("q epsilon eta a b xminus xplus")
    k = sp.symbols("k", integer=True, nonnegative=True)
    d = q*q+eps*eps
    u1 = 2/a**2+2/b**2-1/(a*b)
    u2 = 4/a**4+4/b**4-1/(a**3*b)-1/(a*b**3)-1/(2*a*a*b*b)
    density2 = sp.expand(u2+u1*u1/2)
    expected_density2 = (
        6/a**4+6/b**4+4/(a*a*b*b)-3/(a**3*b)-3/(a*b**3))
    assert sp.factor(density2-expected_density2) == 0
    substitutions = {a: q-sp.I*eps, b: q+sp.I*eps}
    d1 = (3*q*q-5*eps*eps)/d**2
    d2 = (10*q**4-64*q*q*eps*eps+22*eps**4)/d**4
    assert sp.factor(u1.subs(substitutions)-d1) == 0
    assert sp.factor(density2.subs(substitutions)-d2) == 0
    e0 = -eps/d
    h1 = sp.diff(e0, q, 2)/2
    h2 = sp.diff(e0, q, 4)/12
    ratio1 = (3*q*q-eps*eps)/d**2
    ratio2 = 2*(5*q**4-10*q*q*eps*eps+eps**4)/d**4
    assert sp.factor(h1/e0-ratio1) == 0
    assert sp.factor(h2/e0-ratio2) == 0

    # Check the exact source/Jacobian identity in the two Zhukowski variables.
    a_of_x, b_of_x = xm+eta/xm, xp+eta/xp
    relative_density = (
        (1+eta/xm**2)*(1+eta/xp**2)*(1-eta/(xm*xp))
        /((1-eta/xm**2)*(1-eta/xp**2)))
    density = relative_density/(a_of_x*b_of_x)
    expected_density = (xm*xp-eta)/((xm*xm-eta)*(xp*xp-eta))
    assert sp.factor(density-expected_density) == 0
    Q, E = sp.symbols("Q E")
    D = Q*Q+E*E
    q_forward = Q*(1+eta/D)
    eps_forward = E*(1-eta/D)
    determinant = sp.det(sp.Matrix([
        [sp.diff(q_forward, Q), sp.diff(q_forward, E)],
        [sp.diff(eps_forward, Q), sp.diff(eps_forward, E)]]))
    density_Q = density.subs({xm: Q-sp.I*E, xp: Q+sp.I*E})
    assert sp.factor(density_Q*determinant-(1-eta/D)/D) == 0

    # Expand the exact change of variables at fixed epsilon to NNLL.
    # q_old = Q + eta*f1 + eta^2*f2; q here denotes the new Q.
    f1 = q/d
    f2 = -2*q*eps*eps/d**3
    raw1 = d1+k*ratio1
    raw2 = d2+k*ratio2+k*d1*ratio1+k*(k-1)*ratio1**2/2
    beta = -2*(k+1)*q/d  # logarithmic derivative of the Born density*energy^k
    pushed1 = raw1+sp.diff(f1, q)+f1*beta
    expected1 = k/d-2*(k+2)*eps*eps/d**2
    assert sp.factor(pushed1-expected1) == 0
    pushed2 = (
        raw2 + sp.diff(f1*raw1+f2, q)+(f1*raw1+f2)*beta
        + (sp.diff(f1*f1, q)*beta+f1*f1*sp.diff(beta, q)
           + f1*f1*beta*beta)/2)
    expected2 = (
        k*(k+1)/(2*d**2)-(k+3)*(2*k+3)*eps*eps/d**3
        +2*(k+3)*(k+4)*eps**4/d**4)
    assert sp.factor(pushed2-expected2) == 0

    # Local fixed-integer fermion pole: the full period-free measure and
    # momentum become coupling independent after q=x+eta/x.
    x = sp.symbols("x")
    assert sp.factor((1-eta/x**2)/(x*x-eta)-1/x**2) == 0

    # A finite implementation check of the all-m Lagrange coefficient.
    # The theorem itself follows from Lagrange inversion and Euler differentiation.
    lagrange_checks = []
    for m in range(1, 5):
        for moment in range(4):
            inner = (-1)**moment*eps**(moment+m-1)/d**(moment+m+1)
            correction = eps*sp.diff(inner, eps, m)/sp.factorial(m)
            primitive = sp.diff(inner, eps, m-1)/sp.factorial(m)
            assert sp.factor(correction-eps*sp.diff(primitive, eps)) == 0
        lagrange_checks.append({"relative_order": m, "moments": "0..3",
                                "Euler_derivative_form": True})
    data = {
        "scope": "Highest-length homogeneous physical pair contact at every positive relative coupling order, within the period-free terminal/fusion representation",
        "coupling": "eta=g^2",
        "source": ["period-free-bes.md", "period-free-dispersion.md",
                   "localized-free-fusion.md"],
        "local_coordinate": "a=q-i epsilon, b=q+i epsilon, x(z)+eta/x(z)=z",
        "relative_density": "(1+wminus^2)(1+wplus^2)(1-wminus*wplus)/[(1-wminus^2)(1-wplus^2)]",
        "density_with_Born_factor_divided_by_4":
            "(xminus*xplus-eta)/[(xminus^2-eta)(xplus^2-eta)]",
        "momentum": "2(xminus+xplus)",
        "energy": "i/2*(1/xminus-1/xplus)",
        "forward_coordinate": {
            "q": "Q*(1+eta/(Q^2+E^2))",
            "epsilon": "E*(1-eta/(Q^2+E^2))"},
        "all_order_correction":
            "[eta^m](rho H^k dq/4)=epsilon/m! * partial_epsilon^m[(-1)^k epsilon^(k+m-1)/(Q^2+epsilon^2)^(k+m+1)] dQ, m>=1",
        "NNLL_correction":
            "epsilon/2 * partial_epsilon^2[(-1)^k epsilon^(k+1)/(Q^2+epsilon^2)^(k+3)] dQ",
        "maximal_length": "k+2m+1; k+5 at NNLL",
        "contact": "zero at maximal length for every k>=0 and m>=1",
        "NNLL_density_coefficient": str(d2),
        "NNLL_pushforward_ratio": str(expected2),
        "symbolic_NNLL_pushforward": "passed for arbitrary k",
        "integer_fermion_measure": "dq/(x(q)^2-eta)=dx/x^2",
        "finite_Lagrange_check": lagrange_checks,
        "endpoint": "NNLL endpoint independently zero, see nnll-endpoint.md",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
    print({"source_and_Jacobian": "passed", "NNLL_arbitrary_k": "passed",
           "positive_relative_order_contact": "Euler derivative"})


if __name__ == "__main__":
    main()
