# Physical and enveloping ladder comparison

Research date: 2026-11-15. The proposed uniform inequality \(H_O\ge H_P/4\) is false on the target domain \(P\). This is an obstruction to an auxiliary domination strategy, not a counterexample to the amplitude conjecture. The ordered-parameter identities obtained while exploring the comparison remain useful for combining the actual amplitude contributions.

Here

\[
H_O=-\frac{\mathcal O^{(2)}}{\sqrt\Delta},\qquad
H_P=-\frac{\mathcal O_2^{(1)}}{\sqrt\Delta},\qquad
D=H_O-\frac14H_P.
\]

Both \(H_O\) and \(H_P\) are separately CM on the entire positive octant by [the physical-ladder proof](../physical-ladder.md) and [the enveloping-ladder proof](../ladder-kernel.md). Complete monotonicity is not preserved by their subtraction.

## Exact origin obstruction

The exact leading degree-five logarithmic polynomials, extracted from the supplied weight-graded coproduct system, are

\[
H_O^{\rm top}=\frac14t_u^2t_v^2t_w,
\]

\[
H_P^{\rm top}=t_ut_vt_w
\left[\frac23(t_u^2+t_v^2)-t_ut_v\right],
\qquad t_x=\log(1/x).
\]

The extraction and amplitude-cancellation implications are recorded in [the three-loop cancellation route](../three-loop-cancellation.md). The scalar factor \(1/\sqrt\Delta\) equals \(1+O(u+v+w)\) at the origin and therefore does not alter these leading-power polynomials.

Consequently

\[
D^{\rm top}=t_ut_vt_w
\left[\frac12t_ut_v-\frac16(t_u^2+t_v^2)\right].
\]

On \((u,v,w)=(x^4,x,x)\), with \(t=\log(1/x)\), this gives

\[
\boxed{\quad D(x^4,x,x)=-\frac{10}{3}t^5+O(t^4)+O(xt^5)<0\quad(x\to0^+).\quad}
\]

The normal-crossing power-log expansion of the fixed-weight hexagon functions justifies the remainder form; the same expansion is detailed in [the mixed-derivative note](../three-loop-mixed.md). This path lies in \(P\) for sufficiently small positive \(x\), since its coordinate sum tends to zero and \(\Delta\to1\). Thus even the zeroth-order inequality for \(D\) fails.

More generally, on \((u,v,w)=(x^r,x,x)\), for fixed \(r>0\),

\[
\frac{H_O}{H_P}\longrightarrow
\frac{3r}{4(2r^2-3r+2)}.
\]

The limit tends to zero as \(r\to\infty\). Therefore no constant \(c>0\) can make \(H_O\ge cH_P\) hold uniformly on \(P\). A viable quantitative comparison must retain kinematic or parameter dependence, or combine additional amplitude terms.

The exact line identity \(D(1,1,w)=0\) for positive \(w\), and positive jets sampled at symmetric points, do not control the unbalanced logarithmic directions above. The parent-owned numerical files in this directory remain exploratory evidence at their stated points; they are not a global comparison certificate.

## Ordered rung measure

The physical-ladder recursion admits a simpler pushforward than the individual rung parameters suggest. Retain the parameter-only \(A_j,B_j,Q_j\) from [physical-ladder.md](../physical-ladder.md). Induction gives

\[
Q_j=1-\frac1{(1+A_j)(1+B_j)}.
\]

For one step, denote the previous values by \((a,b)\), and the new values by \((A,B)\). Set the local parameters

\[
r=\frac{A-a}{1+a},\qquad y=\frac{B-b}{1+b},\qquad
Q=1-\frac1{(1+a)(1+b)}.
\]

The original positive rung measure, after replacing its \(x\) parameter by \(r=(y+Q)/[x(1+y)]\), is

\[
\frac{dr\,dy}{r(1+y)+y+Q}.
\]

Since

\[
r(1+y)+y+Q=\frac{A+B+AB}{(1+a)(1+b)},
\qquad dr\,dy=\frac{dA\,dB}{(1+a)(1+b)},
\]

the conditional measure becomes

\[
\boxed{\quad\frac{dA\,dB}{A+B+AB},\qquad A\ge a,\ B\ge b.\quad}
\]

Thus the final measure is independent of the preceding point; only its lower limits retain that point. Define

\[
W_0(A,B)=1,\qquad
W_{n+1}(A,B)=\int_0^A\!\int_0^B
\frac{W_n(a,b)}{a+b+ab}\,da\,db.
\]

Then the full physical odd-ladder family has the ordered two-parameter representation

\[
\boxed{
H_L(u,v,w)=\int_0^\infty\!\int_0^\infty
\frac{W_{L-1}(A,B)}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB,
}
\]

where \(k(q,w)=\log(q/w)/(q-w)\). All \(W_n\) are nonnegative and kinematics-independent. This formula is an exact reorganization of the already established physical recursion, with the same normalization and convergence justification.

For the weight-five physical kernel, only

\[
W(A,B):=W_1(A,B)=\int_0^A\!\int_0^B\frac{da\,db}{a+b+ab}
\]

is needed. With \(a=e^\alpha-1\), \(b=e^\beta-1\), its integration measure becomes \((1-e^{-\alpha-\beta})^{-1}d\alpha d\beta\). Expanding this positive geometric series gives

\[
\begin{aligned}
W(A,B)={}&\log(1+A)\log(1+B)+\zeta_2\\
&-\operatorname{Li}_2\!\left(\frac1{1+A}\right)
-\operatorname{Li}_2\!\left(\frac1{1+B}\right)
+\operatorname{Li}_2\!\left(\frac1{(1+A)(1+B)}\right).
\end{aligned}
\]

## Common kernel for the comparison

The centered Mellin family in the enveloping proof can be expressed in the same final variables:

\[
J_s(u,v,w)=\frac1{\Gamma(1+s)\Gamma(1-s)}
\int_0^\infty\!\int_0^\infty
\frac{(B/A)^s}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB.
\]

This follows by reciprocating the original reduced hexagon parameters before the kinematic rescaling. In particular, the centered ratio \(uX/(vY)\) becomes \(B/A\), independently of \(u,v,w\).

Since \(H_P=4[s^2]J_s\), the difference is

\[
\boxed{
D(u,v,w)=\int_0^\infty\!\int_0^\infty
\frac{T(A,B)}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB,
}
\]

\[
T(A,B)=W(A,B)-\frac12\log^2(B/A)+\zeta_2.
\]

The weight \(T\) has both signs: it is positive at \(A=B\), while it becomes negative as one parameter tends to zero with the other fixed. No pointwise positive-weight comparison results. The analytic origin calculation above establishes that the signed integral itself can be negative in \(P\).

The common kernel remains a useful exact representation for the actual amplitude combination. It reduces the physical and enveloping terms to the same positive kinematic factor and places their competition entirely in explicit parameter weights. Future regrouping should preserve those weights and the other amplitude terms rather than replacing them by a uniform constant comparison.
