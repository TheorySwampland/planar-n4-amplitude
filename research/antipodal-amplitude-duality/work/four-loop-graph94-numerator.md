# Physical graph-94 heptacut numerator

The actual graph-94 numerator remains nonzero on the seven-cut defining the candidate elliptic fiber. Its twelve signed master substitutions reduce to a simple expression depending only on the active momentum \(c=\ell_c\):

\[
\boxed{N_{94}=s_{23}(q^2)^2
\big[(s_{12}-s_{13})c^2-2(s_{12}+s_{13})c\cdot p_2+s_{12}q^2\big].}
\tag{1}
\]

Here \(q^2=s_{12}+s_{13}+s_{23}\). This is a dimension-independent reduction on exactly the seven stated propagator equations, with spectator momenta \(b=\ell_b,d=\ell_d\) uncut. It does not replace the numerator by a scalar or impose the remaining propagator equations. The [elliptic-fiber analysis](four-loop-graph94-elliptic.md) uses the resulting meromorphic differential; (1) alone does not prove a non-MPL contribution survives in the full observable.

The exact parser, polynomial reduction, rational-point checks, and norm identity are in [four-loop-graph94-numerator.py](four-loop-graph94-numerator.py), with data in [four-loop-graph94-numerator.json](four-loop-graph94-numerator.json).

## Seven-cut reduction

The physical source is the fixed-generalized-gauge master solution in [2_FormFactor_MasterNumerators_Simplified.m](source/arxiv-2112.09123v2/2_FormFactor_MasterNumerators_Simplified.m), combined according to graph 94 in the [integrand inventory](four-loop-ff-cut-inventory.json). Its leading-color coefficient is \(-2\). The twelve signed master terms are parsed as polynomial data and transformed bilinearly before summation.

The seven cut propagators, in the original graph's one-based ordering, are \(1,3,6,7,8,12,13\):

\[
a^2=(a+b)^2=(q-a-b)^2=0,
\qquad(c-d-p_1)^2=(c-q)^2=(c-p_1)^2=0,
\qquad(a-c)^2=0.
\tag{2}
\]

With \(a_i=a\cdot p_i\), etc., these equations imply

\[
a^2=0,\quad a\cdot b=-\frac{b^2}{2},\quad
a\cdot c=\frac{c^2}{2},\quad c_1=\frac{c^2}{2},\quad
c\cdot d=\frac{d^2}{2}+d_1,
\]

\[
a_3=\frac{q^2}{2}-a_1-a_2-b_1-b_2-b_3,
\qquad c_3=\frac{q^2}{2}-c_2.
\tag{3}
\]

The script verifies all seven original propagator squares under (3). Twelve transformed master polynomials cancel to 27 monomials, which factor to (1). In particular, all active \(a\) dependence and all spectator \(b,d\) dependence disappear from this numerator restriction. The two remaining active propagator squares are retained:

\[
D_4=c^2,\qquad D_5=(q-b-c)^2=b^2-2b\cdot q+2b\cdot c.
\]

The four passive denominators are \(b^2,d^2,(d-p_2-p_3)^2,(d-p_2)^2\). They are never set to zero in this calculation.

## Rational spectator point

Use the exact matrices in the companion geometry note,

\[
p_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
p_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
p_3=\begin{pmatrix}2&3\\2&3\end{pmatrix},
\qquad
b=\begin{pmatrix}1&2\\3&5\end{pmatrix},\quad
d=\begin{pmatrix}2&1\\4&5\end{pmatrix}.
\]

Squared norms are determinants. Then \((s_{12},s_{13},s_{23})=(1,3,2)\) and the normalized external point is \((u,v,w)=(1/6,1/3,1/2)\), in the open simplex. The spectator momenta are not physical external legs and are left off shell.

Define \(J_z=3z^2-6z-2\) and \(J_t=2t^2-4t+3\). The six separate triple-cut equations have the rational parametrizations

\[
a=-\frac1{J_z}\begin{pmatrix}3z-2&3z-4\\z(3z-2)&z(3z-4)\end{pmatrix},
\]

\[
c=\begin{pmatrix}
1+2(2t-1)/J_t&(8t-7)/J_t\\
2t(2t-1)/J_t&t(8t-7)/J_t
\end{pmatrix}.
\]

The remaining mixed cut is \((a-c)^2=F_0/(J_zJ_t)=0\), where

\[
F_0=(30t^2-45t+24)z^2+(-44t^2+43t-18)z-16t^2+20t.
\tag{4}
\]

The direct physical numerator and active denominators are

\[
N_{94}=-\frac{144(6t^2+5t-7)}{J_t},\quad
D_4=\frac{t(8t-7)}{J_t},\quad
D_5=-\frac{(t+1)(4t-5)}{J_t}.
\tag{5}
\]

The passive denominator product is \(-96\). No common factor cancels between the numerator and either active denominator. Thus the coefficient used in the fiber differential is

\[
R(t):=\frac{N_{94}}{D_4D_5}
=\frac{144J_t(6t^2+5t-7)}{t(8t-7)(t+1)(4t-5)}.
\tag{6}
\]

This convention for \(R\) excludes the passive product, color coefficient, and oriented cut Jacobian. The main fiber note fixes the overall nonzero scalar normalization. Such a scalar does not affect a test for exactness or an algebraic logarithm.

## Natural logarithm test

Taking the discriminant of (4) in \(z\) gives

\[
Y^2=D(t)=3856t^4-9064t^3+8569t^2-3468t+324.
\]

Let \(Q(t)=t(8t-7)(t+1)(4t-5)\) and \(k(t)=68t^2-73t+18\). There is an exact norm identity

\[
D(t)-k(t)^2=-24Q(t).
\tag{7}
\]

Therefore one natural algebraic logarithm has precisely the four finite pole pairs of (6):

\[
d\log\frac{Y-k}{Y+k}
=\frac{D'k-2Dk'}{D-k^2}\,\frac{dt}{Y}.
\tag{8}
\]

The physical \(R(t)\) is not a constant multiple of the coefficient in (8), as checked exactly. This excludes this one simple logarithmic primitive, not every possible algebraic logarithm; the stronger residue-divisor test belongs to the companion analysis.

The residues of \(R(t)dt/Y\) on the sheets with positive rational \(Y\) at the four poles are

| \(t\) | \(Y\) | Residue |
| --- | ---: | ---: |
| \(0\) | \(18\) | \(-24/5\) |
| \(7/8\) | \(99/16\) | \(-12/5\) |
| \(-1\) | \(159\) | \(96/265\) |
| \(5/4\) | \(33\) | \(69/55\) |

The opposite sheets carry the negatives. Clearing denominators and removing the common integer factor gives weights \((-4664,-2332,352,1219)\) on the four point differences \(P_i^+-P_i^-\). Identity (7) makes their equal-weight sum principal. The physical unequal-weight combination requires a separate Jacobian or period analysis; a genus-one denominator alone is insufficient.

```sh
uv run research/antipodal-amplitude-duality/work/four-loop-graph94-numerator.py
```
