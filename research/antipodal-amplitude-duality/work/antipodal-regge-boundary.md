# Antipodal Regge boundary

The first collinear power of the form factor selects a specific amplitude boundary cut, rather than the amplitude's scalar first collinear coefficient. At maximal iterated length, the conditional antipodal relation reduces to

\[
\boxed{\mathcal S_{2L-1}(F_1^{(L)})
=-\frac{\operatorname{rev}\Phi D_{\widehat v}^{(L)}}{u(1-u)}.}
\tag{1}
\]

Here \(F_1^{(L)}\) is the coefficient of \(v\) in the three-point remainder, \(D_{\widehat v}^{(L)}\) is the first-entry tail of the regularly restricted amplitude remainder, and \(\Phi\) takes its leading collinear symbol while retaining \(\log v\). The kinematics of this cut are the real multi-Regge line. The two-loop formula follows exactly from independently constructed amplitude and form-factor data.

Equation (1) is a necessary boundary consequence of the proposed full duality under the representation and leading-limit hypotheses below. It is not an independent all-loop proof. Identifying the algebraic first-entry tail with a particular physical Mandelstam discontinuity requires its own continuation and order-of-limits prescription.

## Boundary first entry

Write the restricted amplitude symbol at weight \(n\) as

\[
A=[\widehat u]\otimes D_{\widehat u}
+[\widehat v]\otimes D_{\widehat v}
+[\widehat w]\otimes D_{\widehat w}.
\tag{2}
\]

All letters and tails in (2) have already been pulled back to the simplex. Assume the leading Euclidean remainder symbol vanishes on the collinear boundary: \(\Phi A=0\). This holds for the two-loop data used here; an all-loop application must supply the corresponding physical soft/collinear factorization and existence of the symbols.

Set \(b=1-u\), \(L=[v]\), and \(D=[b/u]\). The exact map gives, as \(v\to0\),

\[
\widehat u=\frac bu\,v+O(v^2),\qquad
\widehat w=\frac ub\,v+O(v^2),\qquad
1-\widehat v=\frac{v}{b(u+v)}.
\]

Thus

\[
\Phi[\widehat u]=L+D,\qquad
\Phi[\widehat v]=0,\qquad
\Phi[\widehat w]=L-D.
\tag{3}
\]

The boundary logarithmic letters \(L,D\) are independent over \(\mathbb Q\). Equations (2)–(3) and \(\Phi A=0\) therefore imply

\[
\Phi D_{\widehat u}=\Phi D_{\widehat w}=0.
\tag{4}
\]

They impose no condition on \(\Phi D_{\widehat v}\), because its first letter becomes one and hence has zero logarithmic class. Nontrivial cut data can survive even though the leading Euclidean scalar symbol is zero.

## First-power operation

For a pure weight-\(n\) six-letter function with a regular-singular expansion \(F=F_0+vF_1+\cdots\), the [highest-length jet formula](physical-collinear-jet.md) is

\[
\mathcal S_{n-1}(F_1)=
-\frac{\Phi F^w}{b}-\Phi F^{1-v}+\frac{\Phi F^{1-w}}u,
\tag{5}
\]

where the superscripts denote final-entry tails. This formula keeps rational prefactors outside the tensors and retains boundary logarithms. Positive-weight constants cannot change its maximal-length conclusion.

If \(\mathcal S_n(F)=\operatorname{rev} A\), each tail in (5) is the reversal of the corresponding primitive first-entry coefficient of \(A\). From the specified cross-ratio map, those coefficients are

\[
A_w=D_{\widehat u}+D_{\widehat v},\quad
A_{1-v}=-D_{\widehat u}-D_{\widehat w},\quad
A_{1-w}=-D_{\widehat u}-D_{\widehat v}.
\]

Substitute these into (5), commute the letterwise leading map with reversal, and use (4). The result is (1), with \(n=2L\). This derivation does not apply reversal to an already truncated scalar power coefficient; it acts on the full symbol's first-entry data before the boundary projection. It therefore avoids the obstruction demonstrated in [antipode-collinear-jet.md](antipode-collinear-jet.md).

The boundary implication can also be stated without assuming that every internal slot uses the six-letter alphabet. The physical first entries in (2), after reversal, force the form-factor final entries to lie in \(d,e,f\). At fixed \(u\), their differential is \(G_e[-dv/(1-v)-dv/v]+G_f[dv/(u+v)+dv/(b-v)]\), giving the highest first-power tensor \(-\Phi G_e+\Phi G_f/(ub)\). The antipodal tail relations and (4) again give (1). This version requires a well-defined leading map on the internal MPL letters and the usual regular-singular weight drop for positive powers. Neither those representation hypotheses nor physical first-entry completeness are derived here from an arbitrary-loop QFT computation.

## Regge geometry and prescription

The reduced ratios have the exact boundary values

\[
\frac{\widehat u}{1-\widehat v}\longrightarrow b^2,
\qquad
\frac{\widehat w}{1-\widehat v}\longrightarrow u^2.
\tag{6}
\]

With \(z=b/u>0\), these are \(z^2/(1+z)^2\) and \(1/(1+z)^2\). In the usual multi-Regge ordering \((u_1,u_2,u_3)=(\widehat v,\widehat w,\widehat u)\), this is the real line \(z=\bar z\) of the complex transverse Regge coordinate. The energy logarithm is

\[
Y=\log(1-\widehat v)\longrightarrow\log v-\log u-\log b.
\tag{7}
\]

For a clockwise winding of \(\widehat v\) around zero, the highest-length discontinuity would be \(-2\pi i D_{\widehat v}\) when the standard first-entry rule applies. A physical use of (1) must ensure that this ambient continuation, the discriminant restriction, and the boundary limit produce the same tail as (2). That interchange has not been proved in general here. The first-entry algebra and kinematic limits (3), (6), and (7) do not by themselves establish it.

The independently normalized two-loop BFKL formula on this line, documented in [bfkl-real-line-kernel.md](bfkl-real-line-kernel.md), supplies a finite-order physical match with the sign and factor in this convention. An all-order BFKL spectral construction is a better candidate source for (1) than the Euclidean one-gluon residue, because it keeps precisely the discontinuity data that the scalar boundary value loses.

## Independent two-loop cut

[antipodal-regge-boundary.py](antipodal-regge-boundary.py) reconstructs the amplitude remainder from its previously stored independent integrated-formula module and extracts its three \(\widehat u,\widehat v,\widehat w\) first-entry tensors. It checks that these reconstruct the full amplitude symbol before applying \(\Phi\). The two small-channel boundary tails vanish exactly. The large-channel tail has eight words and is represented at length three by

\[
\begin{aligned}
\Phi D_{\widehat v}^{(2)}\ \widehat{=}\;&
8\big[-\operatorname{Li}_3(u)-\operatorname{Li}_3(b)
+\log u\operatorname{Li}_2(u)+\log b\operatorname{Li}_2(b)\big]\\
&-4\log u\log b\,Y.
\end{aligned}
\tag{8}
\]

The hat denotes maximal-symbol equality; this extraction alone does not fix positive-weight constants. The independent physical BFKL expression adds \(8\zeta_3\) to this cut representative in the stated clockwise convention.

Reversing the eight-word tensor in (8) and multiplying by \(-1/(ub)\) gives exactly the independently calculated form-factor jet symbol,

\[
\mathcal S_3\left[
\frac{8\operatorname{Li}_3(u)+8\operatorname{Li}_3(b)
+4\log u\log b\log v}{ub}\right].
\tag{9}
\]

This is a source-to-boundary-cut test on independent data, rather than a comparison of two last-entry alphabets or a reconstruction of the full two-loop pairing. The amplitude's ordinary first-power coefficient has no length-three symbol, while its boundary discontinuity contains exactly the data in (9).

The exact symbols, normalization, and zero tests are retained in [antipodal-regge-boundary.json](antipodal-regge-boundary.json).

```sh
uv run research/antipodal-amplitude-duality/work/antipodal-regge-boundary.py
```

## Three-loop leading logarithm

The primary BFKL moment gives an independent three-loop check without importing a full three-loop amplitude symbol. Put

\[
\mathcal H=\operatorname{Li}_3(u)+\operatorname{Li}_3(b)
-\log u\operatorname{Li}_2(u)-\log b\operatorname{Li}_2(b)-\zeta_3.
\]

In the [BFKL convention](bfkl-real-line-kernel.md),

\[
\mathcal I[E^2]=2[\mathcal H+\log u\log b(\log u+\log b)],
\qquad D_{\widehat v}^{(3)}\big|_{Y^2}=-Y^2\mathcal I[E^2].
\tag{10}
\]

Since \(Y=\log v-\log u-\log b\), equation (1) predicts the maximal length-three symbol of the ordinary \((\log v)^2\) first-power coefficient to be \(\operatorname{rev}\mathcal S_3\mathcal I[E^2]/(ub)\).

[antipodal-regge-leading-log.py](antipodal-regge-leading-log.py) extracts this coefficient from the independent pre-duality three-loop form-factor symbol. Its highest-length first-power tensor has 130 words; no third power of \(\log v\) survives. The ordinary squared-log coefficient has exactly the predicted six words. A representative is

\[
\boxed{\frac{2\operatorname{Li}_3(u)+2\operatorname{Li}_3(b)
+3\log u\log b(\log u+\log b)}{ub}.}
\tag{11}
\]

All coefficients match exactly. The trailing two-log coproduct is divided by \(2!\), so (11) uses ordinary powers, not exponential-series coefficients. Positive-weight constants and the shorter-length part of that coefficient are outside this check.

```sh
uv run research/antipodal-amplitude-duality/work/antipodal-regge-leading-log.py
```

The result is retained in [antipodal-regge-leading-log.json](antipodal-regge-leading-log.json). At general loop order, define the ordinary leading-log coefficient \(c_L(u)=[(\log v)^{L-1}]F_1^{(L)}(u,\log v)\). The BFKL leading-log representation supplies the normalized target

\[
\mathcal S_L(c_L)
=\frac{2^{L-2}}{(L-1)!\,ub}
\operatorname{rev}\mathcal S_L\mathcal I[E^{L-1}],\qquad L\ge2,
\tag{12}
\]

The [Born OPE evolution](ope-leading-log-closure.md) proves MPL closure for the physical coefficients in this sector at every order. The subsequent [leading-log sewing theorem](leading-log-sewing.md) establishes (12) directly for every \(L\ge2\), through the word Hamiltonian, bilocal primitive, and physical pinch correction. It uses the independent Born and BFKL representations; the finite matches above are benchmarks rather than an extrapolation argument.

The leading-log boundary relation is thus established within those representations. The later [conditional all-log sewing theorem](first-power-sewing.md) extends the moment comparison to every logarithmic degree at first power, including the endpoint and contour prescription. Its terminal assumptions, higher collinear powers, and general channel-cut/discriminant transport remain substantive. The complete MPL representation and full two-variable coefficient identity required by the original proposition are still open.
