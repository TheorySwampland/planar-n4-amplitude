# Two loop physical connection

The two-loop scalar modules can be obtained independently from integrated formulas published before antipodal duality was proposed. The resulting fourteen-dimensional symbol modules admit the constant dual pairing described in [connection-route.md](connection-route.md). An alternative infrared subtraction instead gives a nineteen-dimensional form-factor symbol module and fails this necessary dimension test. This calculation makes the proposed connection criterion concrete at two loops; it does not lift the pairing to integrands or supply an all-loop mechanism.

## Independent input

| Observable | Input | Use |
| --- | --- | --- |
| Six-point MHV amplitude | [Bern et al., arXiv:0803.1465v2](https://arxiv.org/html/0803.1465v2), §III.2, equations (40)–(44), and Figure 3 | Independent integral representation, including numerator and regulator-dependent contributions. Its equation (2) fixes the historical coupling convention. |
| Six-point remainder | [Goncharov, Spradlin, Vergu and Volovich, arXiv:1006.5703v2](https://arxiv.org/html/1006.5703v2), equations (2)–(6) | Compact integrated formula used by the calculation. |
| Three-point stress-tensor form factor | [Brandhuber, Travaglini and Yang, arXiv:1201.4170v2](https://arxiv.org/html/1201.4170v2), §3 and §4.5 | Independent generalized-unitarity integral construction and integrated remainder. |
| Amplitude subtraction | [Caron-Huot et al., arXiv:1903.10890v2](https://arxiv.org/html/1903.10890v2), §2.2, equations (2.19)–(2.21) | BDS-like finite one-loop term and exponentiation. |
| Form-factor subtraction | [Dixon, McLeod and Wilhelm, arXiv:2012.12286v2](https://arxiv.org/html/2012.12286v2), equations (42)–(43) | The finite normalization used by the specified problem. The earlier \(E\) normalization in its §2.2 is different. |

The program uses the integrated formulas and elementary symbol rules, not the two-loop symbols in the antipodal-duality letter. Its symbols describe independently specified finite scalar functions. A connection reconstructed in this way is still a connection for their integrated symbol quotient, not an intersection pairing calculated from the original loop integrands.

## Restriction and subtraction

Write \(a_i=(a,b,c)\), \(d_i=(d,e,f)\), and \(u_i=(u,v,w)\). On the open simplex, direct substitution in the GSVV variables gives

\[
x_i^+=x_i^-=-d_i,\qquad
1-\frac1{\hat u_i}=-a_i,\qquad J=0.
\]

Indeed, with \(p=uvw\) and \(D=(1-u)(1-v)(1-w)\), one has \(\sum_i\hat u_i-1=-2p/D<0\), and \(x^\pm=-D/p\). The arguments \(-d_i\) are negative, so the two branches coincide without crossing a polylogarithm cut in this simplex. Thus the restriction is regular for these explicit two-loop formulas.

The historical amplitude expansion parameter is \(\lambda/(8\pi^2)=2g^2\), so the GSVV two-loop remainder is multiplied by four. At maximal-symbol level the finite coefficients are

\[
A_2=4R_{\mathrm{GSVV}}+\frac12Q_A^2,
\qquad Q_A=\sum_i\operatorname{Li}_2(-a_i),
\]

\[
F_2=R_{\mathrm{BTY}}+\frac12Q_F^2,
\qquad Q_F=2\sum_i\operatorname{Li}_2(-d_i).
\]

These equations omit only terms invisible to the length-four symbol. On each side the displayed square cancels the dilogarithm-square term in the respective remainder. This cancellation is necessary for the small module: it depends on the kinematic subtraction, not merely on cosmic constants.

The amplitude simplification can also be derived directly. Put \(x=-d\) and \(t=\log d\). Polylogarithm inversion modulo positive-weight constants gives

\[
L_4(x,x)=2\left[\operatorname{Li}_4(x)-t\operatorname{Li}_3(x)+\frac{t^2}{2}\operatorname{Li}_2(x)-\frac{t^3}{6}\operatorname{Li}_1(x)\right]
\]

at maximal-symbol level. Hence

\[
\mathcal S_4(L_4(x,x))=2x\otimes x\otimes x\otimes(1-x).
\]

For the form factor, the remaining logarithm polynomial reduces using \(\log a_i=2\log u_i-\log(uvw)\). Combining these reductions produces

\[
\mathcal S_4(A_2)=\sum_{i\ne j}\left(4d_i\otimes d_i\otimes d_i\otimes a_j+2d_i\otimes a_j\otimes a_j\otimes a_j\right),
\]

\[
\mathcal S_4(F_2)=\sum_{i\ne j}\left(2a_i\otimes a_i\otimes a_i\otimes d_j+4a_i\otimes d_j\otimes d_j\otimes d_j\right).
\]

The script performs these reductions by shuffling products in the unreduced functional expressions, so the twelve-word expressions are outputs rather than inputs.

## Extracted module and pairing

[physical-connection.py](physical-connection.py) repeatedly removes the final letter from each scalar symbol, selects independent residual symbols by exact rational elimination, and records the constant residue matrices in

\[
dY_A=\sum_iM_iY_A\,d\log\ell_i,
\qquad dY_F=\sum_iN_iY_F\,d\log\ell_i.
\]

Both state lists are ordered by weight. The weight-zero state is \(1\), and the last state is the specified two-loop scalar. The algorithm builds the two modules separately and then solves for \(C\) from their reachable states. It checks all six equations and both boundary conditions:

\[
M_i^TC+CN_i=0,\qquad Ce_0=e_{13},\qquad e_0^TC=e_{13}^T.
\]

| Scalar | Dimension by weight \(0,1,2,3,4\) | Total dimension |
| --- | --- | --- |
| Restricted BDS-like amplitude | \((1,3,6,3,1)\) | 14 |
| Specified BDS-like form factor | \((1,3,6,3,1)\) | 14 |
| Earlier minimal infrared-subtracted form factor | \((1,3,9,5,1)\) | 19 |

The six matrix identities and endpoint exchanges hold exactly, and the chosen basis gives \(\det C=-32768\ne0\). Sparse matrices and the pairing are saved in [physical-connection.json](physical-connection.json). The determinant depends on basis normalization and has no proposed physical significance.

```sh
uv run research/antipodal-amplitude-duality/work/physical-connection.py
```

The third row is a deliberate change of normalization, not a counterexample to the problem. It is obtained by replacing \(Q_F\) by

\[
Q_F+\sum_i\log^2u_i-\sum_i\log u_i\log u_{i+1}
\]

before squaring. Its weight-two dimension here is nine because this calculation retains symbols only; a separate \(\zeta_2\) state would add no symbol. An invertible graded dual pairing with the fourteen-state amplitude module is impossible for this nineteen-state scalar module. The example therefore detects a physically consequential subtraction mismatch that alphabet and transpose considerations alone would miss.

## Integrand test

BTY §3 explains why double two-particle cuts alone leave numerator terms proportional to cut propagators undetermined; their three-particle cuts fix these contact terms and additional integral contributions. Their §4.6 also notes that the form factor contains nonplanar integral topologies absent from the planar amplitude representation. Thus the computed scalar pairing should not be promoted to a graph-by-graph affine map.

A practical test of a proposed lift of \(C\) is available without evaluating a new two-loop integral. Let \(I_F^{\mathrm{cand}}\) be the proposed form-factor integrand produced from dual amplitude data. On the three-particle cut separating external legs \(1,2\) from leg \(3\) and the operator, compare its residue with the tree sewing

\[
\frac{1}{F_3^{(0)}}\int\!\prod_{r=1}^3d^4\eta_{\ell_r}\,
\left[
F_4^{\mathrm{MHV},(0)}(-\ell_1,-\ell_2,-\ell_3,3)
A_5^{\mathrm{NMHV},(0)}(1,2,\ell_3,\ell_2,\ell_1)
\right.
\]
\[
\left.
{}+F_4^{\mathrm{NMHV},(0)}(-\ell_1,-\ell_2,-\ell_3,3)
A_5^{\mathrm{MHV},(0)}(1,2,\ell_3,\ell_2,\ell_1)
\right].
\]

Subtract the known lower-loop product contribution if the candidate represents the BDS-like coefficient rather than the unnormalized two-loop ratio. Evaluate the difference as a rational function of on-shell spinors, retaining the oriented residue convention. A nonzero result rejects the proposed lift: it detects numerator or cut-contour mismatch even when maximal or double two-particle cuts agree. A zero result on this one cut is necessary for this integrand-lift mechanism, not sufficient for all cuts or for the all-loop conjecture. An integrated scalar identity need not admit such a pointwise lift, so failure would reject the mechanism rather than the target identity.

No candidate map from the amplitude's dual loop forms to the physical form-factor loop forms has yet been found. This prevents performing the last comparison now. The small module and explicit \(C\) give a definite target for that construction and show precisely how little of the full integral family must survive at symbol level.
