# Finite four-loop face certificate

The exact analytic partition leaves 41,391 unordered mixed Taylor coefficients of $\mathcal E^{(4)}(1-x,1-y,1)$. Every one has a strictly positive rigorous enclosure in [the completed certificate](certificate-engine/certificate.json). The smallest lower-endpoint enclosure occurs at $(i,j)=(227,89)$ and is

\[
[0.07216969772783654144547644\ \mathbin{\pm}\ 3.36\cdot10^{-27}],
\]

so every coefficient in the finite remainder exceeds $0.07216$. No coefficient was negative or unresolved. The full calculation used 128-bit Arb arithmetic through FLINT 3.6.0, retained at least 107 relative accuracy bits, and took 43.83 seconds on the available machine. [Every individual enclosure](certificate-engine/certificate-coefficient.jsonl), [the progress log](certificate-engine/run.log), and [the exact coverage verification](certificate-engine/verification.json) are retained.

Together with the first two normal-family proofs and the principal/residual analytic bounds, this completes the mixed-face coefficient partition. It is not a statement about the pure coefficients, which have known finite defects, or a proof of the four-loop bulk theorem. The assembled mathematical and computational argument remains pending independent review.

## Exact input

Write

\[
\mathcal E^{(4)}(1-x,1-y,1)=\sum_{i,j\ge0}c_{ij}x^iy^j.
\]

The physical normalization is the task coupling $a$, namely $\mathcal E^{(4)}=\mathtt{euvw}[4]/16$. [The preparation script](certificate-engine/prepare.py) reads the existing exact rational projected coproduct system and the exact author-basis boundary values. It forms the same face matrices as [the radial derivation](derive.py):

\[
A_0=M_{1-u}+M_{1-v}+M_{y_u}-M_{y_v},\qquad
A_1=-M_u+M_{y_u},\qquad A_2=-M_v-M_{y_v}.
\]

The branch convention is $\sqrt\Delta=v-u$ on the face, as recorded in [the exact radial expansion](radial.json). The matrices and the exact target row determine the actual amplitude; no asymptotic model is used.

Removing states that are not ancestors of the physical target leaves 429 of the 442 projected states, including the target. The three sparse matrices together contain 18,747 nonzero contributions. Each row is stored with a common positive integer denominator, at most 1,013,760; all remaining numerators are machine integers within signed 64-bit range. [The data manifest](certificate-engine/manifest.json) records the source SHA-256 hashes, the source-index map, and the generated [exact rational data](certificate-engine/data.txt).

Only boundary constants through weight seven can contribute to a nonconstant coefficient of the weight-eight target. These are exact polynomials in $\zeta_2,\zeta_3,\zeta_5,\zeta_7$, after the rational reductions of even zeta values. The top weight-eight additive constant is never a parent in the strictly weight-lowering differential system. It is therefore set to zero for this calculation of nonconstant coefficients. This omission has no effect on any certified mixed coefficient and makes no assertion about the function value at $(1,1,1)$. In particular, no numerical interpretation or substitution for the genuine multiple zeta value $\zeta(5,3)$ is involved.

## Streamed recurrence

Let $g_{r;i,j}$ be the coefficient of the retained basis state $r$. The radial differential equation gives, for $n=i+j>0$,

\[
n g_{r;i,j}
=\sum_s(A_0)_{rs}g_{s;i,j}
+\sum_s(A_1)_{rs}\sum_{a=0}^{i-1}g_{s;a,j}
+\sum_s(A_2)_{rs}\sum_{b=0}^{j-1}g_{s;i,b}.
\]

Every parent $s$ precedes $r$ in weight, so the current cell is determined by a forward pass through the states. Empty sums vanish, and $g_{r;0,0}$ is the exact boundary constant. Integer multiplication, addition, and one positive integer division per state implement this recurrence with outward enclosures. Initial zeta constants are themselves obtained with Arb's rigorous `arb_zeta_ui`.

[The C++ engine](certificate-engine/engine.cpp) processes increasing $i$, then increasing $j$. It stores the $x$ prefix for each retained column, one running $y$ prefix for the current row, and the current coefficient vector. The target is not stored in the prefix arrays because it is not a parent. Thus prefix storage is only $(90+1)\cdot428$ Arb entries, instead of a full two-dimensional state grid. The exact dependency envelope is downward closed, so every parent needed by every target is visited before the target. Each target passes `arb_is_positive`, rather than a midpoint test.

The original radial expansion contains 3,527 words and 5,051 distinct suffix states. A word-suffix implementation could also stream; the earlier large-memory estimates apply to unstreamed grids, not an intrinsic memory requirement. The function-level recurrence used here evaluates the entire needed envelope with modest memory and approximately $9.88\cdot10^8$ sparse contributions.

One new implementation check compares the computed $(3,3)$ coefficient with its independently extracted exact radial polynomial,

\[
c_{33}=\frac{286}{315}\zeta_2^3-\frac{25}{96}\zeta_2^2
-\frac1{54}\zeta_2\zeta_3+\frac{11563}{103680}\zeta_2
+\frac5{108}\zeta_5+\frac{7997}{124416}.
\]

The two rigorous balls overlap. This targeted check tests the new recurrence's normalization and indexing; the actual certificate follows from its exact recurrence and interval arithmetic.

## Exhaustive domain

Symmetry gives $c_{ij}=c_{ji}$, so take $i\ge j\ge1$. The already proved normal families cover $j=1,2$. [The final bulk certificate](principal-residual-bulk-64.json) covers $i,j\ge90$, from the exact harmonic threshold $H_{i-1},H_{j-1}\ge81/16$. [The directional band certificate](principal-band.json) covers the large-$i$ part of each remaining row. The corresponding remaining upper limits are:

| Smaller index $j$ | Remaining larger index $i$ |
| --- | --- |
| $3$ | $3\le i<2436$ |
| $4,5$ | $j\le i<2150$ |
| $6$ | $6\le i<1898$ |
| $7$ | $7\le i<1675$ |
| $8\le j\le11$ | $j\le i<1304$ |
| $12\le j\le15$ | $j\le i<897$ |
| $16\le j\le23$ | $j\le i<699$ |
| $24\le j\le31$ | $j\le i<481$ |
| $32\le j\le47$ | $j\le i<424$ |
| $48\le j\le63$ | $j\le i<258$ |
| $64\le j\le89$ | $j\le i<228$ |

The exact sum is 41,391 unordered pairs; the largest indices are $(2435,89)$, meaning the separate coordinate maxima. The minimal downward recurrence envelope contains 52,701 cells, including the dependency columns $j=0,1,2$. The [domain generator](certificate-engine-principal-core.py), [count artifact](certificate-engine-principal-core.json), and [domain file](core-domain.txt) retain the integer cutoffs and source bindings. [A separate domain reader](certificate-engine/check-domain.py) reconstructs the rational harmonic cutoffs and the envelope directly from the final analytic JSON files, confirming the count without importing the generator.

The [output verifier](certificate-engine/verify-certificate.py) checks that the completed run contains exactly this pair set, with no duplicate or omitted pair, that every printed ball has a positive rational lower endpoint, and that all per-column counts agree. It binds the exact source, domain, engine, and output hashes. This is an exhaustive finite remainder of an infinite-index proof, not a positive finite box presented as evidence for an unbounded claim.

The radial iterated-integral representation converges locally uniformly for $|x|,|y|<1$. Consequently positivity of every $c_{ij}$ with $i,j\ge1$ gives

\[
(-1)^{r+s}\partial_u^r\partial_v^s\mathcal E^{(4)}(u,v,1)>0,
\qquad r,s\ge1,\quad 0<u,v<1.
\]

The full theorem and its analytic pieces are organized in [the face note](../four-loop-face.md).

## Reproduction

Run these commands from the repository root. The first command regenerates exact data; the domain generator binds the final analytic partition. The output verifier performs count and enclosure checks without recomputing the amplitude.

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/prepare.py
uv run research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine-principal-core.py
uv run research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/check-domain.py
clang++ -O3 -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib -Wl,-rpath,/opt/homebrew/lib research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/engine.cpp -lflint -lgmp -lmpfr -o /tmp/four-loop-face-certificate
/tmp/four-loop-face-certificate research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/data.txt research/six-point-complete-monotonicity/work/four-loop-face/core-domain.txt 128 research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/certificate 200
uv run research/six-point-complete-monotonicity/work/four-loop-face/certificate-engine/verify-certificate.py
```

The Homebrew include/library paths identify the local FLINT installation and can be replaced by another installation of the same API. The engine itself accepts explicit input paths, precision, output prefix, and progress interval. The retained [calibration](certificate-engine/calibration.json) used the optional maximum indices $(128,16)$, processed 2,193 cells in 1.82 seconds, and was used only to decide whether the complete certificate was affordable. No further amplitude sampling or precision repeat was needed after the complete rigorous run succeeded.
