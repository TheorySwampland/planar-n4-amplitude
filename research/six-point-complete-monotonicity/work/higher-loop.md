# Higher-loop exploration

Research date: 2026-11-15. The target and normalization are those of [the authoritative problem](../input/38-six-point-complete-monotonicity.md). This note records an analytic three-loop boundary result, a finite five-loop coefficient scan, and the location of higher-loop data. It does not establish complete monotonicity of the full amplitude beyond the results recorded elsewhere.

## Boundary result

Let \(t_v=\log(1/v)\), \(t_w=\log(1/w)\). The leading-power approximation as \(v,w\to0\) at fixed \(0<u<1\) has the form

\[
\mathcal E(u,v,w;a)\sim\sum_{L\ge0}(-a)^L Q_L(u,v,w),\qquad
Q_L=\sum_{n,k\ge0}\widetilde e^{(L)}_{n,k}(u)t_v^nt_w^k.
\]

The ordinary BDS-like normalization and coupling \(a\) match the task. The coefficient functions through five loops are given in the author ancillary file [eTilde_u_HPL_expressions.dat](higher-loop/1611.08325v2/eTilde_u_HPL_expressions.dat) to [Dixon–von Hippel–McLeod–Trnka, arXiv:1611.08325v2, section 6.4](https://arxiv.org/html/1611.08325v2). The retained [author source](higher-loop/1611.08325v2/Positivity.tex) identifies the expansion by the label `EMHVu00expansion`.

**Derived result.** Every coefficient \(\widetilde e^{(L)}_{n,k}(u)\) for \(1\le L\le3\) is completely monotone on \(0<u<1\). Consequently each leading-power model \(Q_L\), \(1\le L\le3\), is completely monotone in the three independent variables on \((0,1)^3\). The proof below covers every derivative order; it is not an inference from a numerical scan. This new derivation has not been independently reviewed.

### Coefficient criterion

Write \(z=1-u\). For analytic functions on \(|z|<1\), use \(A\succeq B\) to mean that every Taylor coefficient of \(A-B\) is nonnegative. If \(F(z)\succeq0\), then

\[
(-1)^m\frac{d^m}{du^m}F(1-u)=F^{(m)}(z)\ge0,
\qquad m\ge0,\quad 0<z<1.
\]

All harmonic polylogarithms used here have binary index words ending in 1 and argument \(z\). They have nonnegative Taylor coefficients. In fact, with \(c_n(w)=[z^n]H_w(z)\), their iterated-integral definition gives

\[
c_n(0w)=\frac{c_n(w)}n,\qquad
c_n(1w)=\frac1n\sum_{j=0}^{n-1}c_j(w),\qquad n\ge1.
\]

The empty word is the constant 1. These recurrences also show convergence and permit termwise differentiation on compact subsets of \(|z|<1\).

### Three-loop certificate

All one- and two-loop coefficient functions in the ancillary file are positive linear combinations of these HPLs and positive constants. At three loops only \(\widetilde e_{0,0}\), \(\widetilde e_{1,0}\), and \(\widetilde e_{2,1}\) contain negative coefficients in that representation; symmetry supplies the reversed log indices.

First,

\[
H_{1,0,1}\succeq H_{0,1,1},
\]

because, with \(h_N^{(p)}=\sum_{j=1}^N j^{-p}\),

\[
[z^n]H_{1,0,1}=\frac{h_{n-1}^{(2)}}n,
\qquad
[z^n]H_{0,1,1}=\frac{h_{n-1}^{(1)}}{n^2},
\]

and \(n/j^2\ge1/j\) for \(1\le j<n\). Thus

\[
\widetilde e^{(3)}_{2,1}
=\frac1{16}\left(3H_{0,0,1}+H_{1,0,1}-H_{0,1,1}\right)\succeq0.
\]

The only negative contribution to \(\widetilde e^{(3)}_{1,0}\) is \(-\zeta_2H_{0,1,1}/8\), and its positive \(H_{1,0,1}\) coefficient is \(\zeta_2/2\). The same inequality absorbs the negative term, leaving nonnegative coefficients.

For \(\widetilde e^{(3)}_{0,0}\), the negative part is exactly

\[
-\frac{\zeta_3}{2}\left(H_{0,0,1}+H_{0,1,1}\right).
\]

Define

\[
D=H_{0,0,0,0,0,1}+H_{1,0,0,0,0,1},\qquad
B=H_{0,0,1}+H_{0,1,1}.
\]

Then \(D\succeq B\). At \(n=1\) both coefficients equal 1. For \(n\ge2\),

\[
[z^n]D=\frac1{n^6}+\frac{h_{n-1}^{(5)}}n\ge\frac1n,
\qquad
[z^n]B=\frac1{n^3}+\frac{h_{n-1}^{(1)}}{n^2}
\le\frac1{n^3}+\frac{n-1}{n^2}\le\frac1n.
\]

The original positive coefficients of the two HPLs in \(D\) are \(15/2\) and \(9/2\). Allocate \(\zeta_3D/2\) to absorb \(\zeta_3B/2\); the remaining coefficients stay positive because \(\zeta_3<3/2\). Every other HPL coefficient and constant in \(\widetilde e^{(3)}_{0,0}\) is nonnegative. This proves the coefficient claim.

The ancillary file has an apparent indexing typo: it lists the irrelevant zero \(\widetilde e^{(3)}_{5,5}=0\), while \(\widetilde e^{(3)}_{5,1}\) is absent. No source file was modified. The missing coefficient is zero independently: the supplied remainder expansion in section 6.1 has log degree \(n+k\le L\), and at three loops the degree-six terms of \(\mathcal E\) can therefore come only from cubing the one-loop logarithm. Its highest-degree part is a multiple of \(t_v^2+t_w^2\), whose cube has no \(t_v^5t_w\) term.

Finally \(-\log v\) and \(-\log w\) are completely monotone and nonnegative on \((0,1)\). Closure under nonnegative sums and products proves the claim for \(Q_L\).

### Scope

The theorem concerns a specified leading-power approximation. It does not allow differentiation of omitted power corrections without estimates. In particular, large or specially chosen mixed derivatives can eliminate the leading-power terms and leave the corrections dominant. A proof for \(Q_L\) therefore neither proves nor disproves the full-amplitude conjecture at the same loop order.

## Five-loop scan

[scan-series.py](higher-loop/scan-series.py) parses only the arithmetic and HPL expressions in the author data and implements the coefficient recurrences above. It does not execute the downloaded Mathematica expressions.

Run from the repository root:

```sh
uv run --with mpmath research/six-point-complete-monotonicity/work/higher-loop/scan-series.py --max-power 400 --precision 80
```

[series-scan.json](higher-loop/series-scan.json) contains the result for all 90 supplied assignments, grouped as 4, 9, 16, 25, and 36 assignments at loop orders 1 through 5. This count includes the extraneous three-loop zero described above. For every assignment, the coefficients of \(z^q\), \(0\le q\le400\), had no value below \(-10^{-65}\), at 80 decimal digits of working precision. This is numerical evidence, not an interval certificate and not a proof for \(q>400\). It suggests pursuing finite symbolic domination certificates at four and five loops.

### Exact extension

The follow-up [HPL coefficient certificate](hpl-certificate.md) establishes complete monotonicity of every supplied four- and five-loop coefficient function by finite symbolic decompositions and rigorous zeta enclosures. Together with the handwritten proof above, this extends the boundary-model result through five loops. That proof has no Taylor-order cutoff; the scan is retained as the exploratory calculation that led to it. The full-amplitude limitation concerning omitted power corrections remains unchanged.

## Origin route

[origin.md](origin.md) records a separate all-loop origin model involving the octagon and hexagon anomalous dimensions. It gives an exact octagon sign proof, positive scalar signs in 25-loop author data, and a conditional complete-monotonicity argument for the exponentiated model. The source's all-loop origin formula and the remaining scalar inequalities are not proved by that calculation. Its power corrections are again essential for some mixed derivatives.

## Data map

The [official Cosmic repository](https://s3df.slac.stanford.edu/people/lance/Cosmic/index.html) provides function-level coproduct data through eight loops. Its compact HPL results on \((u,u,1)\) and \((u,1,1)\) lie outside the target region \(P\), so signs on those lines are not direct tests here. Cosmic normalization must be removed before testing the fixed amplitude of this task. The [older Steinmann repository](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html) supplies non-cosmic results through five loops.

A search also found a [nine-loop data page](https://smsharma.io/cosmic-nine-loops/) posted after the baseline's literature check. It describes an AI-generated amplitude calculation and gives assumptions and validation caveats. That data was not used as authoritative input for any result in this note. A focused search did not locate a new direct all-loop proof or counterexample to the specified complete-monotonicity claim; this is a search result, not a theorem of absence.

## Provenance

The two files under `higher-loop/1611.08325v2/` were extracted unchanged from `https://arxiv.org/src/1611.08325v2` on 2026-11-15. The ancillary file's SHA-256 is `abeaeec3172f901fed70e868c5c43f200de1a88c428b1625d703b1f4978a9633`.
