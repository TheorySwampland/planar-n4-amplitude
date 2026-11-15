# Graded Gaussian derivative bound

Research date: 2026-11-15. All 60 available tests through total derivative order six at three retained diagonal points satisfy the necessary bound below. Only 21 tests have a nonzero left-hand side. These are new algebraic tests of previously saved numerical jets, not new amplitude evaluations, interval certificates, or evidence that the full graded representation exists.

## Necessary condition

Use the signed logarithmic coefficients

\[
h_L=[z^L]\log\mathcal E(-z),\qquad
D_\alpha=(-1)^{|\alpha|}\partial^\alpha.
\]

The [graded Gaussian route](../all-loop-moment.md) proposes positive matrix-valued CM fields $A_n$ in

\[
\mathcal E(-z)=\det\!\left(I-2\sum_{n\ge1}z^nA_n\right)^{-1/2}.
\]

Its first coefficients are

\[
h_1=\operatorname{Tr}A_1,\qquad
h_2=\operatorname{Tr}A_2+\operatorname{Tr}A_1^2,
\]

\[
h_3=\operatorname{Tr}A_3+2\operatorname{Tr}(A_1A_2)
+\frac43\operatorname{Tr}A_1^3.
\]

The physical $h_1=f_1$ is separable. Since each mixed second derivative of $A_1$ is positive semidefinite and has zero trace, it vanishes. Thus $A_1$ is locally additive in $u,v,w$. For $i,j,k\ge1$, put $B_u=D_u^iA_1$, $B_v=D_v^jA_1$, $B_w=D_w^kA_1$, all positive semidefinite. The pair derivatives obey

\[
D_{(i,j,0)}h_2\ge2\operatorname{Tr}(B_uB_v),
\]

and cyclically. Every derivative allocation in the first two terms of $h_3$ has a nonnegative trace. The only possibly negative contribution is

\[
D_{(i,j,k)}\frac43\operatorname{Tr}A_1^3
=8\operatorname{Re}\operatorname{Tr}(B_uB_vB_w).
\]

There is no extra combinatorial factor at higher $i,j,k$: additivity forces all derivatives of each coordinate onto one of the three factors, leaving exactly six allocations. Hilbert–Schmidt inequalities give

\[
|\operatorname{Tr}(B_uB_vB_w)|^2
\le\operatorname{Tr}(B_uB_v)\operatorname{Tr}(B_vB_w)
\operatorname{Tr}(B_wB_u).
\]

Consequently the graded model requires the nontrivial compensation bound

\[
\boxed{
\bigl[\max(-D_{(i,j,k)}h_3,0)\bigr]^2
\le8\,(D_{(i,j,0)}h_2)(D_{(0,j,k)}h_2)(D_{(i,0,k)}h_2)
\quad(i,j,k\ge1).
}
\tag{1}
\]

The ungraded single-field model is already [excluded by the one- and two-loop kinematic obstruction](obstruction.md). Equation (1) tests the different graded construction, in which $A_2$ can carry new three-variable dependence.

## Exact jet conversion

At a diagonal point $u=v=w=x$, define

\[
a_{ijk}=[s^it^jr^k]h_3(x(1-s),x(1-t),x(1-r)),
\]

\[
b_{ij}=[s^it^j]h_2(x(1-s),x(1-t),x).
\]

Permutation symmetry supplies all three pairs from the same $b_{ij}$. The stored fields called `minus_h3` in the three-loop jet files are precisely the $a_{ijk}$ above: the generator's local variable called `h3` is $[a^3]\log\mathcal E$, and the output negates it. Thus

\[
a_{ijk}=\frac{x^{i+j+k}}{i!j!k!}D_{(i,j,k)}h_3,
\qquad b_{ij}=\frac{x^{i+j}}{i!j!}D_{(i,j,0)}h_2.
\]

The square of the first factor and product of the three pair factors both equal $x^{2(i+j+k)}/(i!j!k!)^2$. Equation (1) is therefore exactly equivalent to

\[
\boxed{\max(-a_{ijk},0)^2\le8b_{ij}b_{jk}b_{ik}.}
\tag{2}
\]

No derivative order or factorial is dropped.

At $x=0.1$, the pair coefficients $b_{ij}$ are directly retained in [two-loop-scan-log.json](../two-loop-scan-log.json). At the other two points the saved two-loop amplitude pair coefficients are available, and the exact identity $h_2=f_2-f_1^2/2$ gives

\[
b_{ij}=c^{(f_2)}_{ij}-g_i(x)g_j(x),\qquad i,j\ge1.
\]

Here $g_n(x)$ is the one-variable coefficient of the separable one-loop function $f_1=Y/2$. Writing $\tau=-\log x$ and $q=-x/(1-x)$, elementary differentiation gives

\[
\boxed{
g_n(x)=\frac1{2n}\left[
\tau(1-q^n)+\sum_{m=1}^{n-1}\frac{1-q^{n-m}}m
\right],\qquad n\ge1.
}
\tag{3}
\]

This is an analytic one-loop coefficient formula, not a new jet engine. The coefficient of $f_1^2/2$ at positive pair degree is $g_i g_j$ because the two cross terms cancel the factor one-half.

## Reused data and result

The [script](derivative-bound.py) uses the following retained data, with their hashes and exact stored coefficient strings recorded in [derivative-bound.json](derivative-bound.json):

| Diagonal $x$ | Three-loop jet | Two-loop pair input |
| --- | --- | --- |
| $0.1$ | [mixed-confirmation.json](../three-loop-scan/mixed-confirmation.json) | [two-loop-scan-log.json](../two-loop-scan-log.json) |
| $0.001$ | [mixed-origin001.json](../three-loop-scan/mixed-origin001.json) | [two-loop-scan-order20.json](../two-loop-scan-order20.json) |
| $0.24$ | [mixed-near-boundary.json](../three-loop-scan/mixed-near-boundary.json) | [two-loop-scan-initial.json](../two-loop-scan-initial.json) |

All three points belong to $P$. At each point, all 20 triples $i,j,k\ge1$ with $i+j+k\le6$ are tested. Every required pair coefficient is already present in the corresponding input file. Let

\[
\mathcal R_{ijk}=\frac{\max(-a_{ijk},0)^2}{8b_{ij}b_{jk}b_{ik}}.
\]

All denominators are positive in the saved numerical data. The results are

| $x$ | Tested | Nonzero left side | Largest ratio | Index of maximum |
| --- | ---: | ---: | ---: | --- |
| $0.1$ | 20 | 1 | $0.0272881820495$ | $(2,2,2)$ |
| $0.001$ | 20 | 20 | $0.00859773298259$ | $(1,1,1)$ |
| $0.24$ | 20 | 0 | $0$ | Every tested index |

At $x=0.1$, specifically, $a_{111}=+0.6483986035\ldots$ makes the $(1,1,1)$ test vacuous. The only wrong-sign logarithmic coefficient through order six is $a_{222}=-0.01492081952\ldots$, and it satisfies (2) with the displayed ratio. This distinction is essential when comparing with the origin counterexample.

The retained asymmetric jet at $(0.8,0.1,0.005)$ stores the amplitude's third-loop coefficients but not the logarithmic subtraction or the needed second-loop pair jets. The retained $x=0.01$ third-loop logarithmic jet likewise has no matching two-loop pair jet in the established scan records. These points are explicitly not tested; missing data are not invented and no new derivative engine is run to supply them.

All arithmetic here uses the stored numerical coefficients, with the analytic logarithm in (3) evaluated at 100-digit working precision. The input coefficients are rounded numerical data, so the extra arithmetic precision does not supply an error enclosure. The passes do not establish (1) elsewhere or at higher orders, and do not establish the graded representation. They are bounded necessary-condition tests with no observed violation.

## Reproduction

```sh
uv run research/six-point-complete-monotonicity/work/all-loop-moment/derivative-bound.py
```

The command only reads existing jets, performs the stated scalar algebra, and writes the new test artifact. The unchanged amplitude calculations are not repeated.
