# Asymmetric five-loop derivative exploration

## Result

All 84 signed Taylor coefficients through total derivative order six at \((0.8,0.1,0.005)\) are strictly positive. They comprise one value, 18 pure derivatives, 45 derivatives involving exactly two variables, and 20 involving all three variables. No zero or negative coefficient was observed. The complete endpoint jet is [mixed-jet.json](five-loop-asymmetric/mixed-jet.json).

The physical amplitude value is

\[
\mathcal E^{(5)}(0.8,0.1,0.005)
=-14713.22209136191471668795263702829722321923856508\ldots.
\]

For the signed scaled coefficients defined below,

\[
C_{111}=2857.49038713525733897732960710394094795070023,
\qquad
C_{222}=419.054310735852515904638411769154479470820048.
\]

The minimum in the finite set is \(C_{321}\simeq401.911744107312313576963952414\). This asymmetric test finds no counterexample to the actual five-loop amplitude signs.

## Scope

This calculation tests the actual five-loop coefficient at the single asymmetric point \((u,v,w)=(0.8,0.1,0.005)\), using independent-variable Taylor jets through total degree six. The point lies in \(P\): its coordinate sum is 0.905 and its discriminant is 0.007425. The normalization is unchanged,

\[
\mathcal E^{(5)}=\mathtt{euvw[5]}/32.
\]

For \((u_0,v_0,w_0)=(0.8,0.1,0.005)\), the sign-tested coefficients are

\[
\begin{aligned}
C_{ijk}
&=[s^it^jr^k]\bigl[-\mathcal E^{(5)}\bigr]
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr)\\
&=\frac{(-1)^{5+i+j+k}u_0^iv_0^jw_0^k}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^k
\mathcal E^{(5)}(u_0,v_0,w_0).
\end{aligned}
\]

This extends the full-function test beyond the equal-cross-ratio line at the highest loop order in the local source. It evaluates neither a logarithmic coefficient nor a boundary approximation.

## Input and exact reduction

The starting data are the existing [five-loop diagonal basis](five-loop-scan/diagonal-point.json) at \((0.1,0.1,0.1)\) and its [prepared differential system](five-loop-scan/system.json). The genuine \(\zeta(5,3)\) and \(\zeta(7,3)\) boundary constants and repaired scientific-number parser are inherited from that calculation; no MZV is reevaluated or replaced by a Hurwitz value.

[transport.py](five-loop-asymmetric/transport.py) computes the exact dependency closure of the physical five-loop amplitude under **all nine** letter matrices. Using all letters preserves every independent mixed derivative, even though the continuation path varies only two coordinates. This reduces the system from 538 to 470 states and from 99,975 to 49,668 matrix entries. The retained dimensions by weight are

\[
(1,3,6,13,27,54,112,225,22,6,1).
\]

The reduced [system.json](five-loop-asymmetric/system.json) records the map back to original flattened indices. Its final state, index 469, is the physical \(\mathcal E^{(5)}\). The full weight-eight and weight-nine bases are unnecessary for this amplitude and shrink to 22 and six states respectively. Only lower-loop amplitude expressions whose entire support survives the closure are exported; the saved system contains amplitudes one, two, three, and five.

For each weight and letter, the implementation chooses whether to convolve the kernel with the parent functions first or with their row-wise linear combinations first. This is an algebraic reassociation of the same sparse differential equation and reduces the high-weight convolution cost.

## Continuation and derivative

The coordinate path is the same safe path as in [the asymmetric three-loop calculation](asymmetric-scan.md):

\[
(0.1,0.1,0.1)\longrightarrow(0.1,0.1,0.005)
\longrightarrow(0.8,0.1,0.005).
\]

It stays inside the downward-closed domain \(P\). The first leg lowers \(w\); every point of the second leg is coordinatewise below its endpoint in \(P\). The continuation uses the positive real square root of \(\Delta\).

The ordinary coordinate Taylor kernels and their singularities are derived in the [three-loop path note](asymmetric-scan.md). Each step is at most 0.3 times the distance to the nearest of \(0\), \(1\), and the two discriminant roots in the varying coordinate. The implementation writes a recoverable basis checkpoint after each segment and retains the complete final segment record in [point.json](five-loop-asymmetric/point.json).

[mixed_jet.py](five-loop-asymmetric/mixed_jet.py) uses the three independent coordinate centers and the reduced full-letter system to construct the endpoint derivatives. The derivatives are not inferred from directional derivatives along the path.

## Limitation

The [run record](five-loop-asymmetric/point.json) uses 90 decimal digits and local Taylor order 100. The 21 coordinate segments took approximately 281 seconds; the endpoint jet took approximately ten seconds. The maximum retained-term norm over the large high-weight basis was approximately \(5.48\times10^{-45}\). The largest imaginary residual in that basis was approximately \(6.27\times10^{-56}\), and the largest imaginary part among the five-loop jet coefficients was approximately \(5.41\times10^{-55}\).

The retained lower-loop amplitudes reconstruct the previous asymmetric three-loop value. The two-loop value agrees with direct GSVV evaluation within approximately \(2.34\times10^{-52}\). These diagnostics support the continuation and normalization; they are not error bounds for the new five-loop derivatives.

The starting full-function values, coordinate continuation, and endpoint jets are arbitrary-precision numerical data without certified error enclosures. The small retained-term and imaginary-residual diagnostics do not themselves bound the real truncation error. The MZV certificates apply to the isolated boundary constants, not to the later amplitude calculation. A finite positive sample cannot prove complete monotonicity at five loops or at all loops.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/five-loop-asymmetric/transport.py \
    --digits 90 --order 100 --fraction 0.3
uv run research/six-point-complete-monotonicity/work/five-loop-asymmetric/mixed_jet.py --order 6
```

The default input is `five-loop-scan/diagonal-point.json`. The scripts declare `mpmath` for `uv run` and retain all previous scan artifacts unchanged. No additional point or logarithmic scan is part of this task.
