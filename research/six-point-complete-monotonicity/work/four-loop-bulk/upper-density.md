# Upper primitives of a signed density

Research date: 2026-11-15. Pointwise positivity of the [exact coefficient density](coefficient-density.md) is sufficient but is not necessary for the bulk coefficient signs. A positive finite upper primitive gives another uniform mechanism: it controls every sufficiently high third index, leaving only finitely many index slabs. The result below is exact and does not assert that the required density bound holds for the four-loop amplitude.

## Moment identity

Let $W\in L^1(0,1)$ and

\[
c_k=\int_0^1 r^{k-1}W(r)\,dr,\qquad k\ge1.
\]

For an integer $m\ge1$, define

\[
U_m(r)=\frac1{(m-1)!}\int_r^1(t-r)^{m-1}W(t)\,dt.
\tag{1}
\]

Fubini's theorem is justified by absolute integrability. For every integer $k\ge m+1$,

\[
\begin{aligned}
\int_0^1r^{k-m-1}U_m(r)\,dr
&=\frac1{(m-1)!}\int_0^1W(t)
\left[\int_0^t r^{k-m-1}(t-r)^{m-1}\,dr\right]dt\\
&=\frac{(k-m-1)!}{(k-1)!}\,c_k.
\end{aligned}
\]

Thus

\[
\boxed{
c_k=(k-1)(k-2)\cdots(k-m)
\int_0^1r^{k-m-1}U_m(r)\,dr,
\qquad k\ge m+1.
}
\tag{2}
\]

If $U_m\ge0$, all these moments are nonnegative. If $U_m$ is positive on a set of positive measure, all are strictly positive. The first $m$ moments must be treated separately. For $m=1$, $U_1(0)=c_1$, so positivity of the entire first upper primitive also controls that first moment directly.

The amplitude's HPL densities have only logarithmic endpoint singularities times nonnegative polynomial powers, so they satisfy the integrability hypothesis.

## Uniform endpoint-budget lemma

Suppose $0<r_0<r_1<1$, $W\ge0$ almost everywhere on $(r_0,1)$, and

\[
N=\int_0^{r_0}W_-(t)\,dt<\infty,
\qquad
P=\int_{r_1}^1W(t)\,dt>0,
\]

where $W_-:=\max(-W,0)$. For $0\le r\le r_0$, dropping other positive contributions gives

\[
(m-1)!U_m(r)
\ge (r_1-r)^{m-1}P-(r_0-r)^{m-1}N.
\tag{3}
\]

For $r<r_0$, the ratio $(r_1-r)/(r_0-r)$ is increasing in $r$ and has minimum $r_1/r_0$. Consequently

\[
\boxed{
P\left(\frac{r_1}{r_0}\right)^{m-1}\ge N
\quad\Longrightarrow\quad U_m(r)\ge0\ \text{for every }0\le r\le1.
}
\tag{4}
\]

For $r>r_0$ positivity follows directly from (1); the endpoint $r=r_0$ follows by continuity. Strict inequality in (4) gives a strict lower bound on $[0,r_0]$, and the positive mass $P$ ensures strict positivity on a nonempty interval regardless of equality at the threshold.

In particular, every integrable signed density that is nonnegative near one and has positive mass arbitrarily close to one admits a positive upper primitive of some finite order. This statement alone does not prove positivity of its finitely many lower moments. It also does not give a uniform order for a family unless $r_0,r_1$ and the ratio $N/P$ are controlled uniformly.

## Four-loop use

Apply (1)–(4) to $W=\mathcal W_{ij}$ from the exact physical amplitude. A common finite $m$ and a uniform bound on the negative budget relative to the positive endpoint mass would prove

\[
c_{ijk}>0\qquad(i,j\ge1,\ k\ge m+1).
\]

Only the $m$ two-index slabs $c_{ij1},\ldots,c_{ijm}$ would remain. These are genuine bulk slabs; the proved face theorem covers $k=0$ and must not be substituted for them. The already proved $c_{11k}$ line is only one family inside those slabs.

This mechanism can exploit a grouped positive endpoint polynomial without requiring every individual HPL discontinuity, or even the full raw density, to be positive everywhere. Establishing the necessary uniform endpoint region and budget for the actual amplitude is still an open task. The lemma is not a replacement for those estimates or for the finite-slab proofs.
