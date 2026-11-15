# Individual U-moment obstruction and combined identities

This note concerns an auxiliary sufficient route only. It does not refute the combined logarithmic-moment contribution or the amplitude conjecture. The actual combined contribution has subsequently been proved CM by [the positive-density argument](mellin-log.md); the exact counterexample below remains a useful warning against separating its auxiliary factors.

Let B(s)=Γ(1+s)Γ(1−s), S=1+x+y, and G=(u+x)(v+y)+txy. Define

\[
U_s(u,v,w)=\frac1{B(s)}\int_{x,y,t>0}
\frac{(x/y)^s y}{S(w+t)G^2}\,dx\,dy\,dt,
\qquad U_2=[s^2]U_s.
\]

The V family exchanges u↔v, x↔y, and s↔−s. The proposed stronger assertion that U2 and V2 are individually CM is false.

## Controlled counterexample family

Define the t=0 coefficient

\[
F_s(u,v)=\frac1{B(s)}\int_{x,y>0}
\frac{(x/y)^s y}{(1+x+y)(u+x)^2(v+y)^2}\,dx\,dy.
\]

At fixed positive u,v, the Stieltjes endpoint gives

\[
\partial_u^3\partial_v^3U_s
=\log(1/w)\,\partial_u^3\partial_v^3F_s+O(1),
\qquad w\to0^+,
\]

uniformly in a sufficiently small complex disk about s=0. Thus coefficient extraction commutes with this asymptotic statement.

The mixed derivative of F is especially simple:

\[
\partial_u^3\partial_v^3F_s
=\frac{(4!)^2}{B(s)}\int_{x,y>0}
\frac{x^s y^{1-s}}{(1+x+y)(u+x)^5(v+y)^5}\,dx\,dy.
\]

Set u=4ε, v=ε and rescale x=uX, y=vY. Dominated convergence, uniformly near s=0, gives

\[
\partial_u^3\partial_v^3F_s
=u^{-4}v^{-3}\left[4^s(1-s)\Gamma(4-s)\Gamma(3+s)+O(\epsilon)\right].
\]

The O(ε) bound follows from |(1+ε(4X+Y))⁻¹−1|≤ε(4X+Y); the resulting beta integrals are finite in a fixed Mellin disk.

Consequently

\[
\boxed{
\partial_u^3\partial_v^3F_2(4\epsilon,\epsilon)
=u^{-4}v^{-3}[C+O(\epsilon)],}
\]

\[
C=6\log^2 4-16\log4+2\pi^2-11<0.
\]

For example, the elementary bounds 1.38<log4<1.39 and π²<10 already give C<−1.48. The exact value is approximately −1.91.

Therefore, for every sufficiently small ε>0, there is w0(ε)>0 such that

\[
\boxed{\partial_u^3\partial_v^3U_2(4\epsilon,\epsilon,w)<0
\qquad(0<w<w_0(\epsilon)).}
\]

All sufficiently small such points lie in P. The derivative has even total order, so the negative sign violates CM. Exchanging u,v gives the corresponding V2 obstruction. This is an exact asymptotic counterexample family; no finite numerical scan is used.

## Endpoint justification

For fixed positive u,v, write U_s=∫₀∞G_s(t)/(w+t)dt. In a small complex Mellin disk, G_s and its indicated u,v derivatives are continuously differentiable at t=0. The bounds

\[
G\ge(u+x)(v+y),\quad
\frac{G_u}{G}\le\frac1u,\quad
\frac{G_v}{G}\le\frac1v,\quad
\frac{G_{uv}}G\le\frac1{uv},\quad
\frac{xy}G\le1
\]

bound every relevant differentiated integrand by a finite sum of integrable t=0 Mellin moments. Hence G_s(t)−G_s(0)=O(t) uniformly near s=0. Splitting the Stieltjes integral at t=1 gives the logarithmic term and a bounded near-endpoint remainder. The tail is bounded by the same differentiated integral at w=1, which is finite by comparison with the already convergent scalar-hexagon Mellin integral. The arguments also hold after Cauchy coefficient extraction.

## Keep the combined contribution

The actual combined expression is

\[
M_{\rm gen}(s)=(1-u)(-\partial_uV_s)+(1-v)(-\partial_vU_s)+U_s+V_s,
\qquad M_{\log}=\frac3{16}[s^2]M_{\rm gen}(s).
\]

The leading auxiliary obstruction above cancels between U and V in this combination. It must not be used as evidence against Mlog.

There are exact identities expressing the combined object through the already known centered family Js and one additional averaged kernel. In the original A,B variables, let

\[
T_s=\frac1{B(s)}\int d\mu\,(B/A)^s AB[-k_q(q,w)],
\quad q=(1+uA)(1+vB).
\]

Then

\[
U_s=-J_{s,u}-vT_s,\qquad V_s=-J_{s,v}-uT_s,
\]

\[
J_{s,uv}=T_s+wT_{s,w}.
\]

Therefore

\[
\boxed{
M_{\rm gen}(s)=(2-u-v)J_{s,uv}-J_{s,u}-J_{s,v}
+2(1-u-v)T_s+u(1-u)T_{s,u}+v(1-v)T_{s,v}.}
\]

At second Mellin order J2=HP/4 is CM. Moreover

\[
T_2(u,v,w)=\frac1w\int_0^wJ_{2,uv}(u,v,t)dt
=\int_0^1J_{2,uv}(u,v,\lambda w)d\lambda
\]

is CM as well. The displayed Euler-type combination still contains competing signs; these identities do not yet prove it CM.

## A parameter integration-by-parts form

Keeping U and V together before coefficient extraction gives another exact expression. Integrate by parts in x,y, then t. The result is

\[
M_{\rm gen}(s)=\frac1{B(s)}\int_{x,y,t>0}(x/y)^s
\left[
\frac{(2-u-v)t}{S G^2(w+t)^2}
+\frac{(x+y)^2+ux+vy}{S^2G^2(w+t)}
+\frac{s(v-u)}{SG^2(w+t)}
\right]dx\,dy\,dt.
\]

The first two rational kernels are nonnegative on u,v<1, but the last term is a first Mellin moment and the gamma normalization remains. A proof must retain their compensation. The subsequent [combined positive-density proof](mellin-log.md) resolves the sign problem for this complete expression; the decomposition displayed here alone does not make that positivity manifest.

## Subsequent resolution of the combined sector

The combined-density issue stated above is resolved in [the retained positive-density proof](mellin-log.md). It proves the actual combined second moment Mgen2 is CM on the full positive octant using a shared positive Laplace density and a gamma-mixture variance bound. The individual U2 counterexample remains valid and explains why the proof must keep U and V together.
