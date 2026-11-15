# Even coefficient of the single regulator logarithm

The first and fourth even coefficient symbols at weight three reduce to ordinary rational longitudinal letters. The second even coefficient retains a conic contribution. These are exact changes of multiplicative letter basis in the recorded fixed-longitudinal expansion; no endpoint limit or integral is taken.

## Reduction

Let \(w=1-u-v\) and use the rationalizing coordinate \(x\) of [collinear-root.md](collinear-root.md). The longitudinal variables obey

\[
\tau=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)},\qquad
1+\tau=\frac{(1-u)^2x}{(w-vx)(x+u)}.
\]

The second equation is needed in addition to the four letters that sufficed for the highest regulator logarithm. Write \(Q_1,Q_2\) for factors 13 and 14 of the zero-based source alphabet. Then, modulo nonzero constants,

\[
[\tau+u]=[1-u]+[Q_1]-[x+u]-[vx-w],
\]

\[
[1+u\tau]=[1-u]+[Q_2]-[x+u]-[vx-w].
\]

Solve these equations and the two longitudinal identities for the old letters \([x]\), \([x+1]\), \([Q_1]\), and \([Q_2]\). Leave \([x+u]\), \([vx-w]\), and \([vx-uw]\) as complementary conic directions. The resulting replacement is invertible on the letter space being used, so it loses no tensor data.

Applying it to each slot of \(F_{i,1}\), in the convention \(F_i=\sum_k\log^k\epsilon\,F_{i,k}/k!\), gives:

| Component | Original word count | Reduced word count | Word retaining a complementary conic letter |
| --- | ---: | ---: | ---: |
| Even 1 | 767 | 192 | 0 |
| Even 2 | 446 | 155 | 54 |
| Even 4 | 728 | 157 | 0 |

The rational alphabet for Even 1 is

\[
\{u,v,w,1-u,1-v,1-w,\tau,1+\tau,\tau+u\};
\]

for Even 4 replace \(\tau+u\) by \(1+u\tau\). Thus these two terms can be integrated in the original longitudinal variable using only poles at \(0,-1,-u\), or \(0,-1,-1/u\), respectively. Their external kinematic coefficients must still be treated as functions of \(u,v\).

Even 2 contains 54 words involving at least one of \(x+u,vx-w,vx-uw\) in this complementary basis. Splitting it into the part without these letters and the remaining part is a useful algebraic diagnostic; neither part is asserted separately to be an integrable symbol. In particular, dropping the residual part would change the source.

## Reproduction and scope

Run

```sh
uv run research/antipodal-amplitude-duality/work/qbar-single-log-even.py
```

The dependency-free script reads the recorded coefficient tensors, applies the explicit logarithmic identities with rational arithmetic, and writes [qbar-single-log-even.json](qbar-single-log-even.json). The JSON gives complete reduced symbols with rational coefficient strings and records the substitution itself.

No physical regulator cancellation follows from this alphabet reduction. The conic contribution of Even 2, the triangle sector, the common endpoint prescription, and the omitted nonlinear BDS contribution remain part of the source calculation.
