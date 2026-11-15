# Direct endpoint symbol integration

The symbol integrator can compute the complete leading cutoff tensor without first expanding the much larger finite-cutoff tensor. `EndpointIntegrator` in [qbar_linear_integration.py](qbar_linear_integration.py) applies the logarithmic endpoint map during the exact integration recursion. It retains every cutoff logarithm and the finite symbol; it does not set the cutoff letter to zero.

This is an optimization of the auxiliary longitudinal-cutoff calculation. It does not exchange the physical transverse limit with integration or supply the endpoint theorem for that different limit.

## Letter map

For a nonzero rational letter with a generic expansion

\[
\ell(q,\delta)=\delta^m c(q)[1+O(\delta)],\qquad c(q)\ne0,
\]

define

\[
\Phi_\delta[\ell]=m[\delta]+[c].
\]

Valuations add and leading coefficients multiply, so this is a homomorphism of the multiplicative letter space modulo constants. Extending it slot by slot gives a linear map on symbols that preserves shuffle products. Positive and negative valuations are both retained. A special external locus where the leading coefficient vanishes requires a separate chart; the generic symbol identity can subsequently be analytically continued.

In the [integration recursion](source-integration.md), every step is a finite combination of rational letter substitutions, tensor append operations, and lower-weight integrals. Applying \(\Phi_\delta\) to that identity therefore commutes with the recursion. At weight zero the result is simply

\[
\Phi_\delta\left[\frac{b(\delta)-c}{a(\delta)-c}\right].
\]

At higher weight the boundary tensor and the appended endpoint letter are both transformed by \(\Phi_\delta\). The parameter-only pole-difference letters are handled by the same map, which is trivial when their valuation is zero. Induction in weight proves equality with the leading endpoint tensor obtained by first carrying out the full finite-cutoff symbol integration.

This argument uses finite algebraic operations at each weight. It does not interchange a limit with an unbounded series or infer convergence from numerical samples.

## Implementation

`asymptotic_logarithm` cancels the rational expression, computes the lowest powers of \(\delta\) in its numerator and denominator, and factors only the ratio of leading coefficients. `EndpointIntegrator` uses this letter map in its boundary values, base case, and tensor append operations. The remaining recursion and moving-endpoint treatment are shared with `LinearIntegrator`.

An identically zero letter still raises an error. In particular, the coincident-pole rule in the derivation is applied before any endpoint map; it is not replaced by an informal \(\log0\) assignment. Rational external prefactors continue to be held outside the pure-function integration.

The new class was applied to the complete single-logarithm even-1 coefficient with the moving \(x\) cutoff. Its resulting 1599-word endpoint tensor equals the previously saved endpoint tensor exactly. The original finite-cutoff calculation produced 12621 words before the endpoint map; the direct calculation avoids that expansion and factors only parameter-dependent leading coefficients. The observed local execution took about 1.5 seconds, which is an implementation observation rather than a uniform complexity bound.

## Use

Import `EndpointIntegrator` from the existing module, provide the same letter dictionary \(\ell=\kappa(\tau-c)\) and moving endpoints as for `LinearIntegrator`, and call `integrate`. Its returned tensor is already the complete leading endpoint symbol. `endpoint_limit` is therefore unnecessary on that result.

The optimization applies after longitudinal letters have been linearized over an appropriate parameter field. It does not remove the mixed nonclassical structure of the finite weight-four source. That obstruction and its exact integrable wedge factors are recorded in [qbar-finite-cobracket.md](qbar-finite-cobracket.md).
