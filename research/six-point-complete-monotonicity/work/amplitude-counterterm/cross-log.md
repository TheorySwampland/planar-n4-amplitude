# Complete monotonicity of the counterterm

Date: 2026-11-15. Status: an analytic proof for the explicit counterterm, subject only to its established identity in [the cancellation note](../three-loop-cancellation.md). This is a component result, not a proof of the amplitude conjecture. No numerical scan is used.

Let

\[
S=\{u,v,w>0:u+v+w<1\},\qquad \epsilon=1-u-v-w,
\]

and consider the exact counterterm

\[
\mathcal C(u,v,w)
=\frac1{16uvw}\left[\sum_{\rm cyc}\frac{K_u}{1-u}+\epsilon\Phi_6(u,v,w)\right],
\]

where, with \(t_u=-\log u\),

\[
K_u=\frac{t_u^3}{6}
+\frac{t_u}{2}\log^2(v/w)+2\zeta_2t_u
+H_{101}(1-u)+H_{111}(1-u)+4A_3(u),
\qquad
A_3(u)=-\operatorname{Li}_3(1-1/u).
\]

Then \(\mathcal C\) is completely monotone on \(S\), including its zeroth derivative. The scalar contribution \(\epsilon\Phi_6/(uvw)\) was already controlled by the positive scalar-hexagon representation. The main issue was the squared cross-ratio logarithm, whose derivatives do not have fixed signs in isolation. The zeta term supplies exactly the type of positive completion needed below.

## Positive Laplace completion

For every \(v,w>0\),

\[
F(v,w):=\frac{\log^2(v/w)+2\zeta_2}{vw}
=\int_0^\infty\!\int_0^\infty
e^{-vs-wt}\log^2(s/t)\,ds\,dt.
\]

To prove the identity, introduce a real parameter \(a\) near zero and use

\[
\int_0^\infty\!\int_0^\infty e^{-vs-wt}(s/t)^a\,ds\,dt
=\Gamma(1+a)\Gamma(1-a)v^{-1-a}w^{-1+a}.
\]

Twice differentiating at \(a=0\) gives the displayed formula, since the first derivative of \(\log\Gamma(1+a)+\log\Gamma(1-a)\) vanishes there and its second derivative equals \(2\zeta_2\). Differentiation under these integrals is justified locally by integrability of powers of logarithms at zero and exponential decay at infinity.

The density \(\log^2(s/t)\) is nonnegative. Consequently every mixed derivative of \(F\) has the CM sign on the entire positive quadrant. Explicitly, for integers \(n,m\ge0\),

\[
(-1)^{n+m}\partial_v^n\partial_w^mF
=\frac{n!m!}{v^{n+1}w^{m+1}}
\left[
\bigl(-\log v+\log w+H_n-H_m\bigr)^2
+2\zeta_2-H_n^{(2)}-H_m^{(2)}
\right]\ge0.
\]

Here \(H_0=H_0^{(2)}=0\), \(H_n=\sum_{j=1}^n j^{-1}\), and \(H_n^{(2)}=\sum_{j=1}^n j^{-2}\). This also shows that the constant \(2\zeta_2\) is sharp for global complete monotonicity of \((\log^2(v/w)+c)/(vw)\): at \(v=w\) and \(n=m\), the bracket becomes \(c-2H_n^{(2)}\), which eventually becomes negative if \(c<2\zeta_2\).

## Exact regrouping

Set \(z=1-u\). The basic HPL relations are

\[
t_u=H_1(z),\qquad \frac{t_u^3}{6}=H_{111}(z),
\]

and

\[
A_3(u)=H_{001}(z)+H_{011}(z)+H_{101}(z)+H_{111}(z).
\]

For the last identity, both sides vanish at \(z=0\), while

\[
\frac{dA_3}{dz}
=\frac{A_2(u)}{z(1-z)},\qquad
A_2(u)=-\operatorname{Li}_2(1-1/u)=H_{01}(z)+H_{11}(z).
\]

Splitting \(1/[z(1-z)]=1/z+1/(1-z)\) gives precisely the four HPLs above.

Define

\[
q(u)=\frac{-\log u}{u(1-u)},
\]

\[
J(u)=\frac{
4H_{001}(1-u)+4H_{011}(1-u)
+5H_{101}(1-u)+6H_{111}(1-u)+\zeta_2H_1(1-u)
}{u(1-u)}.
\]

Then the exact identity

\[
\frac{K_u}{u(1-u)vw}
=\frac12q(u)F(v,w)+\frac{J(u)}{vw}
\]

allocates \(\zeta_2t_u\) to the completed squared logarithm and leaves \(\zeta_2t_u\) in the univariate positive part. Summing cyclically gives the useful final form

\[
16\mathcal C
=\sum_{\rm cyc}\left[\frac12q(u)F(v,w)+\frac{J(u)}{vw}\right]
+\frac{\epsilon\Phi_6(u,v,w)}{uvw}.
\]

## Sign proof

The function \(q\) is CM on the entire positive half-line, with its removable value at \(u=1\) understood. Indeed,

\[
\frac{-\log u}{1-u}=\int_0^1\frac{dt}{1-t+ut},
\]

and multiplication by \(1/u\) preserves complete monotonicity.

The function \(J\) is CM on \(0<u<1\). Each HPL in its numerator has a convergent Taylor series in \(z=1-u\) with nonnegative coefficients and zero constant term. This follows recursively from the kernels \(1/z\) and \(1/(1-z)\), starting with \(H_1(z)=\sum_{n\ge1}z^n/n\). Division by \(z\) preserves coefficient nonnegativity because all constant terms vanish; multiplication by \(1/(1-z)=1/u\) also preserves it. Termwise differentiation on compact subintervals gives every required sign in \(u\).

It follows that the entire elementary/HPL sum in the last display is CM on \((0,1)^3\). Finally, \(\epsilon\) is nonnegative and CM on \(S\): its first partial derivatives are \(-1\), and all higher derivatives vanish. The scalar hexagon \(\Phi_6\) is CM on the positive octant by its positive parameter representation. Products with \(1/(uvw)\) preserve the CM signs. Thus the scalar contribution is CM on \(S\), completing the proof for \(\mathcal C\).

## Limitation

The amplitude identity contains \(-\mathcal C\). Proving that \(\mathcal C\) is CM does not prove CM of the difference between the ladder primitive and \(\mathcal C\). It gives a precise positive component with an explicit Laplace density for its cross-logarithmic part, suitable for a future measure comparison that retains the full subtraction.
