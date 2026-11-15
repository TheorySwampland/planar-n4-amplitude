# Highest regulator logarithm

The weight-two coefficient of the highest regulator logarithm in the assembled two-loop source reduces to the four-letter alphabet \(u,\tau,\tau+u,1+u\tau\). It needs no conic root. This gives a much smaller first calculation of integrated regulator cancellation than the full weight-four source.

## Convention and reduction

Use the shuffle decomposition of [qbar-source-assembly.md](qbar-source-assembly.md):

\[
F=\sum_k\frac{\log^k\epsilon}{k!}F_k.
\]

The functions below represent \(F_2\); the actual coefficient of \(\log^2\epsilon\) is \(F_2/2\). Only their weight-two symbols are fixed. In terms of the factorized longitudinal alphabet, the four new logarithmic letters are

\[
[u],\quad
[\tau]=[x+1]+[vx-uw]-[vx-w]-[x+u],
\]

\[
[\tau+u]=[u-1]+[Q_1]-[x+u]-[vx-w],
\]

\[
[1+u\tau]=[u-1]+[Q_2]-[x+u]-[vx-w],
\]

where \(Q_1,Q_2\) are factors 13 and 14 in the zero-based basis of `qbar-source-assembly.json`. Constant signs are invisible to the maximal symbol. [qbar-leading-log.py](qbar-leading-log.py) extracts each coefficient matrix in this four-letter basis and reconstructs the original tensor exactly. All five components pass; their matrices are saved in [qbar-leading-log.json](qbar-leading-log.json).

## Function representative

Set

\[
h(z)=\log^2z-8\log z\log(1+z)+8\log^2(1+z),
\qquad
j(z)=-\log^2z-4\operatorname{Li}_2(-z).
\]

The following representatives have exactly the reduced weight-two symbols:

\[
\begin{aligned}
F_{2,+,1}&\simeq h(\tau/u),\\
F_{2,+,2}&\simeq j(\tau/u),\\
F_{2,+,4}&\simeq h(u\tau),\\
F_{2,s,1}&\simeq4\left[-\log u\log\tau
+\operatorname{Li}_2(-\tau/u)-\operatorname{Li}_2(-u\tau)\right],\\
F_{2,s,2}&\simeq0.
\end{aligned}
\tag{1}
\]

Here \(\simeq\) means equality of the weight-two maximal symbols, not a completed function-level identity. For example, the first coefficient matrix in the ordered basis \(([u],[\tau],[\tau+u],[1+u\tau])\) is

\[
\begin{pmatrix}
2&6&-8&0\\
6&2&-8&0\\
-8&-8&16&0\\
0&0&0&0
\end{pmatrix}.
\]

Writing \(A=\log(u/(\tau+u))\) and \(B=\log(\tau/(\tau+u))\), this symmetric matrix is the symbol of \(A^2+B^2+6AB=h(\tau/u)\). The other identities follow from \(\mathcal S(\operatorname{Li}_2(-z))=-[1+z]\otimes[z]\) and the logarithmic shuffle rule. In particular, the nonsymmetric second component becomes \(-2[z]\otimes[z]+4[1+z]\otimes[z]\) with \(z=\tau/u\), giving \(j(z)\).

## First integral to evaluate

The contribution of this sector to the fixed-longitudinal source is

\[
\frac{\log^2\epsilon}{2}\int d\tau\,
\left(K_1^+F_{2,+,1}+K_2^+F_{2,+,2}
+K_4^+F_{2,+,4}+K_{S_1}F_{2,s,1}\right),
\]

using the kernels already recorded. The second triangle component vanishes at this symbol weight. Thus its integral can be computed using only ordinary rational kernels and dilogarithms of \(-\tau/u\) and \(-u\tau\), before attempting the more complicated weight-three and weight-four sectors.

The subsequent [integration calculation](qbar-leading-integral.md) gives an explicit primitive and proves cancellation of this fixed-longitudinal sector's maximal symbol. The order of the transverse residue and longitudinal integral, and any nonlinear BDS-conversion contribution, still require control. A positive-weight constant omitted from (1) cannot change the maximal weight-five symbol after multiplying by \(\log^2\epsilon\) and integrating once, but it can affect numerical function values and lower-length data.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-leading-log.py
```

The script is dependency-free and uses exact rational arithmetic. It verifies the four-letter reduction of the available source tensors; it does not test the physical all-loop proposition.
