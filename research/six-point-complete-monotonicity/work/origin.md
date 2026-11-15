# Origin limit

Date: 2026-11-15. Status: a conditional positive subsector and a numerical scalar-sign observation; no proof or refutation of the full problem.

## Source

The primary source is Basso, Dixon and Papathanasiou, [*The Origin of the Six-Gluon Amplitude in Planar N=4 SYM*, arXiv:2001.05460v2](https://arxiv.org/html/2001.05460v2), particularly equations (1), (3), (7), (15)–(24), and (27)–(30). The source proposes its finite-coupling formula conjecturally. It reports agreement with the seven-loop amplitude and an eight-loop OPE prediction. The displayed all-loop formula is therefore an additional conjectural input, not an established all-loop theorem about the amplitude.

The author ancillary [GammaCalNDExpansionsL25.m](origin/GammaCalNDExpansionsL25.m) was extracted without alteration from `https://arxiv.org/src/2001.05460v2` on 2026-11-15. Its SHA-256 is `0328af93f6e5335080234b0f81863a1b60052f01e50924acd8eba5bb5db9ecee`. The file contains expansions through 25 loops of the tilted anomalous dimension and determinant quantities, generated from the conjectural formula. Those 25-loop data are not 25-loop determinations of the actual amplitude.

## Normalization

The source first defines the ordinary BDS-like ratio

\[
\log\mathcal E=R_6+\frac14\Gamma_{\rm cusp}\mathcal E^{(1)}_{g^2},
\qquad
\mathcal E^{(1)}_{g^2}=-Y.
\]

Here its expansion parameter is \(g^2=\lambda/(16\pi^2)=a/2\), and \(\gamma_K(a)=2\Gamma_{\rm cusp}(g)\). Thus this is the amplitude fixed by the task. The later cosmic ratio \(\mathcal E/\rho\) must not be substituted. In particular, the constant below includes `lnCalN`; deleting that term would change the normalization.

## Formula

At leading power as all three cross ratios tend to zero, the proposed logarithm is

\[
\log\mathcal E_{\rm origin}
=-\frac{\Gamma_{\rm oct}}{24}\log^2(uvw)
-\frac{\Gamma_{\rm hex}}{24}\sum_{\rm cyc}\log^2(u/v)+C_0.
\]

The actual logarithm also has power-suppressed terms, possibly multiplied by logarithms. Set \(t_1=-\log u\), \(t_2=-\log v\), and \(t_3=-\log w\). Rewriting the quadratic forms gives

\[
\log\mathcal E_{\rm origin}
=-\frac{\Gamma_{\rm oct}+2\Gamma_{\rm hex}}{24}\sum_i t_i^2
-\frac{\Gamma_{\rm oct}-\Gamma_{\rm hex}}{12}\sum_{i<j}t_it_j+C_0.
\]

Define \(\Gamma_{\alpha,L}=[g^{2L}]\Gamma_\alpha\) and \(C_{0,L}=[g^{2L}]C_0\). The signed logarithm coefficient is

\[
h_L^{\rm origin}=(-1)^L[g^{2L}]\log\mathcal E_{\rm origin}
=A_L\sum_i t_i^2+B_L\sum_{i<j}t_it_j+C_L,
\]

where

\[
A_L=\frac{(-1)^{L+1}}{24}(\Gamma_{{\rm oct},L}+2\Gamma_{{\rm hex},L}),\qquad
B_L=\frac{(-1)^{L+1}}{12}(\Gamma_{{\rm oct},L}-\Gamma_{{\rm hex},L}),\qquad
C_L=(-1)^LC_{0,L}.
\]

For example,

\[
h_1^{\rm origin}=\frac12\sum_i t_i^2+3\zeta_2,
\qquad
h_2^{\rm origin}=\zeta_2\left(\sum_i t_i^2+\sum_{i<j}t_it_j\right)+\frac{77}{4}\zeta_4.
\]

All these coefficients acquire only a positive factor \(2^{-L}\) when expressed in the task's variable \(a\).

## Scalar sign

The octagon formula has an elementary all-order coefficient sign:

\[
\Gamma_{\rm oct}(g)=\frac2{\pi^2}\log\cosh(2\pi g),
\qquad
(-1)^{L+1}\Gamma_{{\rm oct},L}
=\frac{2\,16^L}{\pi^2L}(1-2^{-2L})\zeta(2L)>0.
\]

This follows by expanding the logarithm of the product \(\cosh(2\pi g)=\prod_{n\ge1}(1+16g^2/(2n-1)^2)\). As a statement about this analytic function, the proof does not require the amplitude conjecture.

Evaluation of the author data found

\[
(-1)^{L+1}\Gamma_{{\rm hex},L}>0,\qquad
(-1)^{L+1}(\Gamma_{{\rm oct},L}-\Gamma_{{\rm hex},L})\ge0,\qquad
(-1)^LC_{0,L}>0
\]

at every \(L=1,\ldots,25\). The difference vanishes at \(L=1\) only. These are high-precision numerical scalar-sign observations, not interval-certified inequalities. No additional derivative scan was performed.

The [script](origin/sign.wl) reconstructs \(C_0=\log\mathcal N-D(\pi/3)-D(0)/2\) after loading the ancillary data. Run it from any working directory with

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/origin/sign.wl
```

The [result](origin/sign.json) has one row per loop and columns \(L\), \((-1)^{L+1}\Gamma_{{\rm oct},L}\), \((-1)^{L+1}\Gamma_{{\rm hex},L}\), \((-1)^{L+1}(\Gamma_{{\rm oct},L}-\Gamma_{{\rm hex},L})\), and \((-1)^LC_{0,L}\). It was generated at 25-digit numerical precision; the original terminal display used 20 digits.

## Complete monotonicity consequence

If \(A_L,B_L,C_L\ge0\), then \(h_L^{\rm origin}\) is completely monotone in \((u,v,w)\in(0,1)^3\): each \(-\log u_i\) is nonnegative and completely monotone, and sums and products preserve this property.

Writing a formal auxiliary parameter \(z=-g^2\), one has

\[
\mathcal E_{\rm origin}(-z)=\exp\left(\sum_{L\ge1}z^Lh_L^{\rm origin}\right).
\]

Every coefficient is a finite polynomial with nonnegative rational coefficients in the \(h_L^{\rm origin}\). Thus the scalar inequalities imply every mixed-derivative inequality for the origin-model amplitude coefficients. With the observed scalar signs, this explains the complete-monotonicity pattern through 25 loops in that model. It does not require sampling derivatives.

This implication is an algebraic conditional proof. The numerical scalar-sign evidence and the conjectural identification with the all-loop amplitude remain separate qualifications.

Subsequent work provides a concrete limitation: [the full three-loop signed logarithmic coefficient fails CM](three-loop-mixed.md), although its leading-power origin model satisfies the scalar-sign criterion above. The omitted first-power corrections determine the failing full-support derivative sector. Thus the positive model cannot establish complete monotonicity of the full logarithm.

## Missing sector

Discarding power corrections does not preserve all the information needed for the task. A particularly sharp example is two loops:

\[
(-1)^2\mathcal E^{(2)}_{{\rm origin},g^2}
=h_2^{\rm origin}+\frac12(h_1^{\rm origin})^2.
\]

Every term in this polynomial depends on at most two of \(u,v,w\). Therefore

\[
\partial_u\partial_v\partial_w\mathcal E^{(2)}_{{\rm origin},g^2}=0
\]

identically, including after further differentiation. The actual two-loop derivatives with all three derivative indices positive are determined entirely by the omitted power corrections. The leading-power origin model provides no sign evidence for that sector. More generally, a small error in function value is not a uniform bound on arbitrary derivatives.

## Kernel mechanism

The tilted BES representation is

\[
\Gamma_\alpha(g)=4g^2[(I+K(\alpha))^{-1}]_{11},\qquad
K_{ij}=2j(-1)^{ij+j}\int_0^\infty\frac{J_i(2gt)J_j(2gt)}{t(e^t-1)}\,dt.
\]

Its odd-odd and even-even blocks are multiplied by \(d=2\cos^2\alpha\), and the off-diagonal blocks by \(o=2\sin\alpha\cos\alpha\). At imaginary coupling \(g=i\kappa\), use the diagonal similarity with entries \(i^j/\sqrt j\). The transformed kernel is the real symmetric block matrix

\[
\widetilde K(\alpha)=
\begin{pmatrix}
-dA_{oo}&oA_{oe}\\
oA_{eo}&dA_{ee}
\end{pmatrix},
\qquad
A_{ij}=2\sqrt{ij}\int_0^\infty\frac{I_i(2\kappa t)I_j(2\kappa t)}{t(e^t-1)}\,dt.
\]

For small positive \(\kappa<1/4\), the integral entries have nonnegative power-series coefficients and form a Gram matrix. The odd-block Schur complement is

\[
S_\alpha=I-dA_{oo}-o^2A_{oe}(I+dA_{ee})^{-1}A_{eo}.
\]

The inverse \((I+dA_{ee})^{-1}\) introduces alternating powers, so entrywise positivity of the Bessel series alone does not establish coefficientwise positivity of \([S_\alpha^{-1}]_{11}\). This is a concrete obstruction to the simplest proposed proof, not a counterexample.

For finite matrix truncations, Gram-matrix positivity does give a useful but weaker comparison. For \(d>0\),

\[
A_{oe}(I+dA_{ee})^{-1}A_{eo}\preceq d^{-1}A_{oo}.
\]

One proof factors the Gram blocks as \(A_{oo}=XX^*\), \(A_{oe}=XY^*\), and \(A_{ee}=YY^*\), and uses \(Y^*(I+dYY^*)^{-1}Y\preceq d^{-1}I\). Since \(d+o^2/d=2\), it follows that

\[
S_\alpha\succeq I-2A_{oo}=S_0.
\]

Where \(S_0\) is positive definite, inversion reverses this order. This compares the octagon and tilted resolvents pointwise at imaginary coupling. A pointwise inequality of analytic functions for \(\kappa>0\) does not imply a coefficientwise inequality, so it does not prove the scalar sign of \(\Gamma_{\rm oct}-\Gamma_{\rm hex}\). Passing to an infinite matrix would also require convergence control. The comparison identifies a plausible operator structure, but a coefficientwise strengthening and control of the normalization constant \(C_0\) are still missing.
