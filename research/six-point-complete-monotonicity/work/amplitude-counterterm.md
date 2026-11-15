# Amplitude counterterm

Research date: 2026-11-15. The explicit counterterm in the three-loop primitive identity is completely monotone on

\[
S=\{u,v,w>0:u+v+w<1\}.
\]

The proof below gives a positive parameter representation, including the cross-ratio logarithms. This new result is pending independent review. It does not prove CM of the amplitude, whose triple derivative is a difference involving this positive counterterm.

## Exact target

Use the established identity in [three-loop-cancellation.md](three-loop-cancellation.md):

\[
\partial_{uvw}\mathcal E^{(3)}=\partial_{uvw}\mathcal L-\mathcal C,
\qquad
\mathcal C=\frac1{16uvw}
\left[\sum_{\rm cyc}\frac{K_u}{1-u}+\epsilon\Phi_6\right],
\qquad \epsilon=1-u-v-w.
\]

Here \(t_u=-\log u\), \(A_3(u)=-\operatorname{Li}_3(1-1/u)\), and

\[
K_u=\frac{t_u^3}{6}+\frac{t_u}{2}\log^2(v/w)+2\zeta_2t_u
+H_{101}(1-u)+H_{111}(1-u)+4A_3(u).
\]

The cross-ratio term is retained throughout. Neither \(K_u\) nor the logarithmic polynomial in its definition is being treated as a univariate function.

## Positive cross-ratio measure

For all positive \(v,w\), define

\[
F(v,w)=\frac{\frac12\log^2(v/w)+\zeta_2}{vw}.
\]

It has the exact positive Laplace representation

\[
\boxed{
F(v,w)=\frac12\int_0^\infty\!\int_0^\infty
e^{-va-wb}\log^2(a/b)\,da\,db.
}
\]

Indeed, for \(|\Re s|<1\),

\[
\int_0^\infty\!\int_0^\infty
e^{-va-wb}(a/b)^s\,da\,db
=\frac{\Gamma(1+s)\Gamma(1-s)}{vw}\left(\frac wv\right)^s.
\]

The coefficient of \(s^2\), using \(\Gamma(1+s)\Gamma(1-s)=1+\zeta_2s^2+O(s^4)\), gives the boxed identity. The logarithmic moments converge, and the same representation permits all kinematic derivatives locally under the integral. Consequently \(F\) is CM on the entire positive quadrant.

For an explicit all-order formula, put \(H_n^{(p)}=\sum_{r=1}^nr^{-p}\) and \(H_n=H_n^{(1)}\), with \(H_0^{(p)}=0\). Then

\[
\boxed{
(-1)^{j+k}\partial_v^j\partial_w^kF
=\frac{j!k!}{v^{j+1}w^{k+1}}
\left[
\frac12\bigl(\log(v/w)-H_j+H_k\bigr)^2
+\zeta_2-\frac12\bigl(H_j^{(2)}+H_k^{(2)}\bigr)
\right]\ge0.
}
\]

This follows either by differentiating the Mellin generator or by taking the variance of \(\log(a/b)\) under the two gamma densities. Since \(H_n^{(2)}<\zeta_2\), every bracket is nonnegative. The zeta allocation is sharp: replacing \(\zeta_2\) in \(F\) by a smaller constant gives negative derivatives for \(j=k\) sufficiently large at \(v=w\). The [cross-log lemma](amplitude-counterterm/cross-log.md) gives the same result in the doubled normalization.

## Exact positive regrouping

Allocate one of the two \(\zeta_2t_u\) terms to the cross-ratio kernel. Define

\[
U(u)=\frac{t_u}{u(1-u)},
\]

\[
V(u)=\frac{R(u)}{u(1-u)},\qquad
R(u)=\frac{t_u^3}{6}+\zeta_2t_u+H_{101}(1-u)+H_{111}(1-u)+4A_3(u).
\]

Then

\[
\boxed{
\mathcal C
=\frac1{16}\sum_{\rm cyc}
\left[U(u)F(v,w)+\frac{V(u)}{vw}\right]
+\frac{\epsilon}{16uvw}\Phi_6(u,v,w).
}
\]

Every term now has a CM proof without differentiating a cross-log square in isolation.

The first univariate factor is globally CM:

\[
U(u)=\frac1u\int_0^1\frac{dq}{1-q+uq},\qquad u>0,
\]

with the removable value at \(u=1\) understood. For the second, put \(z=1-u\). The Möbius HPL identity

\[
A_3(u)=H_{001}(z)+H_{011}(z)+H_{101}(z)+H_{111}(z)
\]

and \(t_u^3=6H_{111}(z)\) give

\[
\boxed{R(u)=4H_{001}(z)+4H_{011}(z)+5H_{101}(z)+6H_{111}(z)+\zeta_2H_1(z).}
\]

Every HPL here has a Taylor series with nonnegative coefficients and zero constant coefficient. Dividing by \(z\), multiplying by \((1-z)^{-1}\), and differentiating preserve nonnegative coefficients. Hence \(V\) is CM on \(0<u<1\). This proves CM of the cyclic elementary/HPL part on the full unit cube.

The scalar term is CM on \(S\): \(\epsilon\) is a nonnegative CM affine function there, \((uvw)^{-1}\) is CM, and \(\Phi_6\) is CM on the positive octant by its established positive kernel. Closure under products and sums completes the proof of CM of \(\mathcal C\) on \(S\), with all derivative orders included.

## Ordered positive parameter representation

The univariate factor \(V\) also has a finite positive integral representation, rather than only a series certificate. Write

\[
D_q(u)=1-q+uq,
\qquad 0<q_3<q_2<q_1<1.
\]

Rescaling the ordered HPL integration variables by \(z=1-u\) gives

\[
\begin{aligned}
V(u)={}&\frac{\zeta_2}{u}\int_0^1\frac{dq}{D_q(u)}\\
&+\frac1u\int_{0<q_3<q_2<q_1<1}
\left[
\frac4{q_1q_2D_{q_3}}
+\frac{4z}{q_1D_{q_2}D_{q_3}}
+\frac{5z}{D_{q_1}q_2D_{q_3}}
+\frac{6z^2}{D_{q_1}D_{q_2}D_{q_3}}
\right]dq_1dq_2dq_3.
\end{aligned}
\]

All denominators in this formula have positive affine dependence on \(u\). The factors \(z\) and \(z^2\) are nonnegative CM polynomials on \(0<u<1\), so each integrand is itself CM there. The apparent endpoint factors \(q_1^{-1},q_2^{-1}\) are integrable on the ordered simplex, because the final letter is 1. On compact positive \(u\) intervals, differentiated integrands are dominated by the same integrable kernels times constants depending only on the derivative order.

Combining this with the cross-ratio identity gives the particularly simple positive measure for each cyclic elementary term:

\[
\boxed{
\frac1{16}\left[U(u)F(v,w)+\frac{V(u)}{vw}\right]
=\frac1{16}\int_0^\infty\!\int_0^\infty
e^{-va-wb}
\left[\frac12U(u)\log^2(a/b)+V(u)\right]da\,db.
}
\]

The square bracket is nonnegative and CM in \(u\); its positive ordered representation is displayed above. This is the desired parameter-level completion of the cross-ratio square.

For the last term, the common ordered rung representation already gives

\[
\Phi_6(u,v,w)=\int_0^\infty\!\int_0^\infty
\frac{k((1+uA)(1+vB),w)}{A+B+AB}\,dA\,dB,
\qquad k(q,w)=\frac{\log(q/w)}{q-w}.
\]

Thus the scalar contribution to \(\mathcal C\) already uses exactly the kinematic kernel of the physical odd ladders, with its external CM factor \(\epsilon/(16uvw)\) retained. The elementary/HPL part uses explicit positive affine and Laplace kernels. Converting all these measures to a single rung measure, including boundary terms of any integration by parts, is a remaining calculation; no pointwise domination by the ladder density is asserted.

## Consequence for the amplitude route

The counterterm is a definite positive CM subtraction, rather than an uncontrolled sign-changing remainder. The original support-three target is the derivative-stable inequality

\[
(-1)^{|\alpha|}\partial^\alpha
\bigl(\partial_{uvw}\mathcal L-\mathcal C\bigr)\ge0.
\]

CM of \(\mathcal C\) alone does not imply this inequality, and subtraction does not preserve CM. The new representation provides an explicit positive measure to compare with the physical rung contribution. The previously established failures of uniform physical/enveloping kernel comparisons remain applicable; an absorption argument must preserve the actual parameter weights and boundary contributions.
