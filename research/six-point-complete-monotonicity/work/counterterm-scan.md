# Full triple-derivative jet

## Result

For

\[
F(u,v,w)=\partial_u\partial_v\partial_w\mathcal E^{(3)}(u,v,w),
\]

all 35 signed Taylor coefficients through additional total derivative order four are positive at each of the three existing points \((0.1,0.1,0.1)\), \((0.24,0.24,0.24)\), and \((0.8,0.1,0.005)\). The complete 105-coefficient extraction is [full-derivative.json](counterterm-scan/full-derivative.json).

The diagonal results are re-expressions of already stored three-loop jets. The substantive new target-sector test consists of **15 asymmetric full-support derivatives of total amplitude derivative order seven**. These correspond exactly to multiindices \(\alpha+(1,1,1)\), where \(|\alpha|=4\). Every one has the required sign. No new kinematic point or function transport was computed.

The values of \(F\) are approximately:

| Point | \(F\) |
| --- | --- |
| \((0.1,0.1,0.1)\) | 5917.90491359266214842979012965 |
| \((0.24,0.24,0.24)\) | 326.024879573636875522610792483 |
| \((0.8,0.1,0.005)\) | 30661.9237918664992849809905512 |

## Exact coefficient shift

Let \((u_0,v_0,w_0)\) denote the expansion point, and let the stored signed amplitude jet be

\[
b_{ijk}=[s^it^jr^k]\bigl[-\mathcal E^{(3)}\bigr]
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr).
\]

Then the signed-CM jet of \(F\) is obtained by the exact normalization formula

\[
\boxed{
[s^it^jr^k]F\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr)
=\frac{(i+1)(j+1)(k+1)}{u_0v_0w_0}\,b_{i+1,j+1,k+1}.
}
\]

The factors arise from the three factorial ratios and coordinate scales. The minus sign from three differentiations of the negative-displacement variables cancels the minus sign in the stored amplitude jet. In particular, for the asymmetric point, the normalization uses \(u_0v_0w_0=0.0004\), not a diagonal power inferred from one coordinate.

## Scope of the extension

The existing asymmetric amplitude jet stopped at total degree six. Its saved interior basis was reused by the unchanged [asymmetric mixed-jet evaluator](asymmetric-scan/mixed_jet.py) to produce [asymmetric-e3-order7.json](counterterm-scan/asymmetric-e3-order7.json). The degree-seven recurrence took less than one second and emitted 120 amplitude coefficients in total. All were positive, but the target-directed increment used here is the 15 full-support coefficients at total degree seven. The preceding 20 full-support coefficients were already available; together they yield the 35 coefficients of \(F\) through additional degree four.

The two diagonal inputs are [kernel-diagnostic.json](three-loop-scan/kernel-diagnostic.json) and [mixed-near-boundary.json](three-loop-scan/mixed-near-boundary.json), whose stored degrees already exceed what this extraction requires. [shift_full_derivative.py](counterterm-scan/shift_full_derivative.py) performs the index shift and records the precise source file for each point.

The proposed search for a counterexample to complete monotonicity of the lower-weight counterterm \(C\) was superseded by the concurrent analytic \(C\)-CM result on the simplex. Accordingly, no numerical \(C\) or \(F+C=\partial_{uvw}\mathcal L\) scan was run. The [counterterm identity](three-loop-cancellation.md) remains the analytic context for this actual-amplitude derivative test.

## Limitation

The saved basis values and jets are arbitrary-precision numerical data without certified transport or rounding enclosures. The asymmetric degree-seven jet has maximum imaginary residual approximately \(1.68\times10^{-66}\). The index shift itself is an exact mathematical identity; applying it to numerical coefficients does not turn their signs into a proof. No counterexample to the requested amplitude signs was found in the newly tested sector.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/asymmetric-scan/mixed_jet.py \
    --order 7 \
    --output research/six-point-complete-monotonicity/work/counterterm-scan/asymmetric-e3-order7.json
uv run research/six-point-complete-monotonicity/work/counterterm-scan/shift_full_derivative.py
```

This reuses existing basis values and performs no additional transport or point scan.
