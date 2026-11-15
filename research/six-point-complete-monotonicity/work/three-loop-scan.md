# Full three-loop derivative exploration

## Result

The first full three-variable derivative calculation from the exact non-cosmic coproduct data finds no counterexample to the target amplitude, but finds a reproducible numerical failure of the stronger logarithmic-coefficient condition.

Define

\[
F_3=-\mathcal E^{(3)},\qquad
H_3=-[a^3]\log\mathcal E
=-\mathcal E^{(3)}+\mathcal E^{(1)}\mathcal E^{(2)}-\tfrac13(\mathcal E^{(1)})^3.
\]

For either function \(F\), the stored coefficient is

\[
C_{ijk}[F;x]=[s^it^jr^k]F(x(1-s),x(1-t),x(1-r))
=\frac{(-1)^{i+j+k}x^{i+j+k}}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^k F(x,x,x).
\]

At \(x=0.1\),

\[
C_{222}[H_3;0.1]
=-0.0149208195169013395547880804429834527190652695,
\]

whereas \(C_{222}[F_3;0.1]=0.973704869302553332830249005704042450454153>0\). Thus the actual derivative of the signed logarithmic coefficient is

\[
\partial_u^2\partial_v^2\partial_w^2H_3(0.1,0.1,0.1)
\simeq-119366.5561352107164383046435439.
\]

This numerical sign failure was repeated with increased working precision and Taylor order. It rules against pursuing the stronger logarithmic-CM assertion as an unrestricted working conjecture. It is **not an interval-certified counterexample**, and it is **not a counterexample to the requested amplitude proposition**. The leading-power origin logarithm has no three-variable mixed derivatives, so this sector specifically probes information absent from that model.

An even simpler failing logarithmic sector appears closer to the origin:

\[
C_{111}[H_3;0.01]=-0.0789329187871139290417166616798482158057424683.
\]

Because the total order is odd, this equals \(-10^{-6}\partial_u\partial_v\partial_wH_3(0.01,0.01,0.01)\). The corresponding target-amplitude coefficient is positive.

## Coverage

Every stored coefficient of \(F_3\) is strictly positive. No zeros were observed.

| Diagonal point \(x\) | Total derivative order | Coefficient count | Negative \(H_3\) coefficient count | First negative logarithmic sector |
| --- | --- | --- | --- | --- |
| 0.1 | 10 | 286 | 35 | \((2,2,2)\) |
| 0.24 | 10 | 286 | 25 | Permutations of \((2,3,3)\) |
| 0.01 | 6 | 84 | 20 | \((1,1,1)\) |
| 0.001 | 6 | 84 | 20 | \((1,1,1)\) |

The 740 amplitude coefficients comprise four values, 96 pure derivatives, 360 derivatives involving exactly two variables, and 280 involving all three variables. Symmetry-related coefficients are counted separately; these are numerical coverage counts, not independent inequalities. Repeated calculations at \(x=0.1\) are excluded from this total.

The first two points test the full amplitude at an ordinary interior point and near the discriminant boundary. The final two points were requested to diagnose the power-suppressed logarithmic failure for an analytic origin expansion; they are a targeted continuation of that hypothesis, rather than a general phase-space scan.

| \(x\) | \(C_{111}[H_3;x]\) | \(C_{222}[H_3;x]\) | \(C_{222}[F_3;x]\) |
| --- | --- | --- | --- |
| 0.24 | 1.26947467646012 | 0.0137864216046089 | 0.614771452866241 |
| 0.1 | 0.648398603503618 | -0.0149208195169013 | 0.973704869302553 |
| 0.01 | -0.0789329187871139 | -0.0155239961200792 | 3.23145838663377 |
| 0.001 | -0.0741461326327019 | -0.00405567669411114 | 8.34586260924195 |

The diagonal amplitude values include

\[
\begin{aligned}
\mathcal E^{(3)}(0.1,0.1,0.1)
&=-204.1786654459145283588177035172839646067422927297\ldots,\\
\mathcal E^{(3)}(0.24,0.24,0.24)
&=-50.6158648750993963934238064684778430818815243303\ldots.
\end{aligned}
\]

## Source and normalization

The input is the unchanged [official Steinmann coproduct file](https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m), locally stored as [hexagon_coproducts_5loops.m](three-loop/hexagon_coproducts_5loops.m), ancillary to [arXiv:1609.00669](https://arxiv.org/abs/1609.00669). It specifies both the differential and the exact value at \((1,1,1)\) for every basis function required here. No cosmic normalization is introduced. The task convention is \(\mathcal E^{(L)}=\mathtt{euvw[L]}/2^L\).

[extract.wl](three-loop-scan/extract.wl) exports the exact rational sparse letter matrices and boundary constants into [system.json](three-loop-scan/system.json). Basis dimensions at weights zero through six are \((1,3,6,13,27,54,112)\), giving 216 states. Matrix indices are zero-based flattened basis indices. Boundary constants are retained both symbolically and as 160-digit numerical strings. The sparse amplitude vectors already include the factor \(2^{-L}\).

## Continuation

[diagonal.py](three-loop-scan/diagonal.py) evaluates the full hexagon basis on the Euclidean diagonal. Introduce

\[
t=\sqrt{1-4x},\qquad x=\frac{1-t^2}{4},\qquad
y_u=y_v=y_w=\frac{1-t}{1+t}.
\]

The coproduct differential becomes a rational Fuchsian system with poles only at \(t=1,-1,i\sqrt3,-i\sqrt3\), because

\[
\begin{aligned}
d\log x&=\left(\frac1{t-1}+\frac1{t+1}\right)dt,\\
d\log(1-x)&=\left(\frac1{t-i\sqrt3}+\frac1{t+i\sqrt3}\right)dt,\\
d\log y&=\left(\frac1{t-1}-\frac1{t+1}\right)dt.
\end{aligned}
\]

Let \(A\) be the sum of the three ordinary-letter matrices, \(B\) the sum of the complement-letter matrices, and \(C\) the sum of the three parity-letter matrices. The four residue matrices are \(A+C,A-C,B,B\). Each lowers transcendental weight by one, so its seventh power vanishes in the retained system.

The supplied boundary at \((1,1,1)\) corresponds to the regular-singular start \(t=i\sqrt3\). Writing the local series as \(F(z)=\sum c_nz^n\), its recurrence is

\[
(nI-B)c_n=\text{regular-kernel contribution from lower coefficients}.
\]

The inverse is the finite nilpotent series

\[
(nI-B)^{-1}=\frac1n\sum_{k=0}^{6}(B/n)^k.
\]

The numerical compatibility residual \(Bc_0\) is zero in the runs. Taylor continuation proceeds down the imaginary axis to \(t=0\), then along the real axis to the desired point in \(P\). The apparent discriminant crossing at \(x=1/4\) is regular in this parameter. The continuation never crosses a pole of the rational system. Interior points can subsequently serve as starting values for another segment.

The first run used 70 digits and Taylor order 90. The sign-failure confirmation used 110 digits and order 140. At \(x=0.1\), the maximum imaginary residual over all 216 basis functions decreased from approximately \(1.13\times10^{-45}\) to \(1.55\times10^{-71}\). The two-loop amplitude reconstructed by the same system agrees with the GSVV implementation to the expected precision, which checks normalization and branch consistency for this newly introduced evaluation route.

## Mixed derivative

[mixed_jet.py](three-loop-scan/mixed_jet.py) starts from the transported interior values and uses the full three-variable coproduct system. With \(D=s\partial_s+t\partial_t+r\partial_r\),

\[
DG_{W,i}=\sum_{\ell,j}(A_\ell)_{ij}G_{W-1,j}\,D\log\ell.
\]

Positive-degree coefficients are obtained by dividing by their total degree. This recurrence is triangular in weight, and therefore determines the Taylor jets without finite differences. The actual independent letters \(u,v,w,1-u,1-v,1-w,y_u,y_v,y_w\) are used in this step; diagonal directional derivatives are not substituted for independent mixed derivatives. The weight-six amplitude differential is projected before constructing its jet, avoiding unused weight-six functions.

## Kernel diagnostic

For a separate ladder-integral hypothesis, the same interior basis and jets were used to evaluate

\[
K=G[5,49]/\sqrt\Delta
\]

at \((0.1,0.1,0.1)\). The value is approximately 267.934996828848140922147172081382 and \(\partial_u\partial_vK\) is approximately 1302.17512864865713671313324983942. All 286 signed Taylor coefficients through total degree ten are positive. The balanced coefficients \(C_{nn0}[K;0.1]\) for \(n=2,3,4,5\) are approximately 3.08513468251, 1.26813680383, 0.676034794521, and 0.417016413396. This diagnostic supplies finite evidence for that kernel and does not prove its CM property.

## Record

| Artifact | Content |
| --- | --- |
| [diagonal-point.json](three-loop-scan/diagonal-point.json), [mixed-jet.json](three-loop-scan/mixed-jet.json) | Initial 70-digit calculation at \(x=0.1\) |
| [diagonal-confirmation.json](three-loop-scan/diagonal-confirmation.json), [mixed-confirmation.json](three-loop-scan/mixed-confirmation.json) | 110-digit targeted confirmation through degree six |
| [kernel-diagnostic.json](three-loop-scan/kernel-diagnostic.json) | 110-digit degree-ten jets at \(x=0.1\), including the kernel diagnostic |
| [diagonal-near-boundary.json](three-loop-scan/diagonal-near-boundary.json), [mixed-near-boundary.json](three-loop-scan/mixed-near-boundary.json) | Degree-ten full-amplitude jets at \(x=0.24\) |
| [diagonal-origin01.json](three-loop-scan/diagonal-origin01.json), [mixed-origin01.json](three-loop-scan/mixed-origin01.json) | Targeted origin diagnostic at \(x=0.01\) |
| [diagonal-origin001.json](three-loop-scan/diagonal-origin001.json), [mixed-origin001.json](three-loop-scan/mixed-origin001.json) | Targeted origin diagnostic at \(x=0.001\) |

In the JSON schema, `minus_h3` means the signed function \(H_3\) defined above, and `minus_E3` means \(F_3\). The code's internal variable `h3` is the unsigned coefficient \([a^3]\log\mathcal E\).

## Limitation

These calculations are arbitrary-precision numerical evaluations with exact rational differential data, not interval arithmetic. The recorded norm of the last retained transport term and the imaginary residual are useful diagnostics, but neither is a proved truncation-error bound. Replication at increased precision and order supports the sign failure; a rigorous analytic argument or certified enclosure remains necessary to claim a mathematical refutation of the stronger logarithmic proposition. There is no numerical failure of the requested amplitude in the sampled sectors.

## Reproduction

From the repository root, the essential steps are:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop-scan/extract.wl
uv run research/six-point-complete-monotonicity/work/three-loop-scan/diagonal.py \
    --x 0.1 --digits 110 --order 140 --output /tmp/diagonal-confirmation.json
uv run research/six-point-complete-monotonicity/work/three-loop-scan/mixed_jet.py \
    --point /tmp/diagonal-confirmation.json --order 10 --output /tmp/mixed-confirmation.json
```

Change `--x` to `0.24` for the second full-amplitude point. For a targeted origin continuation, pass `--start /tmp/diagonal-confirmation.json --x 0.01` to `diagonal.py`, then pass that new output to `mixed_jet.py --order 6`. Continue from the saved \(x=0.01\) point to \(x=0.001\) in the same manner. Numerical elapsed-time records and late digits beyond the transport accuracy naturally depend on the run. The Python scripts declare their `mpmath` dependency for `uv run`.
