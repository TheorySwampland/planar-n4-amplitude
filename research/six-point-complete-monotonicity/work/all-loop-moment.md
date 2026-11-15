# Graded moment route

Research date: 2026-11-15. A single random CM field is rigorously excluded by the exact one- and two-loop amplitude. A positive resolvent mixture in the coupling is also excluded. A graded Gaussian operator construction remains a precise conditional mechanism that permits negative connected mixed derivatives while preserving all full-amplitude signs. It requires infinitely many effective modes near the origin and obeys a sharp, independently testable inequality involving the physical two- and three-loop logarithms. No such operator representation of the amplitude has been constructed. The new derivations await independent review.

## Fixed normalization

Throughout this note,

\[
\mathcal E(a;x)=\exp\left(R_6(a;x)-\frac{\gamma_K(a)}8Y(x)\right),
\qquad x=(u,v,w)\in P,
\]

is exactly the noncosmic ratio and coupling in [the task](../input/38-six-point-complete-monotonicity.md). Set

\[
f_L=(-1)^L\mathcal E^{(L)},\qquad
\mathcal E(-z)=\sum_{L\ge0}z^Lf_L,
\qquad
\log\mathcal E(-z)=\sum_{L\ge1}z^Lh_L.
\]

In particular,

\[
f_0=1,\quad h_1=f_1=Y/2,\quad
h_2=f_2-f_1^2/2,\quad
h_3=f_3-f_1f_2+f_1^3/3.
\]

All identities below are coefficientwise formal statements. They require no convergence of the loop expansion and allow no additional coupling-dependent finite factor.

## Two excluded simpler constructions

The [kinematic obstruction](all-loop-moment/obstruction.md) proves that there is no fixed positive probability space and pathwise CM field $X(x)$ with $f_L=\mathbb E[X^L]/L!$, even locally in $P$ and only through $L=2$. The separable mean $f_1$ forces every sample's mixed second finite difference to vanish, hence $X$ is additive in the three coordinates. Its square has no three-variable term. The actual amplitude instead satisfies

\[
\partial_{uvw}f_2
=-\frac14(\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw})<0.
\]

This excludes, in particular, a single positive Gaussian quadratic field whose matrix kernel has all signed derivatives positive semidefinite. It does not exclude a separate coupling-Laplace measure at each kinematic point; such measures need not admit a common CM sample field.

A second, distinct failure is a positive resolvent mixture $\mathcal E(a;x)=\int(1+a\lambda)^{-1}d\mu_x(\lambda)$ with a probability measure on $\lambda\ge0$. It would imply $f_2\ge f_1^2$. The exact fixed-loop diagonal origin data, with $t=-\log x$, instead give

\[
f_2-f_1^2=h_2-\frac12h_1^2
=-\frac9{32}t^4+O(t^2)<0.
\]

The [moment diagnostic](all-loop-moment/moment-test.md) records this analytic obstruction and bounded tests of other necessary coupling-moment inequalities. Passing scalar Hankel tests does not repair the separate kinematic obstruction.

## Positive matrix theorem

For a smooth real symmetric matrix field $A(x)$, call the required property

\[
A_\alpha(x):=(-1)^{|\alpha|}\partial^\alpha A(x)\succeq0
\qquad\text{for every multiindex }\alpha\ge0.
\tag{1}
\]

This is an inequality on the specified bounded domain. No positive Laplace representation on the full octant is inferred from it. Let $Z$ be a fixed standard real Gaussian vector and $Q_\alpha=Z^TA_\alpha Z$. Each $Q_\alpha$ is nonnegative. The Gaussian identity gives

\[
F(a;x)=\mathbb E e^{-aZ^TA(x)Z}
=\det(I+2aA(x))^{-1/2}.
\]

Its signed coefficients are $F_L=\mathbb E Q_0^L/L!$, and the full differentiated coefficient has the positive expression

\[
\boxed{
(-1)^{|\alpha|}\partial^\alpha F_L
=\frac1{L!}\sum_{\alpha_1+\cdots+\alpha_L=\alpha}
\binom{\alpha}{\alpha_1,\ldots,\alpha_L}
\mathbb E\prod_{j=1}^LQ_{\alpha_j}\ge0.
}
\tag{2}
\]

Local smoothness supplies all finite-dimensional Gaussian domination needed to differentiate each fixed coefficient. This proves every loop and derivative sign for $F$. The physical obstruction above shows that this ungraded theorem cannot be applied directly to $\mathcal E$.

The elementary Gaussian integral is the same determinantal mechanism used in Scott–Sokal's primary treatment of inverse determinant powers; their results also explain why arbitrary exponents of a determinant cannot be substituted without a positivity condition. The present argument uses only the real Gaussian exponent $-1/2$ and proves its coefficient statement directly. [Scott–Sokal, arXiv:1301.2449v3, Theorem 1.2 and section 4.3](https://arxiv.org/html/1301.2449v3#S4.SS3).

## Exact noncommuting example

The logarithmic failure at three loops is compatible with (2) for other functions. Let $P_1,P_2,P_3$ be the rank-one projectors onto

\[
e_1=(1,0),\qquad e_2=(1/2,\sqrt3/2),\qquad
e_3=(-1/2,\sqrt3/2),
\]

and put $A=I-uP_1-vP_2-wP_3$. On the positive simplex $S$, one has $A\succeq(1-u-v-w)I>0$. Its negative first derivatives are the three projectors and every higher derivative vanishes, so (1) holds. The exact scalar function is

\[
F(a;x)=\left[
1+2a(2-u-v-w)
+4a^2\left(1-u-v-w+\frac34(uv+uw+vw)\right)
\right]^{-1/2}.
\tag{3}
\]

Write $\log F(-z)=\sum z^L H_L$. Then

\[
H_L=\frac{2^{L-1}}L\operatorname{Tr}A^L.
\]

The projectors have $\operatorname{Tr}(P_iP_j)=1/4$ for distinct indices, but $\operatorname{Tr}(P_1P_2P_3)=-1/8$. Consequently

\[
\boxed{-\partial_{uvw}H_3=-1<0,\qquad
-\partial_{uvw}F_3=\frac32>0.}
\tag{4}
\]

Every full coefficient $F_L$ is nevertheless CM by (2). The exact polynomial identities are reproduced by [gaussian.py](all-loop-moment/gaussian.py), with [its rational result](all-loop-moment/gaussian.json). This example proves that requiring positivity of connected trace cycles would discard a valid full-coefficient mechanism. It does not represent the physical amplitude: its two-loop full-support derivative vanishes, exactly as the physical obstruction predicts for a single field.

The bounded symbolic check was run once successfully with `uv run --with sympy python research/six-point-complete-monotonicity/work/all-loop-moment/gaussian.py`; it verifies (3)–(4) and the sharp equality case of (11).

## Graded sufficient theorem

Introduce operator fields $A_r(x)$ for $r\ge1$, each satisfying (1), and define the formal operator

\[
A(z;x)=\sum_{r\ge1}z^rA_r(x),\qquad Q_r=Z^TA_rZ.
\]

Then

\[
\boxed{
F(-z;x)=\mathbb E\exp\left(\sum_{r\ge1}z^rQ_r(x)\right)
=\det(I-2A(z;x))^{-1/2}
}
\tag{5}
\]

has coefficient

\[
\boxed{
F_L=\sum_{m_1+2m_2+\cdots+Lm_L=L}
\frac{\mathbb E\prod_{r=1}^LQ_r^{m_r}}
{\prod_{r=1}^Lm_r!}.
}
\tag{6}
\]

The sum is finite at fixed $L$. Every term and every signed coordinate derivative is nonnegative by the same product argument as (2). Thus an exact identification of (5) with the specified amplitude would prove the full proposition without requiring CM of its logarithmic coefficients.

A trace-class operator version is valid under local trace-norm $C^\infty$ control of all the $A_r$ and their signed derivatives. One can define Gaussian quadratic forms from finite orthogonal compressions; positivity survives their $L^p$ limits, and Gaussian moment bounds in terms of the local trace norms control every fixed product and derivative in (6). Equivalently one may include this locally smooth, moment-dominated positive finite-rank approximation explicitly among the hypotheses. No infinite sum over $L$ is needed.

This is a sufficient representation theorem, not a construction of the $A_r$ from gauge theory. Its normalization is fixed by requiring equality of the original $h_L$, beginning with

\[
\boxed{
\begin{aligned}
h_1&=\operatorname{Tr}A_1,\\
h_2&=\operatorname{Tr}A_2+\operatorname{Tr}A_1^2,\\
h_3&=\operatorname{Tr}A_3+2\operatorname{Tr}(A_1A_2)
+\frac43\operatorname{Tr}A_1^3.
\end{aligned}}
\tag{7}
\]

At general order the required residual is

\[
\operatorname{Tr}A_L=h_L-
\sum_{k=2}^L\frac{2^{k-1}}k
\sum_{r_1+\cdots+r_k=L}
\operatorname{Tr}(A_{r_1}\cdots A_{r_k}).
\tag{8}
\]

It must be a nonnegative CM trace, with compatible operator factors for all earlier fields. Choosing a new unknown field at each loop without establishing these conditions is not an all-loop argument.

## Physical support and rank requirement

Since the physical $h_1=Y/2$ is separable, positivity of $\partial_{uv}A_1$ and its zero trace forces $\partial_{uv}A_1=0$, and cyclically. Thus $A_1$ is locally additive. It follows that $\operatorname{Tr}A_1^2$ has no three-variable derivative. The second matching equation in (7) therefore forces

\[
\boxed{
-\partial_{uvw}\operatorname{Tr}A_2
=\frac14(\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw})>0.
}
\tag{9}
\]

A viable graded kernel must introduce a genuine three-variable interaction at order two; a separable cusp spectrum alone cannot do this.

There is also a sharp obstruction to a fixed finite matrix size. For an $N$-dimensional positive $A_1$, (7) implies

\[
h_2\ge\operatorname{Tr}A_1^2
\ge\frac{(\operatorname{Tr}A_1)^2}{N}
=\frac{h_1^2}{N}.
\]

On the small positive diagonal the exact first two origin coefficients give

\[
h_1=\frac34t^2+O(1),\qquad
h_2=\frac32\zeta_2t^2+O(1),\qquad t=-\log x.
\]

Hence every fixed $N$ eventually fails. For a trace-class realization, its effective rank must obey

\[
\boxed{
\frac{(\operatorname{Tr}A_1)^2}{\operatorname{Tr}A_1^2}
\ge\frac{h_1^2}{h_2}
\sim\frac{3}{8\zeta_2}t^2.
}
\tag{10}
\]

This does not exclude an infinite operator construction or a more general graded non-Gaussian field. It rules out a finite-dimensional Gaussian solution on all of $P$, even if its matrices depend on the kinematics.

## Sharp third-order necessary inequality

The graded construction makes a new falsifiable prediction for the actual lower-loop functions. Let $D_\alpha=(-1)^{|\alpha|}\partial^\alpha$ and choose any $i,j,k\ge1$. By additivity, the only surviving signed derivatives of $A_1$ are single-coordinate fields

\[
B_u=D_{(i,0,0)}A_1,\quad
B_v=D_{(0,j,0)}A_1,\quad
B_w=D_{(0,0,k)}A_1,
\]

which are positive semidefinite. The two-factor trace in $h_3$ has nonnegative signed derivatives: every Leibniz term is a trace of a product of two positive matrices. The $A_3$ term is nonnegative as well. The cubic term gives precisely six permutations, and therefore

\[
D_{(i,j,k)}h_3\ge8\operatorname{Re}\operatorname{Tr}(B_uB_vB_w).
\]

For positive matrices $B,C,D$,

\[
|\operatorname{Tr}(BCD)|
\le\sqrt{\operatorname{Tr}(BC)\operatorname{Tr}(CD)\operatorname{Tr}(DB)}.
\]

Indeed apply the Hilbert-Schmidt product bound to $B^{1/2}C^{1/2}$, $C^{1/2}D^{1/2}$, and $D^{1/2}B^{1/2}$. Meanwhile (7) gives $D_{(i,j,0)}h_2\ge2\operatorname{Tr}(B_uB_v)$, and cyclically. Combining these inequalities yields

\[
\boxed{
\bigl[\max\{-D_{(i,j,k)}h_3,0\}\bigr]^2
\le8\,
(D_{(i,j,0)}h_2)
(D_{(0,j,k)}h_2)
(D_{(i,0,k)}h_2).
}
\tag{11}
\]

There are no extra factorials in (11): additivity leaves exactly two assignments in each pair derivative and six in the cubic derivative. The example (3) saturates the constant $8$ at $(i,j,k)=(1,1,1)$, so the bound is sharp under the stated hypotheses.

The known diagonal origin failure of logarithmic CM is compatible with (11). There $h_{3,uvw}\sim3t^3/(8x^2)$, whereas $h_{2,uv}\sim\zeta_2/(4x^2)$ and cyclically. The ratio of the left side to the right side is asymptotic to $9x^2t^6/(8\zeta_2^3)$ and tends to zero. This is a compatibility check, not a proof of (11) throughout $P$ or at every derivative order. Any strict violation of (11) would exclude the entire graded Gaussian mechanism just formulated, without refuting amplitude CM.

[The bounded derivative diagnostic](all-loop-moment/derivative-bound.md) reuses 60 previously computed full-support Taylor coefficients through total order six at the three diagonal points $x=0.001,0.1,0.24$. All available inequalities pass; 21 have a nonzero left side, and the largest ratio is approximately $0.02728818$, at $x=0.1$ and index $(2,2,2)$. The input jets lack rigorous error bounds, so these are numerical consistency tests only. The note fixes the negative-coordinate Taylor convention and exact factorial cancellation and records the unavailable asymmetric data explicitly. No transport or derivative engine was rerun.

## Relation to the origin determinant

The origin paper derives its proposed limiting resummation from an infinite-dimensional Gaussian integral after a Fredholm-determinant transformation on the Goldstone sheet. It expressly restricts the Gaussian truncation to the origin; its variables, coupling dependence, and framing are not the fixed positive fields in (5). Thus that representation does not establish the missing operator identity. [Basso–Dixon–Papathanasiou, arXiv:2001.05460v2, section III and appendix A](https://arxiv.org/html/2001.05460v2#A1).

The exact finite-normalization conversion and the omitted-power-correction issue remain those in [the origin note](origin.md) and [the OPE route](all-loop-representation.md). In particular, the Gaussian origin model has no information about the nonzero two-loop full-support derivative in (9). An operator construction for the complete amplitude must retain it and the finite BDS-like normalization.

The two version-locked author sources are retained under [source/](all-loop-moment/source/), with original archive names, download URLs, and content hashes in [the manifest](all-loop-moment/source/manifest.json). Their filenames have identifying prefixes; the source contents are unedited reference material.

## Remaining constructive question

The useful remaining question is whether an amplitude-preserving reorganization supplies trace-class fields $A_r$ satisfying (1), (7)–(9), and the exact finite normalization. This is more specific than asking for positive scalar loop integrals: noncommuting cycles must encode the negative connected contribution, while the full Gaussian moments remain positive. The rank growth (10) and derivative inequality (11) constrain such a proposal before a high-loop construction is attempted.

No physical kernel satisfying these requirements is presently known here. The established output is the coefficientwise sufficient theorem, an explicit mechanism for connected-sign compensation, the excluded simpler models, the effective-rank requirement, and the sharp graded necessary inequality. The all-loop amplitude proposition remains unresolved.
