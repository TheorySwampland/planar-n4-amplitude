# Dilogarithm factor review

All fourteen factors in [qbar-dilog-factor.json](qbar-dilog-factor.json) reconstruct exactly from their stated dilogarithm arguments. An independent direct calculation also reproduces the complete \(\delta_{2,2}\) of \(E_{1,0}+E_{4,0}-2W_4\) from these seven wedges, starting with the 11,967 original-polynomial source words. No sign, normalization, or chart-mapping discrepancy was found.

## Direct rational check

The [review script](qbar-dilog-factor-review.py) works directly over \(\mathbb Q(u,v,x)\), setting \(w=1-u-v\) and

\[
\tau=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)}.
\]

It does not import the fitting script or use the stored old-to-\(\tau\) alphabet substitution. It factors each of the twenty used rational arguments and its complement into monic irreducible polynomials, constructs \(-[1-z]\wedge[z]\), and checks every factor against the rational pullback of its target exterior vector. It separately checks the stored candidate logarithms against these direct factorizations. Finally, it applies \(\delta_{2,2}(abcd)=(a\wedge b)\wedge(c\wedge d)\) directly to the original source and compares the resulting 1,046 rational cobracket coefficients with the seven reconstructed wedges. Every residual is zero.

The [JSON record](qbar-dilog-factor-review.json) retains the per-argument and per-factor results. Reproduce with `uv run research/antipodal-amplitude-duality/work/qbar-dilog-factor-review.py`.

## Representative argument

Let \(s=1-u\) and \(D_j=\operatorname{Li}_2(z_j)\). The indices below retain the candidate numbering in the fit artifact.

| \(j\) | \(z_j\) |
|---:|---|
| 0 | \(u\) |
| 1 | \(v\) |
| 2 | \(-\tau\) |
| 3 | \(u+v=1-w\) |
| 4 | \(-u\tau\) |
| 5 | \(-v/u\) |
| 6 | \(-\tau/u\) |
| 7 | \(s/v\) |
| 8 | \((1-v)/u\) |
| 9 | \(-(\tau+u)/s\) |
| 10 | \(w/(1+u\tau)\) |
| 12 | \(v\tau/(\tau+u)\) |
| 15 | \(-u(1+\tau)/s\) |
| 18 | \((vx-w)/(vx-uw)\) |
| 19 | \(-x/u\) |
| 20 | \((x+1)/(x+u)\) |
| 23 | \(s/[v(x+1)]\) |
| 24 | \(w/(vx)\) |
| 30 | \(us/[v(x+u)]\) |
| 33 | \(u(x+1)/(x+u)\) |

## Factor pair

The exact result is

\[
\delta_{2,2}(E_{1,0}+E_{4,0}-2W_4)
=\sum_{i=1}^7\delta F_i\wedge\delta G_i,
\qquad \delta\operatorname{Li}_2(z)=-[1-z]\wedge[z],
\]

with the following representatives. The equations identify exterior weight-two factors; no unspecified product-logarithm term is needed for this use.

| \(i\) | \(F_i\) | \(G_i\) |
|---:|---|---|
| 1 | \(D_0-\tfrac12D_4+\tfrac12D_6\) | \(6D_0+6D_2-7D_4+D_6-6D_9+6D_{15}\) |
| 2 | \(D_2-D_3-D_5-D_7+D_{10}\) | \(-D_4+D_{10}\) |
| 3 | \(D_6+D_{12}\) | \(-D_1+D_2-D_7-D_8-D_{12}\) |
| 4 | \(\tfrac12(-D_{18}+D_{20}-D_{23}+D_{30})\) | \(-4D_0+4D_1-4D_2+4D_3+4D_4-4D_9-4D_{15}\) |
| 5 | \(-2D_0-2D_2-D_7-2D_{19}-2D_{20}+2D_{23}-2D_{24}-2D_{30}+2D_{33}\) | \(-2D_0-4D_2+2D_4-2D_9+D_{10}-D_{12}-2D_{15}\) |
| 6 | \(D_2\) | \(2D_0+4D_2+2D_4+4D_7-2D_9-2D_{15}+4D_{18}+4D_{19}-8D_{23}+4D_{24}-4D_{33}\) |
| 7 | \(-D_{18}+D_{20}+D_{23}-D_{30}\) | \(-4D_0-4D_2-4D_7-4D_{18}-4D_{19}+8D_{23}-4D_{24}+4D_{33}\) |

Together with the [mixed dilogarithm block](qbar-dilog-wedge-lift.md), this table specifies a finite function expression with exactly the full nonclassical cobracket. It does not identify the complete weight-two source functions, fix their branch constants, or reconstruct the weight-four classical remainder.

## Root coordinate

For the existing triangle roots

\[
a=\frac{v(x+1)}s,\qquad b=\frac{vx-uw}{sx},
\]

the four arguments in \(F_4\) and \(F_7\) become

\[
z_{18}=\frac{b-v}{ub},\qquad
z_{20}=\frac a{a-v},\qquad
z_{23}=\frac1a,\qquad
z_{30}=\frac u{a-v}.
\]

The rational involution \(\iota:x\mapsto-uw/(vx)\) exchanges \(a\) and \(b\) and leaves \(\tau\) fixed. Define another root pair

\[
c=\frac{a-v}{u},\qquad d=\frac{b-v}{u}.
\]

Then \(c\leftrightarrow d\) under \(\iota\), and

\[
cd=-\frac{v}{u(1+\tau)},\qquad
(1-c)(1-d)=-\frac{w\tau}{u(1+\tau)}.
\]

The script checks that \(\delta F_4\) is involution-even. Although \(\delta F_7\) has both parities, its odd part has the concise triangle interpretation

\[
\boxed{\delta\frac{F_7-\iota F_7}{2}
=\frac12\delta\left[T_2(c,d)-T_2(a,b)\right]},
\]

where

\[
T_2(p,q)=2\operatorname{Li}_2(p)-2\operatorname{Li}_2(q)
+\log(pq)\log\frac{1-p}{1-q}.
\]

Indeed, \(F_7=2F_4+2[\operatorname{Li}_2(1/a)-\operatorname{Li}_2(1/c)]\). Take the odd exterior projection, use the evenness of \(\delta F_4\), and apply \(\delta\operatorname{Li}_2(1/z)=-\delta\operatorname{Li}_2(z)\). This proves the boxed formula, which was also checked directly in \(\mathbb Q(u,v,x)\). It identifies an explicit difference of two triangle numerators modulo weight-two products and constants; it is not a branch-resolved equality of the full functions or a claim that \(F_7\) itself is odd.
