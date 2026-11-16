# Positive joint corner of the actual density

The highest joint-logarithmic sector of the actual four-loop single-channel density has thirteen strictly positive mixed monomials. Thus the simultaneous corner with $u,v\to0$ and negative $w\to-\infty$ supplies a positive leading contribution, not a counterexample to the proposed density cone. This result does not establish positivity of every transverse Taylor coefficient or control the complete density away from that corner.

## Variables and exact residue

Use the physical cut convention of [density-generating.md](density-generating.md), with $w=1-1/r<0$, and put

$$
h=-\log u,\qquad k=-\log v,\qquad L=-\log r.
$$

At the joint normal-crossing corner $u,v,r\to0$, the logarithmic residues are

$$
-A_u=-M_u-M_{y_u},\qquad
-A_v=-M_v-M_{y_v},
$$

$$
A_\infty=M_w+M_{1-w}-M_{y_u}-M_{y_v}+M_{y_w}.
$$

The sign of the last residue uses $L=\log(-w)+O(r)$. It follows from

$$
y_u\sim\frac{u(1-v)}{-w},\qquad
y_v\sim\frac{v(1-u)}{-w},\qquad
y_w\sim\frac{w}{(1-u)(1-v)}.
$$

The normalized cut of $G[1,3]=-\log w$ is $+1$, while the other weight-one cut states vanish. This is the unique source of the degree-seven logarithmic sector at original weight eight. Constants of higher original weight have fewer available logarithmic integrations and cannot modify this highest degree.

[density-leading.py](density-leading.py) propagates this weight-one cut seed through seven exact rational residue steps and projects with the supplied physical row $\mathtt{euvw}[4]/16$. [density-leading.json](density-leading.json) records the source hash, complete highest-degree polynomial, and its mixed part. No amplitude, density, or Taylor-coefficient values are sampled.

## Positive polynomial

Let $P_7^{\mathrm{mixed}}$ denote the part containing positive powers of both $h$ and $k$. The exact result is

$$
\boxed{
\begin{aligned}
P_7^{\mathrm{mixed}}(h,k,L)=hkL\Bigg[&
\frac{(h^2+k^2)^2}{128}
+\frac{L\{5(h^3+k^3)+6hk(h+k)\}}{256}\\
&+\frac{L^2\{16(h^2+k^2)+9hk\}}{384}
+\frac{L^3(h+k)}{32}
+\frac{13L^4}{640}
\Bigg].
\end{aligned}}
\tag{1}
$$

All thirteen expanded mixed coefficients are positive. In particular, the coefficient of $hkL^5$ is $13/640$, agreeing with the exact all-pair leading endpoint tensor

$$
\mathcal W_{ij}(r)=\frac{13}{640ij}L^5+O_{i,j}(L^4)
$$

proved in [density-endpoint-tensor.md](density-endpoint-tensor.md). The residue calculation here obtains that coefficient directly from the supplied matrices as part of the larger corner polynomial.

Replacing $h,k$ in (1) by $H_1(x),H_1(y)$ produces a finite separable function with nonnegative transverse Taylor coefficients for every $L>0$. Its exact finite-index coefficients use

$$
i[x^i]H_1(x)^p=p!H_{i-1}(\{1\}^{p-1}).
$$

As before, this positive elementary function is a principal contribution. The remainder of the physical density is not assigned a sign by the substitution.

## Controlled ray consequence

Define the mixed generating cut by subtracting the two pure transverse restrictions:

$$
\mathscr M(u,v;r)=\mathscr W(1-u,1-v;r)
-\mathscr W(0,1-v;r)-\mathscr W(1-u,0;r)+\mathscr W(0,0;r).
$$

The source connection is regular singular at the joint corner: after extracting the displayed logarithmic letters, its remaining coefficients are analytic in $u,v,r$ near zero. The finite weight filtration therefore gives a convergent power-log expansion. Terms of lower total log degree grow at most as the sixth power along a fixed positive logarithmic ray, and positive powers of $u,v,r$ give exponentially suppressed corrections.

Consequently, for fixed $\alpha,\beta,\gamma>0$ and

$$
u=e^{-\alpha\lambda},\qquad
v=e^{-\beta\lambda},\qquad
r=e^{-\gamma\lambda},
$$

one has

$$
\mathscr M(u,v;r)
=\lambda^7P_7^{\mathrm{mixed}}(\alpha,\beta,\gamma)
+O(\lambda^6)
+O(e^{-c\lambda}\lambda^N),
$$

for some positive $c$ and finite $N$. Equation (1) makes the leading coefficient strictly positive. Thus every such fixed interior logarithmic ray is eventually positive. This is a statement about the actual subtracted cut density on that ray, with the discarded terms controlled by the regular-singular expansion; it is not a replacement of the full amplitude by a leading-power model.

Positivity of the mixed generating cut is necessary but not sufficient for positivity of all its Taylor coefficients. Moreover, the ray statement does not give a uniform cutoff as a ray approaches a coordinate direction, nor a bound on all indices. The all-index density theorem and the uniform remainder estimate remain open.

The exact special cases $\mathcal W_{11}$ and $\mathcal W_{22}$ are already positive on the full interval by [density-sign.md](density-sign.md) and [density22-sign.md](density22-sign.md). A more general route need not require pointwise density positivity: [upper-density.md](upper-density.md) records the positive-upper-primitive criterion for all sufficiently high moments, with the initial moments retained separately.

## Reproduction

```sh
uv run python research/six-point-complete-monotonicity/work/four-loop-bulk/density-leading.py
```

The calculation is finite exact residue algebra and retains the complete amplitude projection. It uses neither a new large function-space solve nor a numerical sign scan.
