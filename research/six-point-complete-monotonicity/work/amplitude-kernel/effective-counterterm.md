# Effective counterterm

Research date: 2026-11-15. The sign-adjusted effective counterterm

\[
F=-C_{\rm eff}=-C-C_{\rm b}-C_{\rm R}
\]

is now proved strictly completely monotone on \((0,1)^3\), hence on \(S\) and the problem's smaller domain \(P\). [The completed theorem](effective-cm.md) combines uniform bounds for every infinite coefficient family with thirty exact finite certificates. This note preserves the boundary formulas, exact coefficient formulation, and obstructions to stronger shortcuts that led to that proof. The derivation awaits independent review.

The definitions and normalizations are those of [amplitude-kernel.md](../amplitude-kernel.md). In particular,

\[
C_{\rm R}=\frac1{16uvw}\sum_{\rm cyc}
\left[u(1-u)G_u+v(1-v)G_v-(u+v)G\right],
\]

\[
G=I_W+3I_m=\frac{\Psi^{(2)}+3N}{1-u-v}.
\]

The apparent denominator is removable in the positive bivariate domain. The established positive representations show that \(G\) and \(-C_{\rm R}\) are CM in their stated domains. CM of \(F\) cannot be inferred by subtracting the separately CM functions \(C\) and \(C_{\rm b}\).

## Exact reference value

At the Euclidean point \((1,1,1)\), the line formulas give

\[
\Phi_6(1,1,1)=2\zeta_2,
\qquad \Psi^{(2)}(1,1)=-\frac74\zeta_4,
\qquad N(1,1)=-\frac74\zeta_4.
\]

Hence \(G(1,1)=7\zeta_4\). In \(C_{\rm R}\), the differentiated terms vanish because their coefficients are \(u(1-u)\) and \(v(1-v)\). The other contributions are

\[
-C_{\rm R}(1,1,1)=\frac{21}{8}\zeta_4,
\qquad C(1,1,1)=\frac34+\frac18\zeta_2,
\qquad C_{\rm b}(1,1,1)=\frac98\zeta_2.
\]

Therefore

\[
\boxed{F(1,1,1)=\frac{21\zeta_4-10\zeta_2-6}{8}>0.}
\]

For an elementary exact lower bound, \(\zeta_4>27/25\) and \(\zeta_2<5/3\) give \(F(1,1,1)>1/600\). These zeta bounds follow from a finite positive partial sum and the integral test, respectively. The value is approximately \(0.03493090493\).

This point lies outside \(S\). It fixes the reference datum used in the completed cube Taylor argument; the global sign conclusion follows from that argument's all-index coefficient theorem.

## Controlled small-variable limit

[effective-boundary.md](effective-boundary.md) derives the one- and two-small-variable asymptotics directly from the exact pentaladder expression and the scalar-hexagon kernel. With \(t=-\log u\), \(s=-\log v\), and \(r=-\log w\), it gives

\[
16uvwF=A(u)sr+B(u)(s+r)+D(u)+\text{power corrections},
\]

\[
A(u)=\frac{2(1+u)(-\log u)}{1-u},\qquad
B(u)=\zeta_2+
\frac{(1+u)\operatorname{Li}_2(1-u)-u\log^2u}{1-u}.
\]

Both \(A(u)/u\) and \(B(u)/u\) are CM on their stated intervals, with a proof for every derivative order. The undetermined constant coefficient \(D(u)\) is not promoted to a positive function.

For fixed positive \(u,v\) and \(w\to0\), the cubic and quadratic powers of \(\log(1/w)\) cancel exactly, leaving

\[
16uvwF=D_1(u,v)\log(1/w)+O(1),
\]

\[
D_1=B(u)+B(v)-2\zeta_2
+t_ut_v\left[\frac{1+3u}{1-u}+\frac{1+3v}{1-v}\right].
\]

The coefficient \(D_1/(uv)\) is CM on the unit square. The proof remains controlled toward a compact portion of the collinear face \(u+v=1\). These statements imply the required eventual signs at each fixed derivative order in their specified limiting regimes. They do not produce a common neighborhood valid for all derivative orders. The interior theorem is established separately by [the complete coefficient proof](effective-cm.md).

## Why the prefactor must remain

A tempting stronger claim would be CM of the numerator

\[
J=16uvwF.
\]

That claim is false on \(P\). Define

\[
A_0(u)=\frac12(1+3u)\ell(u),\qquad
\ell(u)=\frac{-\log u}{1-u}.
\]

After multiplying by \(16uvw\), all terms from \(C_{\rm R}\) are bivariate. The only remaining contributions to \(J_{uvw}\) arise from the squared cross-ratio logarithms and from \(\epsilon\Phi_6\). Direct differentiation gives the exact identity

\[
\boxed{
J_{uvw}=2\sum_{\rm cyc}\frac{A_0'(u)}{vw}
-\epsilon\Phi_{6,uvw}
+\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw}.
}
\]

At \(u=v=w=1/5\),

\[
A_0'(1/5)=\frac{25}{8}\log5-5>0,
\qquad\epsilon=\frac25>0.
\]

The elementary inequality \(\log5>8/5\) follows, for example, by retaining four positive terms of \(2\operatorname{arctanh}(2/3)\). Every scalar-hexagon term in the boxed expression is nonnegative by its established CM theorem. Hence

\[
J_{uvw}(1/5,1/5,1/5)>0,
\]

contradicting the CM requirement \(-J_{uvw}\ge0\). This point lies in \(P\), since \(\Delta=(1-x)^2(1-4x)>0\) at \(x=1/5\).

This is an auxiliary obstruction only. Multiplication by \(uvw\) does not preserve CM. The completed theorem proves CM of the full effective counterterm with its \((uvw)^{-1}\) prefactor retained, so the distinction is essential.

## Global coefficient formulation

The functions entering \(F\) are analytic in the polydisk \(|1-u|,|1-v|,|1-w|<1\), on the fixed Euclidean branches. The positive integral formulas for \(G\) and \(\Phi_6\), together with the elementary/HPL formulas, make this domain explicit. The now-proved positive Taylor coefficients at \((1,1,1)\) establish CM of \(F\) on the full unit cube, a sufficient stronger result for \(S\).

Write

\[
G(1-z,1-y)=\sum_{m,n\ge0}g_{mn}z^my^n,
\qquad g_{mn}\ge0.
\]

The exact coefficient of \(16(-C_{\rm R})\) at multiindex \((i,j,k)\) is

\[
A_{ij}+A_{jk}+A_{ki},
\qquad
A_{ij}=(i+1)\sum_{n=0}^jg_{in}+(j+1)\sum_{m=0}^ig_{mj}.
\]

The coefficients of \(16(C+C_{\rm b})\) are explicit finite harmonic sums plus cumulative scalar-hexagon coefficients. [effective-series.md](effective-series.md) records the full formula, the finite recurrences, and the rational implementation. Every coefficient of \(16F\) reduces to a rational linear combination of \(\zeta_4\), \(\zeta_2\), and 1. No numerical continuation of the amplitude is needed for that formulation.

One useful positive compact-domain moment follows directly from the Schwinger formula for \(I_s\). If \(g_{s,ij}\) is its coefficient at \((1-u)^i(1-v)^j\), set \(x=q\alpha\), \(y=q\beta\), \(t=q(1-\alpha-\beta)\) in that formula. The radial integral gives

\[
\boxed{
g_{s,ij}=\binom{i+j}{i}
\int_{\alpha,\beta\ge0,\,\alpha+\beta\le1}
\alpha^i\beta^j(1-\alpha)^{s-1}(1-\beta)^{-s-1}
\,d\alpha\,d\beta.
}
\]

Its \(s^2\) coefficient is the positive moment for \(I_m\), with density

\[
\frac12\binom{i+j}{i}
\frac{\alpha^i\beta^j}{(1-\alpha)(1-\beta)}
\log^2\frac{1-\alpha}{1-\beta}.
\]

The global proof is a coefficient-domination inequality between these bivariate moments, the physical rung moments, and the displayed harmonic/scalar-hexagon counterterms. [The completed proof](effective-cm.md) retains the full cyclic combination. Positivity of the separate summands before subtraction would be insufficient.

## Obstruction to a positive Laplace measure

The new inverse-Laplace proof for the combined Mellin logarithmic sector does not extend unchanged to \(F\). Unlike that sector, \(F\) is negative far outside the unit cube. On the large diagonal \(u=v=w=x\), \(x\to\infty\),

\[
\boxed{F(x,x,x)\sim-\frac{3\log^3x}{32x^3}<0.}
\]

Here is a bound controlling every term in this statement. The exact line formula gives

\[
\Phi_6(1,1,x)
=\frac{2\zeta_2H_1(1-x)-H_{101}(1-x)}{1-x}
\sim\frac{\log^3x}{6x}.
\]

Indeed \(H_1(1-x)=-\log x\), and
\(H_{101}(1-x)=\log^3x/6+O(\log x)\), directly from its one-dimensional integral. Thus

\[
C_{\rm b}(x,x,x)\sim\frac{3\log^3x}{32x^3}.
\]

The elementary part of \(C\) is only \(O(x^{-4}\log^3x)\). For its scalar part use the positive common kernel and \(q=(1+xA)(1+xB)\ge x^2AB\), \(S=A+B+AB\ge A+B\). Since \(k(q,x)\) decreases in \(q\),

\[
\begin{aligned}
\Phi_6(x,x,x)
&\le\int_0^\infty\!\int_0^\infty
\frac{k(x^2AB,x)}{A+B}\,dA\,dB\\
&=x^{-3/2}\int_0^\infty\!\int_0^\infty
\frac{k(ab,1)}{a+b}\,da\,db
=\frac{\pi^3}{2x^{3/2}}.
\end{aligned}
\]

For the last integral use \(a=\sqrt p\,e^s\), \(b=\sqrt p\,e^{-s}\), followed by
\(\int_0^\infty p^{-1/2}\log p/(p-1)\,dp=\pi^2\). Consequently the scalar part of \(C\) is \(O(x^{-7/2})\).

Finally \(-C_{\rm R}(x,x,x)=O(x^{-3})\). The explicit \(N\) gives \(I_m(x,x)=O(x^{-1})\) and its first partial derivatives \(O(x^{-2})\). For the physical part,

\[
xI_W(x,x)\le
\int_0^\infty\!\int_0^\infty
\frac{W(A,B)}{(A+B+AB)(A+B)}\,dA\,dB<\infty.
\]

The inequality follows from \((1+xA)(1+xB)\ge x(A+B)\). Finiteness follows from the elementary bounds
\(W(A,B)\le(A+B)\log2\) near zero and
\(W(A,B)\le\log(1+A)\log(1+B)+\zeta_2\) at infinity, splitting the positive quadrant into its small, large, and mixed regions. Its positive rational kernel also gives \(x|\partial_uI_W(x,x)|\le I_W(x,x)\), and similarly for \(v\). Substitution into \(C_{\rm R}\) proves the stated order. None of these terms can cancel the leading \(C_{\rm b}\) term.

This excludes a representation \(F(x)=\int_{[0,\infty)^3}e^{-x\cdot\lambda}\,d\mu(\lambda)\) with a nonnegative measure on nonnegative rates on the entire positive octant. It also excludes such a measure representing \(F\) merely on an open cube or simplex neighborhood. A positive measure convergent there converges on every componentwise larger point, and its Laplace transform is analytic in the interior of that upward convergence domain. Equality with the real-analytic \(F\) continues to large diagonal points, contradicting their negative values. Thus a bounded-domain proof must retain factors such as \(1-u\), use a positive Taylor representation, or otherwise encode the domain; restricting the stated domain of the same bare positive Laplace formula would not resolve the obstruction.

## Cyclic coefficient theorem

The completed proof uses the exact all-index coefficient inequality. A naive monotone-index induction would have been too strong. The exact coefficient formula gives

\[
e_{144}-e_{044}
=\frac{175}{4}\zeta_4-\frac{9229}{576}\zeta_2
-\frac{4365977}{207360}<0.
\]

[effective-scope.py](effective-scope.py) certifies this single diagnostic with rational arithmetic and elementary Machin bounds for \(\pi\); it obtains an upper bound below \(-59/1000\). It does not scan coefficient boxes. This disproves the proposed shortcut \(e_{i+1,j,k}\ge e_{ijk}\), not nonnegativity of the original coefficients.

The full cyclic domination inequality derived in [effective-series.md](effective-series.md) is now established:

\[
\boxed{\sum_{\rm cyc}A^W_{ij}
\ \ge\ B_{ijk}-3\sum_{\rm cyc}A^m_{ij}
\qquad(i,j,k\ge0),}
\]

where \(A^W\) and \(A^m\) are the same cumulative moment expressions applied separately to \(I_W\) and \(I_m\). Their positive square and triangle measures are explicit. This statement retains the scalar-hexagon cumulative face term in \(B\), and is exactly the original coefficient inequality rather than a stronger coordinatewise monotonicity condition.

The proof combines the physical moment bound with the retained Mellin variance and exact axis compensation, then controls the scalar-hexagon cumulative term. Uniform harmonic bounds cover every infinite index family; thirty rational certificates cover the finite complement. [effective-cm.md](effective-cm.md) gives the exhaustive partition and proof dependencies. This establishes the cube theorem without a full-octant positive density or monotone-index induction.

## Current conclusion

The original effective counterterm is strictly CM on the unit cube, including every mixed derivative and the value. The stronger numerator-CM, full-octant, and monotone-index shortcuts remain excluded. The completed counterterm theorem supplies the bulk derivative input to [the full three-loop synthesis](../three-loop-cm.md). The finite positive jets recorded separately in [the separation scan](../amplitude-separation-scan.md) remain numerical evidence at their stated points and derivative orders; they are not used as a substitute for the all-index proof.
