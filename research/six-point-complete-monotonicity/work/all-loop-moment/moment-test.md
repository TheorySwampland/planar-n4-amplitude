# Coupling moment test

Research date: 2026-11-15. The existing full-amplitude values pass the available low-order necessary Hankel tests for a positive coupling-Laplace representation and for a positive Gaussian quadratic representation. These are numerical consistency tests, not certificates or identifications. A different, stronger resolvent-mixture representation is excluded analytically already by the exact two-loop origin behavior. No amplitude transport or derivative scan was performed.

The separate [kinematic obstruction](obstruction.md) now proves that a common pathwise-CM random field, including an ungraded Gaussian quadratic field with a matrix-valued CM kernel, cannot represent this amplitude. The scalar Hankel passes below do not test or validate that kinematic condition. They remain relevant only to separate pointwise coupling moment questions. A [graded derivative-bound test](derivative-bound.md) treats a different construction that can add a new random interaction at each loop order.

## Convention and input

Use the specified noncosmic BDS-like ratio and task coupling:

\[
\mathcal E(a)=\exp(R_6-\gamma_KY/8),\qquad
f_L=(-1)^L\mathcal E^{(L)},\qquad f_0=1,
\]

\[
F(z)=\mathcal E(-z)=\sum_{L\ge0}f_Lz^L,
\qquad h_L=[z^L]\log F(z).
\]

The [saved diagonal point](../five-loop-scan/diagonal-point.json) supplies all five loop values at $(u,v,w)=(0.1,0.1,0.1)$. Its four-loop coefficient is the corrected $1359.9212196594201\ldots$, not the superseded value affected by the old boundary-number parser. The [five-loop run record](../five-loop-scan.md) and [four-loop correction record](../four-loop-scan.md) fix the conventions and limitations.

The [saved asymmetric point](../five-loop-asymmetric/point.json) supplies loop orders $1,2,3,5$ at $(0.8,0.1,0.005)$. Its fourth-loop amplitude value is absent. In particular, [the four-loop reused point](../four-loop-asymmetric/point.json) explicitly sets the unused top constant to zero and is valid only for nonconstant derivatives; it is not used to fill that gap. The [asymmetric five-loop record](../five-loop-asymmetric.md) describes the original transport.

The new [script](moment-test.py) reads only these saved point files, hashes them, and applies exact rational arithmetic to their stored decimal real parts. It retains the full original real and imaginary amplitude strings in [the result](moment-test.json). The input values are numerical rather than interval enclosures. Their small imaginary parts are diagnostics, not rigorous error bounds. Consequently exact arithmetic on those decimal strings does not turn this test into a rigorous amplitude inequality.

The formal logarithm is obtained without fitting:

\[
h_n=f_n-\frac1n\sum_{k=1}^{n-1}(n-k)f_kh_{n-k},
\]

from $F'=(\log F)'F$. At the asymmetric point, extraction stops at $h_3$ because $f_4$ is missing; no $h_4$ or $h_5$ is inferred.

## Positive Laplace moment

If for fixed kinematics the exact formal coefficients have a positive probability-moment representation

\[
\mathcal E(a)=\int_0^\infty e^{-aX}\,d\mu(X),
\qquad \mu_L:=\int X^L\,d\mu=L!f_L,
\]

then every finite Hankel matrix $(\mu_{i+j})$ and shifted Hankel matrix $(\mu_{i+j+1})$ is positive semidefinite. Indeed their quadratic forms integrate $p(X)^2$ and $X p(X)^2$, respectively. This statement is coefficientwise and needs no convergence of the full perturbative series.

At the diagonal point, all 14 nonempty principal minors of the two $3\times3$ matrices with offsets zero and one are positive in the saved numerical data. Representative determinants are

| Minor | Numerical value |
| --- | ---: |
| $\mu_0\mu_2-\mu_1^2$ | $31.1439758433$ |
| $\mu_1\mu_3-\mu_2^2$ | $2869.19812553$ |
| $\det(\mu_{i+j})_{i,j=0}^2$ | $186838.800557$ |
| $\det(\mu_{i+j+1})_{i,j=0}^2$ | $414811185.572$ |

At the asymmetric point, all eight principal minors whose entries are actually available are positive. The three nontrivial two-by-two determinants are

\[
\mu_0\mu_2-\mu_1^2=34.2010758206\ldots,
\]

\[
\mu_1\mu_3-\mu_2^2=6088.21551980\ldots,
\qquad
\mu_1\mu_5-\mu_3^2=11819015.1171\ldots.
\]

The missing minors are explicitly listed in the JSON. No complete five-loop truncated-moment condition is claimed at this point because $\mu_4$ is unavailable.

## Gaussian trace moment

The more specific model

\[
\mathcal E(a)=\det(I+2aA)^{-1/2},\qquad A\succeq0,
\]

requires

\[
h_L=\frac{2^{L-1}}L\operatorname{Tr}A^L,
\qquad p_L:=\frac{Lh_L}{2^{L-1}}=\operatorname{Tr}A^L.
\]

The zeroth trace would count rank and is not prescribed by the amplitude normalization. It is unnecessary for a useful test: $p_{n+1}$ are moments of the finite positive measure $\sum_j\lambda_j\delta_{\lambda_j}$ when $A$ is positive trace class. Therefore $(p_{i+j+1})$ and $(p_{i+j+2})$ must be positive semidefinite.

At the diagonal point, all seven principal minors of $(p_{i+j+1})_{i,j=0}^2$ and all three principal minors of $(p_{i+j+2})_{i,j=0}^1$ are positive in the data. In particular,

\[
p_1p_3-p_2^2=100.694333654\ldots,
\qquad p_2p_4-p_3^2=199.004004770\ldots,
\]

\[
\det(p_{i+j+1})_{i,j=0}^2=309.700232345\ldots.
\]

At the asymmetric point the available nontrivial determinant is

\[
p_1p_3-p_2^2=194.281034821\ldots>0,
\]

and the available one-by-one minors are positive. The missing fourth amplitude value prevents further trace-cumulant extraction there.

These tests do not reconstruct a positive operator, establish compatible operators as kinematics vary, or control their independent derivatives. They also do not establish an all-order moment sequence. Their useful conclusion is limited: the current full-amplitude data do not immediately refute either of these two moment mechanisms.

## Excluded resolvent mixture

A superficially similar ansatz would be

\[
\mathcal E(a)=\int_0^\infty\frac{d\nu(X)}{1+aX},
\qquad \nu([0,\infty))=1.
\]

It makes the unscaled $f_L$, rather than $L!f_L$, the moments of a positive probability measure. The first variance condition is therefore

\[
f_2-f_1^2\ge0.
\]

The saved numerical values violate it by $-1.98672440319\ldots$ at the diagonal point and $-32.0829098794\ldots$ at the asymmetric point. More decisively, the [exact fixed-loop origin polynomials](../three-loop-mixed.md) prove the failure on an asymptotic family inside $P$ without any numerical assumption. With $u=v=w=x$ and $t=-\log x$,

\[
h_1=\frac34t^2+\frac32\zeta_2+\text{power corrections},
\qquad
h_2=\frac32\zeta_2t^2+O(1)+\text{power corrections}.
\]

Since $f_2=h_2+h_1^2/2$,

\[
\boxed{f_2-f_1^2=h_2-\frac12h_1^2
=-\frac9{32}t^4+O(t^2)<0\qquad(x\to0^+).}
\]

The normal-crossing power-log control recorded in that fixed-loop note makes the power corrections negligible compared with $t^4$. Every sufficiently small $0<x<1/4$ lies in $P$. Thus the positive resolvent-mixture ansatz is false for the specified amplitude, even though this does not refute complete monotonicity in the cross ratios or the distinct positive Laplace/Gaussian mechanisms above.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/all-loop-moment/moment-test.py
```

This only transforms retained numerical coefficients and writes the new necessary-condition record. It performs no integration, transport, or new amplitude sampling.
