# Full amplitude collinear jet

The full two-loop six-point remainder, restricted to the antipodal surface before expansion, has the first collinear jet

\[
\phi^*R_6^{(2)}
=v\left[2\log^2v-8\log v+12
-2\log^2\frac{1-u}{u}-\frac{2\pi^2}{3}\right]
+O(v^2\log^N v),
\qquad v\to0,
\tag{1}
\]

with fixed \(0<u<1\) and \(w=1-u-v\). The normalization is the problem's \(g^2=\lambda/(4\pi)^2\); hence the historical GSVV remainder is multiplied by four. This is a direct expansion of the complete integrated formula, not a truncation to one OPE sector.

Under the physical OPE path, (1) becomes

\[
\phi^*R_6^{(2)}
=T^2\left[8(\tau^2-\sigma^2)+16\tau+12-\frac{2\pi^2}{3}\right]
+O(T^4\operatorname{poly}\tau),
\quad T=e^{-\tau},\quad S=e^\sigma.
\tag{2}
\]

It agrees with the separately extracted [one-gluon contribution](amplitude-soft-kernel.md) at this order. Therefore the sum of all omitted sectors has no additional \(T^2\) coefficient at two loops. This does not exclude them individually, nor does it establish the corresponding statement at other loop orders. Equation (1) has maximal coefficient weight two; it contains no length-three tangential symbol in the first power.

## Restricted primary formula

Use [Goncharov–Spradlin–Vergu–Volovich, arXiv:1006.5703v2, equations (2)–(6)](https://arxiv.org/html/1006.5703v2#S2), with the regular negative-argument restriction already derived in [physical-connection.md](physical-connection.md). Define

\[
a_i=\frac{u_i}{u_ju_k},\qquad d_i=\frac{1-u_i}{u_i},
\qquad (u_1,u_2,u_3)=(u,v,w).
\]

On the open simplex, \(x_i^+=x_i^-=-d_i\), \(J=0\), and \(1-1/\hat u_i=-a_i\). Put

\[
\widehat J_4(d)=\operatorname{Li}_4(-d)-t\operatorname{Li}_3(-d)
+\frac{t^2}{2}\operatorname{Li}_2(-d)
-\frac{t^3}{6}\operatorname{Li}_1(-d),\qquad t=\log d.
\]

The negative-real-axis inversion identities, with their constants retained, reduce the GSVV \(L_4\) function to

\[
L_4(-d,-d)=2\widehat J_4(d)+\frac{7\pi^4}{360}.
\]

Consequently the complete restricted remainder is

\[
\phi^*R_6^{(2)}
=8\sum_i\widehat J_4(d_i)
-2\sum_i\operatorname{Li}_4(-a_i)
-\frac12\left(\sum_i\operatorname{Li}_2(-a_i)\right)^2
+\frac{13\pi^4}{45}.
\tag{3}
\]

All arguments remain on the negative real axis. No branch-reset assumption or omission of positive-weight constants is used in (3).

## Expansion

Set \(b=1-u\), \(t=\log(b/u)\), and \(L=\log v\). For large positive \(a\), define

\[
P_2(z)=-\frac{z^2}{2}-\frac{\pi^2}{6},\qquad
P_4(z)=-\frac{z^4}{24}-\frac{\pi^2z^2}{12}-\frac{7\pi^4}{360}.
\]

Then \(\operatorname{Li}_{2m}(-a)=P_{2m}(\log a)-\operatorname{Li}_{2m}(-1/a)\) for \(m=1,2\). The three arguments satisfy

\[
\begin{aligned}
\log a_1&=-t-L+v/b+O(v^2),&a_1^{-1}&=vb/u+O(v^2),\\
a_2&=v/(ub)+O(v^2),\\
\log a_3&=t-L-v/b+O(v^2),&a_3^{-1}&=vu/b+O(v^2).
\end{aligned}
\]

Thus the dilogarithm sum has constant and linear coefficients

\[
Q_0=-t^2-L^2-\frac{\pi^2}{3},\qquad Q_1=\frac{2t}{b}-2.
\tag{4}
\]

The linear coefficient of the weight-four polylogarithm sum is

\[
\left[\sum_i\operatorname{Li}_4(-a_i)\right]_v
=\frac{t^3/3+tL^2+\pi^2t/3}{b}-2.
\tag{5}
\]

The remaining sum is equally simple because

\[
\frac{d\widehat J_4(d)}{d\log d}
=\frac{(\log d)^3d}{6(1+d)},
\qquad
\widehat J_4(d)+\widehat J_4(1/d)
=\frac{\log^4d}{24}-\frac{7\pi^4}{360}.
\]

The large \(d_2=(1-v)/v\) term gives \(1-L+L^2/2\) at order \(v\), while the variation of \(d_3\) gives \(-t^3/(6b)\). Therefore

\[
\left[\sum_i\widehat J_4(d_i)\right]_v
=1-L+\frac{L^2}{2}-\frac{t^3}{6b}.
\tag{6}
\]

Inserting (4)–(6) into (3), all terms involving \(t^3/b\), \(tL^2/b\), and \(\pi^2t/b\) cancel. The constant jet also cancels exactly. The remainder is (1).

Along the OPE coordinates, \(v=T^2+O(T^4)\) and \(u=u_0+O(T^2)\), where \(u_0=1/(1+S^2)\). Since the constant jet vanishes as a function of \(u\), the shift in \(u\) has no effect at order \(T^2\). Substituting \(L=-2\tau\) and \(t=2\sigma\) gives (2).

## Reproduction and interpretation

```sh
uv run research/antipodal-amplitude-duality/work/amplitude-two-loop-jet.py
```

The script derives the coefficient cancellations exactly and compares the result with the original restricted GSVV \(L_4\) expression at two small positive values of \(v\), with ninety-digit arithmetic. [amplitude-two-loop-jet.json](amplitude-two-loop-jet.json) retains the expansion data and numerical errors. The numerical check is only a sanity check of the derived branch and normalization; the displayed algebra proves the jet.

The physical implication is limited but useful: at two loops, a discrepancy between this polynomial first-power coefficient and a form-factor coefficient with nonpolynomial tangential dependence cannot be attributed to an omitted amplitude OPE sector at the same power. It must instead be addressed by performing the antipode on the full iterated-integral data before scalar power truncation. This is compatible with the symbol duality; it does not establish an all-loop OPE intertwiner.
