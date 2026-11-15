# Bounded Hausdorff-moment test

The proposed nonnegative-density condition has **no certified violation in the prescribed bounded test**. Of 1,024 finite differences, 984 have strictly positive rational enclosures, 40 remain uncertain, and none has a strictly negative enclosure. This does not establish nonnegative density or the Hausdorff-moment property.

## Hypothesis and retained input

For the first transverse pair, the [exact density representation](coefficient-density.md) is

$$
c_{11n}=\int_0^1r^{n-1}\mathcal W_{11}(r)\,dr,
\qquad n\ge1.
$$

If $\mathcal W_{11}\ge0$, then every signed finite difference must satisfy

$$
D_{n,k}:=\sum_{j=0}^{k}(-1)^j\binom{k}{j}c_{11,n+j}
=\int_0^1r^{n-1}(1-r)^k\mathcal W_{11}(r)\,dr\ge0.
$$

The test uses only entries $n=1,\ldots,64$ from the existing [99,999-coefficient interval artifact](../four-loop-bulk-line/certificate-coefficient.jsonl). Its [normalization manifest](../four-loop-bulk-line/certificate-manifest.json) identifies these entries directly as $c_{11n}$, rather than the derivative coefficients $n c_{11n}$. No amplitude coefficient, HPL recurrence, or interval engine was recomputed.

## Exact interval calculation

[density-test.py](density-test.py) parses each retained midpoint and radius as exact rational numbers. For a positive binomial weight it uses the original lower endpoint in the lower bound and the upper endpoint in the upper bound; for a negative weight it reverses those endpoints. This encloses the exact finite difference without assuming any independence of the original coefficient errors.

The prescribed range is

$$
1\le n\le32,\qquad1\le k\le32.
$$

[density-test.json](density-test.json) records the source hash and both rational endpoints for all 1,024 differences. The outcome is

| Classification | Count |
| --- | ---: |
| Strictly positive enclosure | $984$ |
| Strictly negative enclosure | $0$ |
| Enclosure containing zero | $40$ |

Every tested difference of order at most 26 is certified positive. The uncertain counts by order are

| Order $k$ | Uncertain count |
| --- | ---: |
| $27$ | $2$ |
| $28$ | $4$ |
| $29$ | $6$ |
| $30$ | $8$ |
| $31$ | $9$ |
| $32$ | $11$ |

The first uncertain case ordered by $(k,n)$ is $(n,k)=(31,27)$, with the exact interval

$$
\left[
-\frac{251951685511}{5000000000000000000000000000},
\frac{153994505511}{5000000000000000000000000000}
\right].
$$

Its interval width reflects amplification of the retained printed coefficient radii by large binomial weights. An uncertain enclosure proves neither sign.

## Scope and reproduction

No negative witness was obtained, so no sign-changing-density consequence follows from this test. The positive finite results are only necessary evidence for the stronger density condition. They neither prove that condition nor strengthen the already proved complete monotonicity of the bulk boundary line. The test stops at the requested range; no further order, index, or precision calculation is performed.

```sh
uv run python research/six-point-complete-monotonicity/work/four-loop-bulk/density-test.py
```
