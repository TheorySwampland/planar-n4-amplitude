# Infinite coefficient tail

The exact [certificate](certificate.json) proves

\[
\boxed{c_{1,1,n}>0\qquad(n\ge100000),}
\]

where \(c_{1,1,n}=[t^{n+2}]B(t)\) and \(B\) is the [supplied physical four-loop expression](../hpl.json). No amplitude Taylor coefficients were sampled to obtain this tail. The finite range \(1\le n<100000\) is separate.

## Unshifted lower bound

Write the expression as

\[
B(t)=\sum_{p=0}^2\sum_w A_{p,w}t^pH_w(t),
\qquad a_w(n)=[t^n]H_w(t),
\qquad C_w=\sum_{p=0}^2A_{p,w}.
\]

The polynomial coefficients are combined at \(t=1\) before estimating them. Empty words contribute nothing to the target coefficients for \(n\ge1\).

Let \(h=H_{n-1}\), and let \(e_r\) denote the elementary symmetric polynomial in \(1,1/2,\ldots,1/(n-1)\). Then

\[
na_{1^r}(n)=e_{r-1}.
\]

For a convergent tail \(v\) beginning with zero and ending with one, positivity of Taylor coefficients gives

\[
na_{1^rv}(n)\le H_v(1)e_{r-1}\le\zeta_{|v|}e_{r-1}.
\]

The first inequality follows by bounding the coefficient partial sum after the first \(I_1\) integration and preserving it under further \(I_1\) integrations. The second is the positive fixed-weight, fixed-depth multiple-zeta sum bound, also used in the [face-tail argument](../../four-loop-face/first-normal.md). If a word begins with zero, \(na_w(n)\le1\): every binary HPL coefficient is at most one, and the initial zero integration divides the coefficient by \(n\).

Drop positive non-pure words and apply these bounds to negative words. The exact finite grouping yields

\[
n\sum_w C_wa_w(n)\ge\sum_{r=0}^4P_re_r,
\]

with \(q=\zeta_2\) and

\[
\begin{aligned}
P_0&=\frac{101q^3}{10}-\frac{63q^2}{20}-\frac q4-\frac{\zeta_3}{4}-3\zeta_5-\frac{35}{8},\\
P_1&=-\frac{71q^2}{20}-2q\zeta_3-\frac{3q}{4}-\frac{\zeta_3}{2}+\frac{\zeta_5}{2}-\frac12,\\
P_2&=\frac{26q^2}{5}-3q,\qquad
P_3=-\frac{15q}{8}-\frac{3\zeta_3}{2},\qquad
P_4=\frac{15(q-1)}8.
\end{aligned}
\]

In particular, the leading positive and negative convergent-tail terms have been combined into the strictly positive \(P_4\), rather than estimated separately.

The signs \(P_2>0\), \(P_3<0\), and \(P_4>0\) are certified by rational zeta intervals. Newton identities and \(1\le H_{n-1}^{(r)}\le\zeta_r\) give, for \(n\ge2\),

\[
e_2\ge\frac{h^2-q}{2},\qquad
e_3\le\frac{h^3}{6},\qquad
e_4\ge\frac{h^4-6qh^2+8h+3-12q^2/5}{24}.
\]

Thus define

\[
P(h)=P_0+P_1h+\frac{P_2}{2}(h^2-q)
+\frac{P_3}{6}h^3
+\frac{P_4}{24}(h^4-6qh^2+8h+3-12q^2/5).
\]

## Shift error

The actual coefficient contains \(a_w(n+2-p)\), not \(a_w(n)\). The following estimate controls this distinction.

Let \((s_1,\ldots,s_d)\) be the positive-index composition of the binary word, so \(d\) is its number of ones and \(s_1\) is one plus its number of leading zeros. Its coefficient is

\[
a_w(n)=n^{-s_1}H_{n-1}(s_2,\ldots,s_d).
\]

For \(q_0=0,1,2\), put \(h_+=H_{n+1}\). Separating the change of the outer power from the new nested-sum terms gives

\[
n|a_w(n+q_0)-a_w(n)|
\le\frac{q_0}{n}\left[
\frac{s_1h_+^{d-1}}{(d-1)!}
+\mathbf1_{d\ge2}\frac{h_+^{d-2}}{(d-2)!}\right].
\]

For the outer factor use \(1-(n/(n+q_0))^{s_1}\le s_1q_0/n\). At most \(q_0\) new outer nested-sum indices occur, each at least \(n\); the remaining positive nested sum is bounded by the corresponding elementary harmonic sum and then by a harmonic power divided by its factorial. No asymptotic substitution is involved.

Multiplying by \(|A_{p,w}|\) and summing gives an error at most \(D(h_+)/n\), where

\[
\begin{aligned}
D(z)={}&\frac{103}{960}z^5
+\left(\frac{5q}{32}+\frac{157}{96}\right)z^4
+\left(\frac{43q}{24}+\frac{171}{16}\right)z^3\\
&+\left(\frac{15q^2}{4}+\frac{27q}{4}+\frac{335}{8}\right)z^2\\
&+\left(\frac{83q^2}{5}-5q\zeta_3+\frac{39q}{4}+\frac{25\zeta_5}{2}+\frac{147}{2}\right)z\\
&+\frac{572q^3}{35}+\frac{35q^2}{2}-\frac{9q\zeta_3}{2}
+\frac{25q}{4}+\frac{45\zeta_5}{4}+\frac{155}{4}.
\end{aligned}
\]

Every coefficient \(D_k\) is positive, as certified in the JSON.

## Fixed cutoff

Set \(N_0=100000\). Streamed directed integer bounds prove

\[
H_{N_0-1}>12,\qquad H_{N_0+1}<13.
\]

For \(n\ge N_0\), \(h_+\le h+2/N_0\). Also \(H_{n+1}/n\) is decreasing, since

\[
\frac{H_{n+2}}{n+1}-\frac{H_{n+1}}n
=\frac{n/(n+2)-H_{n+1}}{n(n+1)}<0.
\]

Consequently, the degree-five error is absorbed into degree four:

\[
\frac{D(h_+)}n\le E(h):=
\frac1{N_0}\left[
\sum_{k=0}^4D_k\left(h+\frac2{N_0}\right)^k
+13D_5\left(h+\frac2{N_0}\right)^4\right].
\]

Combining the preceding inequalities gives

\[
nc_{1,1,n}\ge Q(h):=P(h)-E(h),\qquad n\ge N_0.
\]

Exact rational interval evaluation of every coefficient after the shift \(h=12+x\) proves the convenient weaker bound

\[
Q(12+x)\ge63+78x+18x^2+\frac32x^3+\frac1{20}x^4>0
\qquad(x\ge0).
\]

This establishes the stated infinite tail. The certificate retains every word replacement, the complete shift-error polynomial, all rational zeta enclosures, the final shifted-coefficient enclosures, and the harmonic cutoff bounds. Reproduce it with `uv run research/six-point-complete-monotonicity/work/four-loop-bulk-line/tail-bound/certificate.py` from the repository root.
