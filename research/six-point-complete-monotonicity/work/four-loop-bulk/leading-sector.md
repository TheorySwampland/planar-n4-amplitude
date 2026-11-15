# Positive leading harmonic sector

The two highest nonzero origin-log sectors of the actual four-loop amplitude have a compact positive form. They provide an explicit separable principal contribution for a three-index coefficient proof. The rest of the amplitude is not estimated here, so this result does not establish eventual or global positivity of its bulk coefficients.

## Exact residue extraction

Put $l_u=\log u$, $l_v=\log v$, $l_w=\log w$, and

$$
S_2=l_u^2+l_v^2+l_w^2,\qquad
P_2=l_ul_v+l_ul_w+l_vl_w.
$$

The exact source-normalized result is

$$
\boxed{\left.\mathcal E^{(4)}\right|_{\log^8}
=\frac{S_2^4}{6144},}
\tag{1}
$$

$$
\boxed{\left.\mathcal E^{(4)}\right|_{\zeta_2\log^6}
=\frac{\zeta_2}{256}S_2^2(3S_2+2P_2).}
\tag{2}
$$

The homogeneous degree-seven log sector vanishes. [leading-sector.py](leading-sector.py) derives (1)–(2) directly from [system-exact.json](../four-loop-scan/system-exact.json), whose amplitude row already equals $\mathtt{euvw}[4]/16$. [leading-sector.json](leading-sector.json) records the source hash, all exact monomial coefficients, and the factorizations. No amplitude Taylor coefficients were sampled.

At the origin, the residue matrices are $A_i=M_i+M_{y_i}$. If $P_{w,d}$ denotes the homogeneous log-degree-$d$ part of the weight-$w$ state vector, Euler homogeneity gives the finite recurrence

$$
P_{w,d}=\frac1d\left(l_uA_u+l_vA_v+l_wA_w\right)P_{w-1,d-1}.
\tag{3}
$$

For degree eight, the seed is $G[0,1]=1$. The degree-seven seed vanishes because the weight-one states are exactly $-\log u_i$. For degree six, the six weight-two origin constants, in source order, are

$$
\zeta_2(2,-1,2,-1,2,-1).
$$

Indeed the supplied even weight-two generators obey

$$
G[2,2]= -\operatorname{Li}_2(1-u)-\tfrac12\log^2u,
$$

and cyclically, while $G[2,1]$ has origin constant $2\zeta_2$. This fixes the signs of the seed rather than substituting the values at $(1,1,1)$. Terms suppressed by powers of the cross ratios do not enter these homogeneous leading-power sectors.

## Separable positive tensor

Set $x=1-u$, $y=1-v$, $z=1-w$ and $L(x)=-\log(1-x)$. Define the exact elementary function $\mathcal P(x,y,z)$ by the sum of the right sides of (1) and (2), with $l_u=-L(x)$ and cyclically. Every monomial has even total log degree and a positive coefficient. Thus $\mathcal P$ has nonnegative Taylor coefficients and is CM in $(u,v,w)\in(0,1)^3$.

Only its fully mixed part contributes to indices $i,j,k\ge1$. This part is the finite tensor

$$
\begin{aligned}
\mathcal P_{\mathrm{mixed}}={}&
\frac1{512}\sum_{\mathrm{cyc}}L(x)^4L(y)^2L(z)^2\\
&+\frac{\zeta_2}{128}\sum_{\mathrm{cyc}}L(x)^4L(y)L(z)
+\frac{\zeta_2}{64}\sum_{\mathrm{sym}}L(x)^3L(y)^2L(z)\\
&+\frac{9\zeta_2}{128}L(x)^2L(y)^2L(z)^2.
\end{aligned}
\tag{4}
$$

The symmetric sum contains the six distinct permutations of $(3,2,1)$; each cyclic sum has three terms.

Define the exact nonnegative harmonic quantity

$$
q_p(n)=n[x^n]L(x)^p
=p!\,H_{n-1}(\{1\}^{p-1}),\qquad p\ge1.
\tag{5}
$$

Then $ijk[x^iy^jz^k]\mathcal P$ is obtained from (4) by replacing $L(x)^p,L(y)^p,L(z)^p$ with $q_p(i),q_p(j),q_p(k)$. This is an all-index finite harmonic tensor, not an asymptotic replacement of finite sums by zeta values.

For example, writing $h_i=H_{i-1}$, $b_i=H_{i-1}^{(2)}$, and $d_i=H_{i-1}^{(3)}$, the degree-eight contribution is exactly

$$
\frac1{32}\sum_{\mathrm{cyc}}
h_jh_k\bigl(h_i^3-3h_ib_i+2d_i\bigr).
\tag{6}
$$

Its highest harmonic-degree term is

$$
\frac1{32}h_ih_jh_k(h_i^2+h_j^2+h_k^2),
$$

and (2) supplies additional nonnegative lower-degree harmonic terms, including terms that remain nonzero when two indices are small. The exact factors $q_p(n)$ should be retained in such strips; simultaneous-origin leading powers do not give uniform one-index asymptotics automatically.

## Precise missing bound

Let

$$
F(x,y,z)=\mathcal E^{(4)}(1-x,1-y,1-z),\qquad
\mathcal R=F-\mathcal P.
$$

This is an exact definition of the remainder of the complete amplitude. The known sectors (1)–(2) imply no coefficientwise sign for $\mathcal R$. In particular, power suppression as $u,v,w\to0$ is not a uniform Taylor-coefficient estimate, and cannot be substituted for one.

A sufficient quantitative continuation is to find an explicit all-index lower bound

$$
ijk[x^iy^jz^k]\mathcal R\ge-\mathcal B(i,j,k)
$$

such that $\mathcal B$ is dominated by the finite tensor (4) outside a specified finite region and specified lower-index slabs. A uniform bound on the three-variable region alone would still leave those slabs; the proved mixed face and $c_{11n}$ line do not supply all of them. Alternatively, the [exact recurrence](recurrence.md) could prove this compensation directly without extracting $\mathcal R$ into words.

No such remainder estimate, invariant cone, finite core, or mixed-slab coverage has been established in this note. The positive tensor is a rigorously identified part of the actual amplitude, not a replacement of it by the origin model. The [eight-pole representation](fuchsian.md) and the common transverse kernel polynomial retain the discarded information and identify where a grouping argument would have to act.

## Reproduction

```sh
uv run python research/six-point-complete-monotonicity/work/four-loop-bulk/leading-sector.py
```

The script performs only finite rational residue algebra and exact factorization checks. It does not expand the full eight-letter iterated-word space or evaluate a Taylor box.
