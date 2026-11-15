# NMHV endpoint divisor geometry

Date: 2026-11-15. Exact norm and root-discriminant extraction completes the generic negative-sector scale geometry of the retained NMHV alphabet. It also finds two additional positive-sector logarithmic collisions next to the left spurious prefactor pole, at longitudinal separations of order \(h^3\) and \(h^4\). Their required coefficient tensors are now evaluated in the [nested source calculation](qbar-nmhv-spurious-deep.md), with exact leading cancellation in both charts; the five earlier regional calculations alone were insufficient.

This note concerns divisor geometry. It does not independently establish a uniform integral limit or a Ward identity.

## Input

[qbar-nmhv-divisor.wl](qbar-nmhv-divisor.wl) pulls the logarithmic arguments of all 88 retained letters through the exact finite \((\epsilon,\tau)\) insertion. Conjugating the appearing radical and using the five exact root squares gives rational norms of all 124 arguments, with no residual radicals. The 64 distinct nonconstant longitudinal or transverse norm factors are stored in [qbar-nmhv-divisor.json](qbar-nmhv-divisor.json). The five root squares contribute eight factors, one of which is absent from that norm list, giving a conservative union of 65 divisors.

The actual two-loop coefficient input and its cyclic closure use 78 letters; the additional absent letters are 27–34, 55 and 56. Their arguments use 52 of the norm factors. Adding all five root discriminants gives 56 factors. The analysis below retains the conservative 65-factor superset. [qbar-nmhv-norm.json](qbar-nmhv-norm.json) records each original argument, its exact norm, its original and active letter owners, and its one-based indices in the 64-factor norm list. Those indices agree with the first 64 rows of the combined divisor table.

## Negative scale

For \(\epsilon=-h\), \(\tau=h^aT\), all exact Newton balances of the 65 factors are

\[
a\in\{-1,0,1,2\}.
\]

The active subset has the same balances. Thus the previously computed \(\tau=T/h^2\) right chart lies beyond the last generic right balance; it is not another Newton edge. There is, however, a genuinely active additional left scale \(\tau=h^2T\).

Write \(s=1-u\), \(w=1-u-v\). Up to nonzero external factors, the nonconstant longitudinal factors of the negative left front \(a=1\) are

\[
T,\quad T+\frac{w}{1-v},\quad T+\frac{u+v}{v},\quad T+1,\quad T+1+u,\quad T+\frac1s.
\]

They have no positive \(T\) zero. At \(a=2\) the only additional factor is \(1+uT\), also nonzero on the positive ray. This scale occurs in norm divisor 44, owned by active letters 50 and 75, and divisor 45, owned by active letter 38:

\[
\begin{aligned}
D_{44}&=\epsilon^2\tau(u+v+1)+\epsilon^2-\epsilon\tau^2(v+1)-\epsilon\tau(u+v+2)+\tau^2+u\tau,\\
D_{45}&=\epsilon^2-2\epsilon\tau+\tau^2+u\tau.
\end{aligned}
\]

Both become \(h^2(1+uT)+O(h^3)\). In this chart the left rational measure has an extra positive power from \(d\tau=h^2dT\), relative to its \(O(h^{-1})\) kernel. It therefore does not by itself demand a new unsuppressed regional symbol.

The right front \(a=-1\) has the positive collision locations

\[
T=\frac{s}{v},\quad\frac{u}{1-v},\quad1,\quad\frac1{u+v},\quad u+v.
\]

All five locations occur in the active input. The first two are the already identified right prefactor neighborhoods. The root collision is \(T=1/(u+v)\). The additional logarithmic collisions \(T=1\) and \(T=u+v\) come, for example, from active letters 14 and 51 respectively. They require the usual local logarithmic-growth treatment, although they do not coincide generically with an enhanced rational measure.

## Corner

[qbar-nmhv-divisor.py](qbar-nmhv-divisor.py) checks every factor in the following five toric corners. After removal of its minimum monomial power, every factor has a nonzero corner coefficient.

| Corner | Substitution |
| --- | --- |
| Deep left | \(\epsilon=-x,\ \tau=x^2y\) |
| Left overlap between scales 2 and 1 | \(\epsilon=-xy,\ \tau=xy^2\) |
| Left overlap between scales 1 and 0 | \(\epsilon=-xy,\ \tau=y\) |
| Right overlap between scales 0 and \(-1\) | \(\epsilon=-xy,\ \tau=1/x\) |
| Deep right | \(\epsilon=-x,\ \tau=1/(xy)\) |

The only external factors in these corner coefficients are \(u,v,1-u,1-v,u+v,w\), and, in the first two corners, \(1+u\). They are uniformly nonzero on compact subsets of the open simplex. Thus no additional negative-sector endpoint scale is hidden at these corner intersections. The individual corner orders and units, and every front factor, are retained in [qbar-nmhv-divisor-balance.json](qbar-nmhv-divisor-balance.json).

Finite positive \(T\) collisions on a front are a separate matter from its corner intersections. The right front list above explicitly retains them.

## Physical pole

In the positive physical channel chart

\[
\epsilon=h,\qquad\tau=h\left(\frac{u+v}{v}+Y\right),
\]

all 65 factors are monomials in \(h,Y\) times analytic units at the corner. The unit factors are only \(u,v,1-u,1-v,u+v,w\). There is therefore no further approaching norm or root divisor at this physical pole beyond the displayed normal-crossing factors. This strengthens the applicability of the already computed physical-pole coefficient cancellation.

## Spurious pole

The left spurious denominator is norm divisor 8,

\[
P(\epsilon,\tau)=\epsilon^2\tau(u+v)-\epsilon\tau^2v-\epsilon\tau(u+v-1)+\epsilon+\tau(u-1).
\]

Its derivative in \(\tau\) at \((0,0)\) is \(-s\), so it has a unique analytic small root \(\tau_p(h)\). The expansion through fourth order is

\[
\tau_p(h)=\frac h s+\frac{h^2w}{s^2}+\frac{h^3w(1-v)}{s^3}+\frac{h^4w(1-3v+v^2-u^2)}{s^4}+O(h^5).
\]

Exactly three of the 65 divisors vanish on the apparent pole of the previously computed chart \(\tau=h/s+h^2T\), namely indices 8, 19 and 46. The latter two are genuine additional active logarithmic divisors:

\[
\begin{aligned}
D_{19}&=\epsilon^3(u+v)-\epsilon^2\tau v+\epsilon\tau(u^2+uv-2u-v+1)+\epsilon(1-u)-\tau s^2,\\
D_{46}&=\epsilon\tau(u+v-1)-\epsilon+\tau s.
\end{aligned}
\]

Divisor 19 is owned by letter 39; divisor 46 by letters 52 and 81. Their small roots separate from the prefactor pole by

\[
\tau_{46}(h)-\tau_p(h)=-\frac{uw}{s^3}h^3+O(h^4),\qquad
\tau_{19}(h)-\tau_p(h)=-\frac{uw^2}{s^4}h^4+O(h^5).
\]

These contacts are also seen in the exact resultants

\[
\begin{aligned}
\operatorname{Res}_\tau(P,D_{19})&=-\epsilon^4w^2(s+\epsilon u)(\epsilon(u+v)-u),\\
\operatorname{Res}_\tau(P,D_{46})&=-\epsilon^3w(\epsilon(u+v)-u).
\end{aligned}
\]

No root-discriminant factor collides with this pole. The refinements are therefore rational logarithmic-letter collisions on an unramified local algebraic cover. They still matter: the simple prefactor measure becomes logarithmic at each pole-centered refinement, so a shrinking longitudinal width alone does not prove suppression.

There is a terminal clearance after the fourth-order contact. Substituting \(\tau=\tau_p(h)|_{h^4}+h^5T\) gives a nonzero leading factor independent of \(T\) for every one of the other 64 divisors. Their external factors are only \(u,v,1-u,1-v,u+v,w,1+w\). Since \(P\) itself is a valid local coordinate, exact centering at \(\tau_p(h)\) makes all deeper pole refinements normal crossings, with no further approaching letter zero. The root series, resultants and complete terminal table are stored in [qbar-nmhv-pole-clearance.json](qbar-nmhv-pole-clearance.json).

The [nested source calculation](qbar-nmhv-spurious-deep.md) evaluates the combined leading NMHV source in both the \(h^3\) and \(h^4\) charts and finds exact cancellation, including regulator logarithms. Together with this finite collision hierarchy, it supplies the geometric termination used in the [uniform endpoint argument](qbar-nmhv-uniform.md). The earlier \(h^2\) chart alone could not replace these evaluations.

## Reproduction

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-divisor.wl
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-divisor.py
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-pole-clearance.py
```

These scripts extract new geometry from the retained exact insertion and alphabet. They do not rerun any completed bulk source integral or alter the independently supplied symbol tensors.
