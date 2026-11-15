# Single logarithm and the three mass triangle function

The conic part of the second triangle's weight-three single-regulator-logarithm coefficient can be separated exactly. Its entire dependence on the Gram letter is carried by sixteen times the Chavez–Duhr function \(\mathcal Q_3\), which also appears in the dimensional-regulator expansion of the one-loop three-mass triangle. The remainder has only linear longitudinal letters. This reduces a specific remaining integration problem; it does not evaluate the full regulated source or establish all-loop duality.

## Root coordinate

Use the [rational conic coordinate](collinear-root.md), put \(s=1-u=v+w\), and define

\[
a=\frac{v(x+1)}s,\qquad
b=\frac{vx-uw}{s x}.
\]

Then

\[
1-a=\frac{w-vx}s,\qquad
1-b=\frac{w(x+u)}{s x},\qquad
a-b=\frac{vx^2+uw}{s x}.
\]

These are precisely the two triangle roots, because

\[
ab=\frac{v\tau}{1+\tau},\qquad
(1-a)(1-b)=\frac{w}{1+\tau}.
\]

For the positive branch on the open longitudinal interval, \(0<b<a<1\). The original 434-word coefficient \(F_{s,2;1}\), meaning the coefficient of \(\log\epsilon\), becomes 144 words in the basis

\[
u,v,1-u,1-v,1-w,w,a,b,1-a,1-b,a-b,x.
\]

This change uses multiplicative identities only. Its tensor and exact inverse reconstruction are retained in [qbar-triangle-q3.json](qbar-triangle-q3.json).

## Triangle building block

Define the pure weight-two triangle numerator

\[
T_2(a,b)=2\operatorname{Li}_2(a)-2\operatorname{Li}_2(b)
+\log(ab)\log\frac{1-a}{1-b}.
\]

Its symbol is

\[
\mathcal S_2(T_2)=[ab]\otimes\left[\frac{1-a}{1-b}\right]
-[(1-a)(1-b)]\otimes\left[\frac ab\right].
\]

In the root-coordinate basis, the last-entry \([a-b]\) coproduct of the source coefficient is exactly

\[
\bigl[\mathcal S_3(F_{s,2;1})\bigr]^{a-b}=8\mathcal S_2(T_2).
\tag{1}
\]

This observation motivates comparison with the weight-three triangle function rather than an unrestricted fit to many trilogarithms.

The primary reference [Chavez and Duhr, arXiv:1209.2722v1, equation (30)](https://arxiv.org/html/1209.2722v1#S3.E30) defines \(\mathcal Q_3(a,b)\) through ordinary polylogarithms and two short GPL combinations. Its [equation (48)](https://arxiv.org/html/1209.2722v1#S4.E48) contains this function at first order in the dimensional regulator of the one-loop triangle. The triangle's dimensional regulator is distinct from the transverse insertion regulator \(\epsilon\) used in this unit.

[qbar-triangle-q3.py](qbar-triangle-q3.py) constructs the maximal symbol directly from that definition, omitting only the explicit \(\pi^2\log\) term, whose length-three symbol vanishes. It uses the usual total-differential recursion for the GPLs and the shuffle rule for products. The result has 56 words in \(a,b,1-a,1-b,a-b\), and satisfies

\[
\bigl[\mathcal S_3(\mathcal Q_3)\bigr]^{a-b}
=\tfrac12\mathcal S_2(T_2).
\tag{2}
\]

## Exact separation

Subtracting the coefficient fixed by (1)–(2) gives

\[
\boxed{
\mathcal S_3(F_{s,2;1})
=16\mathcal S_3(\mathcal Q_3(a,b))+\mathcal S_3(H).
}
\tag{3}
\]

The resulting 429-word tensor \(\mathcal S_3(H)\), in the original factor basis, has **no Gram-letter occurrence in any tensor slot**. Its complete alphabet is a subset of

\[
u,v,w,1-u,1-v,1-w,
x,x+1,x+u,vx-w,vx-uw.
\]

Thus all longitudinal letters of this remainder are linear. The equality in (3) is an exact tensor identity from the downloaded source coefficients, not a fit to numerical values. It is a symbol-level decomposition; function constants and branch completions are not fixed by it.

The JSON field `residual_old_alphabet` contains records `[word, rational_coefficient]`, with zero-based indices in its `old_alphabet` field. Its coefficients already include the original source denominator eight. They must not be divided by eight again. The `q3_symbol` field uses the five-letter `q3_alphabet` instead.

The corresponding projected kernel is

\[
K_{S_2}\,d\tau=
\frac1{vw}\,d_x\log\frac{a(1-b)}{b(1-a)}.
\]

The logarithmic argument differs from the previously used rational argument \((x+1)(x+u)/[(vx-uw)(vx-w)]\) only by a factor independent of \(x\). The completed linear-letter integration of \(H\) is recorded in [qbar-linear-triangle-residual.json](qbar-linear-triangle-residual.json) and the [integration note](qbar-linear-integration.md). The even-sector integrals have also been evaluated with the same moving \(x\) cutoff, in [qbar-linear-single-even-x-cutoff.json](qbar-linear-single-even-x-cutoff.json); these should be used when combining the pieces. The remaining special part is the integral of \(16\mathcal Q_3\) against this logarithmic kernel. Identifying \(\mathcal Q_3\) as a known triangle function suggests using its differential system or its next-weight triangle basis; no such integrated identity has yet been established here.

## Other coefficient

The complementary [even-sector reduction](qbar-single-log-even.md) shows that even components 1 and 4 use rational longitudinal alphabets after adding the previously missing letter \(1+\tau\). Their 767 and 728 original words reduce to 192 and 157. Even component 2 retains 54 conic-dependent words in a 155-word expression. A product of the one-loop triangle with just the two natural root-odd logarithms does not span that residual; further primitive weight-three information is needed.

The second triangle coefficient also cannot be only a logarithm times a weight-two function: its pairing with length-three free-Lie words is nonzero, while every such shuffle product pairs to zero. This is consistent with the appearance of \(\mathcal Q_3\).

## Bounded classical fit

An exploratory S-unit search is retained in [qbar-trilog-fit.py](qbar-trilog-fit.py), with [candidate symbols](qbar-trilog-candidate.json) and [fit data](qbar-trilog-fit.json). It uses cross ratios of longitudinal poles, their infinity limits, and triangle root ratios. The 234 accepted arguments span a rank-75 space of primitive weight-three tensors. They fit the primitive part of all five single-logarithm coefficients, but the second triangle requires 33 trilogarithms plus a large decomposable remainder in the selected basis. This is an existence-oriented algebraic fit, not a compact function reconstruction. The targeted separation (3) is more useful for the next integration step.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-triangle-q3.py
uv run research/antipodal-amplitude-duality/work/qbar-single-log-even.py
```

The optional classical fit runs with `uv run research/antipodal-amplitude-duality/work/qbar-trilog-fit.py`. Dependencies are pinned in each script. No endpoint limit, nonlinear BDS conversion, or physical all-loop assertion is included in these algebraic reductions.
