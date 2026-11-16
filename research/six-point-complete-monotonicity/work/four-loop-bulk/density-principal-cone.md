# Principal density harmonic cone

Research date: 2026-11-15. The highest mixed-logarithmic sector of the supplied four-loop double-scaling density has an exact positive harmonic-coefficient formula. This is a statement about that leading-power model and its highest logarithmic degree; it does not control the omitted density terms or the full amplitude coefficients. The coefficients are taken directly from the parent extraction [density-principal.json](density-principal.json); no source extraction or independent test is repeated here.

## Exact positive sector

Set

\[
A(r)=-\log r>0,\qquad B(r)=-\log(1-r)>0,
\qquad t_u=-\log u,\quad t_v=-\log v.
\]

The extracted degree-six mixed-logarithmic sector is

\[
\boxed{\mathscr D_6(u,v;r)=
\frac{A}{128}t_ut_v(t_u^2+t_v^2)^2
+\frac{B}{256}t_u^2t_v^2(t_u^2+t_v^2).}
\]

Every monomial coefficient is positive for \(0<r<1\). This gives a positive two-kernel cone for the sector itself, with no restriction on derivative order in \(u,v\) inside \((0,1)^2\).

For \(i\ge1\), define

\[
h_i=H_{i-1},\qquad
e_m^{(i)}=e_m\left(1,\frac12,\ldots,\frac1{i-1}\right),
\]

with \(e_0^{(i)}=1\) and \(e_m^{(i)}=0\) when \(m>i-1\). The exact identity

\[
[x^i](-\log(1-x))^p=\frac{p!}{i}e_{p-1}^{(i)}
\]

gives

\[
\boxed{\mathcal K^{(6)}_{ij}(r):=[x^iy^j]\mathscr D_6(1-x,1-y;r)
=\frac{A X_{ij}+B Y_{ij}}{128ij},}
\]

\[
X_{ij}=120(e_4^{(i)}+e_4^{(j)})+72e_2^{(i)}e_2^{(j)},
\qquad
Y_{ij}=24(e_3^{(i)}h_j+h_ie_3^{(j)}).
\]

Both coefficients are nonnegative for every \(i,j\ge1\). The sector is strictly positive when \(i+j\ge6\), and vanishes when \(i+j<6\): its five mixed monomials exhaust the exponent pairs \((p,6-p)\), \(1\le p\le5\).

Its Mellin moments are also explicit. For every \(k\ge1\),

\[
\int_0^1r^{k-1}\mathcal K^{(6)}_{ij}(r)\,dr
=\frac{X_{ij}}{128ij k^2}
+\frac{Y_{ij}H_k}{128ij k}\ge0.
\]

This follows from \(\int r^{k-1}A=1/k^2\) and \(\int r^{k-1}B=H_k/k\). There is no index cutoff in these model identities.

## Leading harmonic degree

Newton's identities give \(e_m^{(i)}=h_i^m/m!\) plus terms of harmonic degree at most \(m-2\); the higher harmonic sums \(H_{i-1}^{(s)}\), \(s\ge2\), are bounded. Consequently the degree-four harmonic part of \(\mathcal K^{(6)}_{ij}\) is

\[
\boxed{\frac{
A[5h_i^4+18h_i^2h_j^2+5h_j^4]
+4B h_ih_j(h_i^2+h_j^2)}{128ij}.}
\]

Within this model the difference from that expression is
\(O((A+B)(1+h_i^2+h_j^2)/(ij))\), with an index-independent constant. Thus the displayed quartic is the positive leading term as the harmonic variables grow, for fixed interior \(r\).

It also has a useful bound uniform in \(r\). Put
\(P=5(h_i^4+h_j^4)+18h_i^2h_j^2\) and
\(Q=4h_ih_j(h_i^2+h_j^2)\). Since

\[
h_ih_j(h_i^2+h_j^2)\le h_i^4+h_j^4,
\qquad P\ge Q,
\qquad A+B=-\log[r(1-r)]\ge\log4,
\]

the quartic part is at least

\[
\frac{\log4}{32ij}\,h_ih_j(h_i^2+h_j^2).
\]

This bound concerns the quartic harmonic part only. It becomes zero when either index is one, and it supplies no bound on the lower-degree terms in the exact elementary-symmetric formula.

## Scope

The exact cone and moment formulas provide positive building blocks for a future uniform density argument. They do not show that the full \(\mathcal W_{ij}\) has the same sign or asymptotic coefficient. Lower mixed-logarithmic degrees and the power-suppressed remainder of the double-scaling expansion require separate control. In particular, coefficients of the analytically continued principal model around \(u=v=1\) are not silently identified with coefficients of the full amplitude.
