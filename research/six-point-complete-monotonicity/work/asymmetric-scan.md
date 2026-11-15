# Asymmetric three-loop derivative exploration

## Result

At the asymmetric point \((u,v,w)=(0.8,0.1,0.005)\), all 84 signed Taylor coefficients of the actual three-loop amplitude through total derivative order six are strictly positive. These comprise one value, 18 pure derivatives, 45 derivatives involving exactly two variables, and 20 involving all three variables. No zero or negative coefficient was observed. The complete output is [mixed-jet.json](asymmetric-scan/mixed-jet.json).

The point belongs to \(P\): its coordinate sum is 0.905 and its discriminant is 0.007425. The physical amplitude value is

\[
\mathcal E^{(3)}(0.8,0.1,0.005)
=-397.63497217020932513038905714419800493804580925\ldots.
\]

Writing \((u_0,v_0,w_0)=(0.8,0.1,0.005)\), the stored coefficients are

\[
\begin{aligned}
C_{ijk}
&=[s^it^jr^k]\bigl[-\mathcal E^{(3)}\bigr]
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr)\\
&=\frac{(-1)^{3+i+j+k}u_0^iv_0^jw_0^k}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^k
\mathcal E^{(3)}(u_0,v_0,w_0).
\end{aligned}
\]

For example,

\[
C_{111}=12.2647695167465997139923962204611692063952508,
\qquad
C_{222}=1.3851232625871166809545432857910605325428045.
\]

The latter is the minimum among the 84 coefficients. This targeted check extends the previous diagonal tests to unequal cross ratios; it finds no counterexample to the requested amplitude signs.

## Source and path

The calculation uses the same exact non-cosmic coproduct source and task normalization \(\mathcal E^{(3)}=\mathtt{euvw[3]}/8\) as the [three-loop evaluator](three-loop-scan.md). Its starting values are the existing [110-digit diagonal record](three-loop-scan/diagonal-confirmation.json) at \((0.1,0.1,0.1)\). No completed three-, four-, or five-loop file is modified.

[transport.py](asymmetric-scan/transport.py) projects the weight-six block directly to the physical three-loop amplitude. The resulting [system.json](asymmetric-scan/system.json) has dimensions \((1,3,6,13,27,54,1)\), or 105 states. The final state, flattened index 104, is \(\mathcal E^{(3)}\), rather than the original \(G[6,1]\); lower-weight indices preserve their ordering.

The coordinate path is

\[
(0.1,0.1,0.1)\longrightarrow(0.1,0.1,0.005)
\longrightarrow(0.8,0.1,0.005).
\]

The first leg decreases \(w\), so it stays in the downward-closed domain \(P\). Every point of the second leg is coordinatewise below its endpoint, which also belongs to \(P\). Thus the whole path stays inside the corrected domain and uses the positive real square root of \(\Delta\).

## Coordinate differential

For a segment varying \(u\), the only nonzero logarithmic-letter derivatives are

\[
\begin{aligned}
\partial_u\log u&=1/u,&
\partial_u\log(1-u)&=-1/(1-u),\\
\partial_u\log y_u&=\frac{1-u-v-w}{u\sqrt\Delta},\\
\partial_u\log y_v&=\frac{1-u-v+w}{(1-u)\sqrt\Delta},&
\partial_u\log y_w&=\frac{1-u+v-w}{(1-u)\sqrt\Delta}.
\end{aligned}
\]

Permutation gives the corresponding \(v\)- and \(w\)-segment kernels. These formulas follow by differentiating the usual \(y\)-letter definitions; the code transports the complete basis, not a diagonal restriction.

With the other two coordinates fixed at \(b,c\), the two roots of the discriminant in the varying coordinate \(x\) are

\[
x_\pm=1-b-c+2bc\pm2\sqrt{bc(1-b)(1-c)}.
\]

The code takes each step at most 0.3 times the distance to the nearest of \(0,1,x_-,x_+\). This avoids every finite singularity of the coordinate differential kernels. Each local Taylor series is constructed in the ordinary displacement \(h=x-x_0\), using the exact sparse coproduct matrices and the triangular weight structure:

\[
nF_{W,i;n}
=\sum_{\ell,j}(A_\ell)_{ij}
\sum_{m=0}^{n-1}k_{\ell;m}F_{W-1,j;n-1-m}.
\]

The integration constant at each weight comes from the preceding endpoint. This uses formal series arithmetic, not finite-difference differentiation.

## Independent-variable jet

After continuation, [mixed_jet.py](asymmetric-scan/mixed_jet.py) uses the full three-variable letter system to construct independent jets around the endpoint. Each variable has its own center and scale: \(u=u_0(1-s)\), \(v=v_0(1-t)\), \(w=w_0(1-r)\). The code does not infer mixed derivatives from derivatives along the coordinate path.

## Accuracy and limitation

The [transport record](asymmetric-scan/point.json) uses 90 decimal digits and local Taylor order 100. The path required 21 segments and about 54 seconds; the degree-six endpoint jets required less than one second. Every recorded segment endpoint lies in \(P\). The largest retained-term norm is approximately \(1.34\times10^{-51}\).

As a focused check of this new coordinate-continuation implementation, the simultaneously reconstructed two-loop endpoint value was compared with the direct GSVV formula. Their difference is approximately \(2.34\times10^{-52}\), supporting the differential kernels, branch, and normalization. The largest imaginary part in the final basis is approximately \(1.31\times10^{-72}\); the largest among the three-loop jet coefficients is approximately \(1.43\times10^{-67}\).

These are arbitrary-precision numerical results. The last retained term, small imaginary residual, and two-loop agreement do not constitute rigorous error enclosures for the three-loop coefficients. Printed digits are numerical output rather than a certified accuracy statement. The finite positive sample supplies evidence at this point only, not a general CM proof.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/asymmetric-scan/transport.py \
    --digits 90 --order 100 --fraction 0.3
uv run research/six-point-complete-monotonicity/work/asymmetric-scan/mixed_jet.py --order 6
```

The default starting record is `three-loop-scan/diagonal-confirmation.json`. The scripts declare `mpmath` for `uv run` and reuse the existing Taylor algebra and sparse-system loader without changing those files.
