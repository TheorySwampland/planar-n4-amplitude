# Origin expansion after rational integration

This calculation concerns the exact regrouping

\[
\mathcal E^{(3)}_{uvw}=\mathcal I_\eta-C_{\rm eff},
\qquad \mathcal I_\eta=\sum_{\rm cyc}\int\eta_{\rm log}\,da\,db/(a+b+ab)
\]

defined in [the common-kernel note](../amplitude-kernel.md). The full amplitude question remains open. The expansion below proves cancellation of the entire leading-power term in \(\mathcal I_\eta\), then determines its first nonzero highest-logarithmic term. These new deductions are pending independent review.

## Complete leading-power cancellation

Write \(t=-\log u\), \(s=-\log v\), with \(t_w=-\log w\). The exact formulas `H0`, `Hu`, `Hv`, and `g` in [arXiv:1010.3679v2](../two-loop/source/1010.3679v2/diffeqsrev1v5.tex) give

\[
\Psi^{(2)}(u,v)\big|_{\rm LP}
=\frac14t^2s^2+\zeta_2\left(ts+\frac{t^2+s^2}{2}\right)
-\zeta_3(t+s)+\frac14\zeta_4.
\]

For example, the two-dimensional HPL terms in \(H^u,H^v\) are power suppressed in this limit. The endpoint constants in \(H^0,g\) use \(H_{21}(1)=\zeta_3\), \(H_{31}(1)=\zeta_4/4\), and \(H_{211}(1)=\zeta_4\).

The elementary inversion of \(-\operatorname{Li}_4(1-1/u)\) gives

\[
N\big|_{\rm LP}
=\frac16(t^3s+ts^3)-\frac14t^2s^2+\zeta_2ts+\frac74\zeta_4.
\]

Consequently

\[
G\big|_{\rm LP}
=\frac12ts(t^2-ts+s^2)
+\frac{\zeta_2}{2}(t^2+s^2)+4\zeta_2ts
-\zeta_3(t+s)+\frac{11}{2}\zeta_4.
\]

The source's exact scalar-hexagon formula, expanded using the trilogarithm inversion relation, gives

\[
\Phi_6\big|_{\rm LP}=t_ut_vt_w+\zeta_2(t_u+t_v+t_w).
\]

There is no constant \(\zeta_3\) term. This also matches the diagonal limit recorded in the source; the inversion expansion of its negative small/large polylogarithm arguments fixes the constant.

Using \(H_{101}(1-u)=\zeta_2t_u-2\zeta_3+O(u(1+t_u)^2)\), the complete leading-power numerator of \(C\) is

\[
16uvwC\big|_{\rm LP}
=\sum_i t_i^3+\frac12\sum_{i\ne j}t_i^2t_j-2t_ut_vt_w
+8\zeta_2\sum_i t_i-6\zeta_3.
\]

The rationally integrated piece gives

\[
16uvwC_{\rm R}\big|_{\rm LP}
=-\sum_i t_i^3-\frac12\sum_{i\ne j}t_i^2t_j
-10\zeta_2\sum_i t_i+6\zeta_3.
\]

The numerator \(uvwC_{\rm b}\) is power suppressed. Thus

\[
\boxed{
-C_{\rm eff}\big|_{\rm LP}
=\frac{t_ut_vt_w+\zeta_2(t_u+t_v+t_w)}{8uvw}.
}
\]

This is precisely the complete leading-power expression for \(\mathcal E^{(3)}_{uvw}\). It follows either from the exact boundary input or by differentiating the known leading-power polynomials of \(h_1h_2+h_1^3/6\); the leading-power part of \(h_3\) has no full-support derivative. Therefore

\[
\boxed{\mathcal I_\eta\big|_{\rm LP}=0.}
\]

This includes the lower-logarithmic zeta terms, not just the homogeneous cubic polynomial. A first-power analysis is necessary before proposing a sign or CM property for this integral separately.

## First-power polynomial

Here only the highest logarithmic degree at first power is required. The same exact pentaladder formula gives

\[
\Psi^{(2)}\big|_{u^1v^0,\,\log^3}=-\frac u2t_ut_v^2,
\qquad
N\big|_{u^1v^0,\,\log^3}=-\frac u6t_u^3.
\]

The first identity can also be organized by the pentaladder differential equation. Its homogeneous degree-three coefficient has the form \(-t_ut_v^2/2+F_3(t_u)\); expansion of the source's univariate \(g\) and \(H^0\) terms gives \(F_3=0\). In \(g\), the potentially cubic terms from \(\log u\,H_{21}(1-u)\) and \(3H_{211}(1-u)\) cancel. The surviving \(-ut_ut_v^2/2\) comes from the exchanged \(H_{00}(v)H_{10}(u)\) term.

Using the exact rational formula for \(C_{\rm R}\), the sum of its two orientations containing \(u\) has the first-power cubic numerator

\[
\left(16uvwC_{\rm R}\right)_{u,3}
=u[-2t_u^3+t_u^2(t_v+t_w)-2t_u(t_v^2+t_w^2)].
\]

The first-power cubic contribution from \(C+C_{\rm b}\) is

\[
\left(16uvw(C+C_{\rm b})\right)_{u,3}
=u[t_u^3+2t_u(t_v-t_w)^2].
\]

In obtaining this expression, the first-power cubic terms in \(\epsilon\Phi_6\) cancel: division by \(\sqrt\Delta=1-u-v-w+O((u,v,w)^2)\) produces the same cubic term that multiplication by \(\epsilon\) removes. The pure odd hexagon numerator itself has at most degree two in its first-power logarithmic coefficient.

Therefore

\[
\boxed{
\left(16uvwC_{\rm eff}\right)_{u,3}
=u[-t_u^3+t_u^2(t_v+t_w)-4t_ut_vt_w].
}
\]

The corresponding amplitude coefficient follows from
\(-\mathcal E^{(3)}=h_3+h_1h_2+h_1^3/6\). The relevant ingredients are

\[
h_1^{\rm LP,top}=\frac14\sum_i t_i^2,
\qquad (h_1)_{u,1}=-\frac u2t_u,
\]

\[
(h_2)_{u,3}=-\frac u4t_ut_vt_w
\quad\text{modulo terms that cannot survive a full-support derivative after multiplication by }h_1,
\]

and the first-power degree-five part of \(h_3\) already derived in [the mixed-derivative note](../three-loop-mixed.md),

\[
(h_3)_{u,5}=\frac u{32}t_u^2(t_v^2t_w+t_vt_w^2).
\]

For the displayed \(h_2\) formula, the cross terms \(-ut_u(t_v^2+t_w^2)/8\) in the cyclic double-pentagon sum cancel those from the subtraction \(-Y^2/8\). Univariate first-power terms cannot contribute to the full-support derivative of their product with \(h_1\).

Differentiate in the independent variables before taking any diagonal or ray. This gives

\[
\left(16uvw\mathcal E^{(3)}_{uvw}\right)_{u,3}
=u[t_u^3+3t_u(t_v^2+t_w^2)+2t_ut_vt_w-t_u^2(t_v+t_w)].
\]

Adding the effective counterterm produces the simple positive polynomial

\[
\boxed{
\left(16uvw\mathcal I_\eta\right)_{\text{degree }1,\,\log^3}
=\sum_{\rm cyc}u\,t_u\,[3t_v^2-2t_vt_w+3t_w^2].
}
\]

The quadratic form in brackets is strictly positive unless both logarithms vanish. In particular,

\[
\boxed{
\mathcal I_\eta(x,x,x)
=\frac{3t^3}{4x^2}+O\!\left(\frac{t^2}{x^2}\right)
+O\!\left(\frac{(1+t)^6}{x}\right)>0,
\qquad t=\log(1/x),\ x\to0^+.
}
\]

The normal-crossing expansion used throughout the research unit justifies the differentiated power-log remainder bounds. The same highest-logarithmic polynomial gives a positive value eventually on every fixed positive anisotropic origin ray. This supplies a necessary sign check for a separate integral strategy, but does not establish global positivity or all mixed derivative signs for \(\mathcal I_\eta\).
