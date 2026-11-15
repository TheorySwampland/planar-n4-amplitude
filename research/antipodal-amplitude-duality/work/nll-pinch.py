# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact principal NLL pinch, total-derivative identity, and finite part."""

from pathlib import Path
import json
import sympy as sp


def main():
    q, eps, ell = sp.symbols("q eps ell", real=True)
    k = sp.symbols("k", integer=True, nonnegative=True)
    d = q*q + eps*eps
    mu = 4/d
    energy = -eps/d
    thermal_difference_squared = -4*eps**2/d**2
    density_correction = (
        -energy**2 + sp.diff(mu, q, 2)/(2*mu)
        + sp.Rational(3, 4)*thermal_difference_squared
    )
    momentum_correction = 2*sp.diff(mu, q)/mu
    energy_correction = sp.diff(energy, q, 2)/2
    assert sp.factor(density_correction - (3*q*q - 5*eps*eps)/d**2) == 0
    assert sp.factor(momentum_correction + 4*q/d) == 0
    assert sp.factor(energy_correction - eps*(eps*eps - 3*q*q)/d**3) == 0

    # Strip the common (-eps)^k exp(2 i ell q), and use its exact
    # logarithmic derivatives. This keeps the check symbolic in k.
    bracket = sp.factor(
        density_correction + sp.I*ell*momentum_correction/2
        + k*energy_correction/energy
    )
    expected_bracket = (
        (3*(k+1)*q*q - (k+5)*eps*eps)/d**2
        - 2*sp.I*ell*q/d
    )
    assert sp.factor(bracket - expected_bracket) == 0
    base = d**(-k-2)
    eps_euler = k*base + eps*sp.diff(base, eps)
    q_total = base + q*sp.diff(base, q) + 2*sp.I*ell*q*base
    assert sp.simplify(expected_bracket/d**(k+1) - eps_euler + q_total) == 0

    # Fourier coefficient check. For eps,ell>0:
    # J_n = (-1)^n/n! (partial_(eps^2))^n exp(-2 eps ell)/eps.
    positive_eps, positive_ell = sp.symbols("epsilon l", positive=True)
    j_polynomial = 1/positive_eps

    def exponential_finite_part(polynomial):
        result = sp.Integer(0)
        for term in sp.expand(polynomial).as_ordered_terms():
            degree = int(term.as_powers_dict().get(positive_eps, 0))
            if degree <= 0:
                coefficient = term/positive_eps**degree
                result += (coefficient*(-2*positive_ell)**(-degree)
                           /sp.factorial(-degree))
        return sp.factor(result)

    moments = []
    for n in range(1, 9):
        j_polynomial = sp.expand(
            (2*positive_ell*j_polynomial-sp.diff(j_polynomial, positive_eps))
            /(2*n*positive_eps))
        index = n-1
        a_polynomial = sp.expand((-positive_eps)**index*j_polynomial)
        contact_polynomial = positive_eps*(
            sp.diff(a_polynomial, positive_eps)-2*positive_ell*a_polynomial)
        finite = exponential_finite_part(contact_polynomial)
        assert sp.simplify(finite) == 0
        finite_a = exponential_finite_part(a_polynomial)
        moments.append({"k": index, "A_finite_part": str(sp.factor(finite_a)),
                        "NLL_contact_finite_part": "0"})
    record = {
        "scope": "Maximal-length combined NLL contact for the specified meromorphic Born pair family; terminal ansatz remains conditional",
        "d": "q^2+epsilon^2",
        "measure_principal_part": "4/d at j=1; -4/d at either j=2 cluster",
        "energy_principal_part": "-epsilon/d",
        "b_principal_part": "(3q^2-5epsilon^2)/d^2",
        "momentum_principal_part": "-4q/d",
        "H1_principal_part": "epsilon*(epsilon^2-3q^2)/d^3",
        "combined_integrand": "(-epsilon)^k exp(2i ell q) {[(3k+3)q^2-(k+5)epsilon^2]/d^(k+3)-2i ell q/d^(k+2)}",
        "a_k": "(-epsilon)^k exp(2i ell q)/d^(k+2)",
        "all_order_pointwise_identity": "combined_integrand=epsilon*partial_epsilon(a_k)-partial_q(q*a_k)",
        "maximal_length": "k+3",
        "fermion_contact": "0 at maximal length for all k>=0",
        "each_gluon_cluster_contact": "0 at maximal length for all k>=0",
        "regular_part_bound": "Every omitted analytic correction lowers the maximum Fourier-log degree by at least one",
        "finite_part_check": moments,
        "endpoint": "Independently zero for the combined NLL primitive; see nll-endpoint.md",
        "proof": "nll-pinch.md",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
    print({"symbolic_principal_part": "passed", "all_k_total_derivative": "passed",
           "finite_part_checks": len(moments)})


if __name__ == "__main__":
    main()
