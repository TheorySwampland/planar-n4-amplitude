# Asymmetric four-loop bulk derivative test

At the asymmetric point $(u,v,w)=(0.8,0.1,0.005)$, all 20 sampled signed Taylor coefficients of

\[
H=-\partial_u\partial_v\partial_w\mathcal E^{(4)}
\]

through three additional derivative orders are positive. They comprise the value of $H$, three first derivatives, six second derivatives, and ten third derivatives, corresponding to full-support amplitude derivative orders three through six. No zero or negative coefficient was observed. [The complete jet](four-loop-asymmetric/mixed-jet.json) retains every coefficient.

\[
H(0.8,0.1,0.005)
=563927.970955168659662049758007847587100557644\ldots.
\]

The smallest signed scaled coefficient in the test is

\[
-0.8\,\partial_uH
=387621.419749221790917407822248486780551435397\ldots.
\]

The point belongs to the original target domain $P$: its coordinate sum is $0.905$ and $\Delta=0.007425>0$. Unlike the earlier diagonal four-loop probes, this test is away from the locus where the new odd-sector primitive obstruction vanishes. It finds no counterexample at this one point; it neither identifies the new kernel nor proves an infinite-order derivative theorem.

## Exact reuse

No new coordinate continuation was needed. The existing [five-loop asymmetric basis](five-loop-asymmetric/point.json) retains all 441 author-basis states through weight seven, with the exact original-index map in its [reduced system](five-loop-asymmetric/system.json). The physical four-loop target has weight eight and normalization

\[
\mathcal E^{(4)}=\mathtt{euvw[4]}/16.
\]

Its exact first coproduct in the unchanged [four-loop system](four-loop-scan/system.json) therefore determines every nonconstant derivative from those lower-weight functions. The [reuse check](four-loop-asymmetric/reuse-check.json) records the lower-state map and exact agreement of all nine lower-weight letter matrices.

The value of $\mathcal E^{(4)}$ itself was not retained by the five-loop dependency closure. That value is unnecessary for this task: the top additive constant is not a parent of any differential equation. [The new wrapper](four-loop-asymmetric/mixed_jet.py) consequently supplies a zero placeholder for that unused constant and reports only derivatives of $H$. It does not report or infer a four-loop amplitude value.

The saved lower states inherit the previously completed positive-real-square-root continuation along

\[
(0.1,0.1,0.1)\longrightarrow(0.1,0.1,0.005)
\longrightarrow(0.8,0.1,0.005),
\]

entirely inside $P$. Their numerical boundary normalization and the repaired Mathematica number parser are unchanged. No genuine multiple zeta value is reevaluated or replaced by a Hurwitz value. The new [adapted point](four-loop-asymmetric/point.json) and output retain hashes of the reused endpoint, source systems, and existing jet engine.

## Coefficient convention

With independent negative-displacement coordinates $u=u_0(1-s)$, $v=v_0(1-t)$, $w=w_0(1-r)$, define

\[
c_{ijk}=[s^it^jr^k]\mathcal E^{(4)}
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr).
\]

The reported coefficients are exactly

\[
\begin{aligned}
H_{ijk}
&=[s^it^jr^k]H\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr)\\
&=\frac{(-1)^{i+j+k}u_0^iv_0^jw_0^k}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^kH\\
&=\frac{(i+1)(j+1)(k+1)}{u_0v_0w_0}
c_{i+1,j+1,k+1}.
\end{aligned}
\]

Thus the requested order-three jet of $H$ is extracted from the order-six independent-variable amplitude jet. The factorial ratios and all three separate coordinate scales are retained. The wrapper reuses the established [four-loop bulk jet engine](four-loop-cube/mixed_jet.py); it changes the source point and scope rather than its derivative recurrence.

Some representative coefficients are:

| Multiindex of $H$ | Signed scaled coefficient, approximately |
| --- | --- |
| $(0,0,0)$ | $563927.970955168660$ |
| $(1,0,0)$ | $387621.419749221791$ |
| $(0,1,0)$ | $692218.726327715616$ |
| $(0,0,1)$ | $762092.628822972731$ |
| $(1,1,1)$ | $597272.449029388415$ |
| $(3,0,0)$ | $409354.970696237910$ |

## Numerical limitation

The endpoint values and jet arithmetic use 90 decimal digits. The new jet calculation took 5.49 seconds, and the largest imaginary part among the reported coefficients was approximately $3.22\cdot10^{-53}$. The inherited coordinate transport used Taylor order 100; its complete segment and accuracy diagnostics are documented in [the five-loop asymmetric note](five-loop-asymmetric.md).

These are arbitrary-precision evaluations without rigorous real truncation or rounding enclosures. Small imaginary residuals and last retained terms do not themselves certify accuracy. Since every requested sign was positive and well separated from zero, no extra point, precision repetition, or finite-difference counterexample certificate was pursued. The positive finite sample remains exploratory numerical evidence for the actual four-loop amplitude's full-support derivative sector.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-asymmetric/mixed_jet.py --extra-order 3
```

The wrapper declares its `mpmath` dependency, reuses the saved endpoint, and writes only the new asymmetric four-loop artifacts. [The run log](four-loop-asymmetric/run.log) records the completed calculation. No previous three-, four-, or five-loop artifact is modified.
