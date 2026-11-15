# Three-loop mixed derivative

Research date: 2026-11-15. The original amplitude conjecture remains unresolved. Two concrete results are established in this note, subject to independent review:

* The stronger claim that \(h_3=-[a^3]\log\mathcal E\) is completely monotone is false. An exact origin expansion gives an asymptotic counterexample already for the multiindex \((1,1,1)\).
* The actual amplitude derivative \(\partial_u\partial_v\partial_w\mathcal E^{(3)}\) has a finite exact reduction to normalized odd ladder functions and lower-weight functions. One natural separation of that reduction has a strictly negative contribution on the entire positive diagonal, so a termwise-positive proof requires a different grouping or a quantitative domination inequality.

## Logarithm obstruction

The normalization is fixed throughout:

\[
\log\mathcal E=R_6-\frac{\gamma_K}{8}Y,
\qquad
Y=f(u)+f(v)+f(w),
\qquad
h_3=-[a^3]\log\mathcal E.
\]

Every derivative involving all three variables annihilates \(Y\). Thus the mixed derivatives of \(h_3\) are exactly those of \(-R_6^{(3)}\); changing to the logarithm here is only an auxiliary research route, not a change to the task's amplitude proposition.

### Exact boundary input

[Dixon–von Hippel–McLeod–Trnka, arXiv:1611.08325v2, section 6.1](https://arxiv.org/html/1611.08325v2) gives

\[
R_6(u,v\to0,w\to0;a)
=\sum_{L\ge2}(-a)^L\sum_{n,k=0}^{L-1}
r_{n,k}^{(L)}(u)\log^n(1/v)\log^k(1/w),
\]

up to terms with positive powers of \(v\) or \(w\), and \(r_{n,k}^{(L)}=0\) unless \(n+k\le L\). The unchanged local [author source](higher-loop/1611.08325v2/Positivity.tex) labels this expansion `R6u00expansion`. At three loops the only coefficients involving positive powers of both displayed logarithms are

\[
r_{2,1}^{(3)}=r_{1,2}^{(3)}
=\frac1{16}(H_{001}-H_{011}),
\]

\[
r_{1,1}^{(3)}
=\frac14(3H_{0001}-2H_{0011}+H_{1001}-H_{1011}+2\zeta_2H_{01}),
\]

where every HPL has argument \(1-u\). Because the expansion uses \((-a)^L\), these displayed coefficients enter \(h_3\) with a plus sign. All logarithms below are \(t_u=\log(1/u)\), and similarly for \(v,w\).

### First power of a cross ratio

The elementary expansions

\[
H_{001}(1-u)=\zeta_3-\zeta_2u+O(u^2(1+t_u)),
\]

\[
H_{011}(1-u)=\zeta_3-\frac u2(t_u^2+2t_u+2)
+O(u^2(1+t_u)^2)
\]

follow from \(H_{001}=\operatorname{Li}_3\) and

\[
H_{011}(1-u)=\zeta_3-\frac12\int_0^u\frac{\log^2s}{1-s}\,ds.
\]

Here \(H_{011}(1)=\zeta_3\) follows directly by expanding \((1-s)^{-1}\) and integrating \(\log^2s\) termwise. Hence

\[
r_{2,1}^{(3)}(u)
=\frac u{16}\left(\frac12t_u^2+t_u+1-\zeta_2\right)
+O(u^2(1+t_u)^2).
\]

Differentiating the exact HPL formula for the other coefficient, with \(z=1-u\), gives

\[
4\frac{d}{dz}r_{1,1}^{(3)}(1-z)
=\frac{3H_{001}(z)-2H_{011}(z)+2\zeta_2H_1(z)}z
+\frac{H_{001}(z)-H_{011}(z)}{1-z}.
\]

The derivative is integrable as \(u\to0\), so \(r_{1,1}^{(3)}(0)\) is finite. Integrating the preceding expansions yields

\[
r_{1,1}^{(3)}(u)
=r_{1,1}^{(3)}(0)
-\frac u4\left[\frac12t_u^2+(2+2\zeta_2)t_u+3+\zeta_2+\zeta_3\right]
+O(u^2(1+t_u)^2).
\]

Let \(p_{21}(u)\) and \(p_{11}(u)\) denote the displayed terms linear in \(u\), including their logarithms. The total-degree-one terms that can survive differentiation in all three variables are therefore

\[
T_1=\sum_{\mathrm{cyc}}
\left[p_{21}(u)(t_v^2t_w+t_vt_w^2)+p_{11}(u)t_vt_w\right].
\]

Terms depending on fewer than three variables are irrelevant to the derivative sector considered here. Degree-zero terms that involve both \(t_v\) and \(t_w\) have constant coefficient \(r_{1,1}^{(3)}(0)\) and are killed by differentiation in \(u\). Thus no degree-zero contribution survives a full-support derivative.

### Differentiated remainder

The first-power calculation does not rely on differentiating an uncontrolled pointwise error. At the origin \(\Delta(0,0,0)=1\), so choose the holomorphic square root with value 1. With

\[
z_\pm=\frac{-1+u+v+w\pm\sqrt\Delta}{2},
\qquad z_+z_-=uvw,\qquad z_-(0)=-1,
\]

the hexagon letter has the form

\[
y_u=\frac{u-z_+}{u-z_-}
=u\,\frac{1-vw/z_-}{u-z_-}.
\]

The factor multiplying \(u\) is holomorphic and nonzero in a sufficiently small complex polydisk. Cyclic statements hold, and \(1-u,1-v,1-w\) are also holomorphic units there. Consequently every alphabet differential is a coordinate logarithmic differential \(du/u,dv/v,dw/w\), or a holomorphic one-form, or a sum of these.

The established finite-weight hexagon representation, including products needed for the logarithm, therefore gives a flat unipotent logarithmic differential system with only the normal-crossing divisors \(uvw=0\). Ordered by weight, its residues are strictly weight-lowering nilpotent matrices; their pairwise commutators vanish by flatness. Equivalently, integration inductively by weight gives a finite polynomial in \(\log u,\log v,\log w\) with holomorphic coefficient functions. Its Taylor expansion has only nonnegative integer powers:

\[
h_3=\sum_{m,n,p\ge0}u^mv^nw^p
P_{mnp}(\log u,\log v,\log w),
\qquad\deg P_{mnp}\le6.
\]

This expansion converges on a smaller punctured polydisk in a fixed logarithm branch. The integration step preserves nonnegative powers: integrating \(u^{m-1}\log^j u\) yields \(u^m\) times a log polynomial for \(m>0\), or one more logarithm for \(m=0\). Holomorphic coefficients and finite weight give the same conclusion in the other coordinates. Cauchy estimates on a smaller polydisk control derivatives of the holomorphic Taylor remainder.

In particular, all total-degree-one terms occur on the three coordinate axes and are determined by the exact double-small limit and its cyclic permutations. Terms of total degree at least two contribute at most

\[
O\!\left(x^{-1}(1+|\log x|)^6\right)
\quad\text{after }\partial_u\partial_v\partial_w,
\]

and

\[
O\!\left(x^{-4}(1+|\log x|)^6\right)
\quad\text{after }\partial_u^2\partial_v^2\partial_w^2,
\]

on \(u=v=w=x\). This establishes the differentiated error bounds required below.

### Wrong derivative sign

Put \(t=-\log x\). Direct differentiation of \(T_1\), reproduced in [origin.wl](three-loop-mixed/origin.wl), gives

\[
\boxed{
\partial_u\partial_v\partial_w h_3(x,x,x)
=\frac3{8x^2}\left[t^3-t^2-(2+6\zeta_2)t-2+2\zeta_2-2\zeta_3\right]
+O\!\left(x^{-1}(1+t)^6\right).
}
\]

Therefore

\[
-\partial_u\partial_v\partial_w h_3(x,x,x)
\sim-\frac{3t^3}{8x^2}<0\qquad(x\to0^+).
\]

This violates the complete-monotonicity inequality for the multiindex \((1,1,1)\). Every sufficiently small diagonal point belongs to \(P\), since \(\Delta(x,x,x)=(1-x)^2(1-4x)>0\) for \(0<x<1/4\).

The same calculation also gives

\[
\boxed{
\partial_u^2\partial_v^2\partial_w^2 h_3(x,x,x)
=\frac3{4x^5}(1+2\zeta_2-t^2)
+O\!\left(x^{-4}(1+t)^6\right)<0
}
\]

for sufficiently small \(x\), contradicting the even-order inequality as well. No explicit numerical cutoff for either statement is asserted; that would require a quantitative remainder bound. The proof supplies an asymptotic family of counterexamples to the auxiliary logarithmic claim.

### Contrast with the actual amplitude

Let \(h_1=-[a]\log\mathcal E\) and \(h_2=[a^2]\log\mathcal E\). The exact fixed-loop leading-power origin polynomials include

\[
h_1=\frac14\sum_i t_i^2+\frac32\zeta_2+\text{power corrections},
\]

\[
h_2=\frac{\zeta_2}{4}\left(\sum_i t_i^2+\sum_{i<j}t_it_j\right)
+\text{constant}+\text{power corrections}.
\]

Since \(-\mathcal E^{(3)}=h_3+h_1h_2+h_1^3/6\), the products supply a larger, positive full-support contribution:

\[
\boxed{
\partial_u\partial_v\partial_w\mathcal E^{(3)}(x,x,x)
=\frac{t(t^2+3\zeta_2)}{8x^3}
+O\!\left(x^{-2}(1+t)^6\right)>0
}
\]

for sufficiently small \(x\). This is the sign required by the original amplitude conjecture. The auxiliary logarithmic failure therefore does not refute that conjecture. All inputs to this comparison are fixed-loop identities; no conjectural all-loop origin formula is used.

## Exact triple derivative reduction

Use the established notation of [three-loop.md](three-loop.md): \(F_i=(\mathcal E^{(3)})^{y_i}\), \(\epsilon=1-u-v-w\), and

\[
H_i=F_i/\sqrt\Delta,
\qquad B_u=\frac{\partial_v\partial_w(\mathcal E^{(3)})^u}{u(1-u)}.
\]

The ordinary first derivative becomes

\[
\partial_u\mathcal E^{(3)}
=\frac{(\mathcal E^{(3)})^u}{u(1-u)}
+\frac\epsilon uH_u+\frac{\epsilon+2w}{1-u}H_v
+\frac{\epsilon+2v}{1-u}H_w.
\]

Thus the complete triple derivative has the exact organization

\[
\boxed{\partial_u\partial_v\partial_w\mathcal E^{(3)}
=B_u+L_uH_u+L_vH_v+L_wH_w,}
\]

\[
L_u=\frac{\epsilon\partial_{vw}-\partial_v-\partial_w}{u},\quad
L_v=\frac{(\epsilon+2w)\partial_{vw}+\partial_v-\partial_w}{1-u},\quad
L_w=\frac{(\epsilon+2v)\partial_{vw}-\partial_v+\partial_w}{1-u}.
\]

There are no explicit discriminant denominators in these operators. Inserting the exact finite ladder map expresses their action using the normalized physical odd ladders \(-\mathcal O^{(2)}_i/\sqrt\Delta\) and the normalized enveloping functions \(-P_i/\sqrt\Delta\).

Let \(L_t=L_u+L_v+L_w\). Then

\[
L_t=\frac{(1+u-v-w)\partial_{vw}-\partial_v-\partial_w}{u},
\]

and the ladder form of the odd contribution is

\[
\frac18\left[
(L_t-\tfrac12L_w)\frac{-O_1}{\sqrt\Delta}
+(L_t-\tfrac12L_u)\frac{-O_2}{\sqrt\Delta}
+(L_t-\tfrac12L_v)\frac{-O_3}{\sqrt\Delta}
+\frac38L_t\sum_i\frac{-P_i}{\sqrt\Delta}
\right].
\]

Conditionally, if those normalized negative kernels were CM, this odd contribution would be nonnegative when \(u\le2/3\). For example \(L_t-L_w/2\) has first-derivative coefficients

\[
\frac{3u-2}{2u(1-u)},\qquad\frac{u-2}{2u(1-u)},
\]

which are nonpositive, and mixed-derivative coefficient

\[
2-\frac v{1-u}+\frac{\epsilon(2-3u)}{2u(1-u)}>1
\]

on the simplex. The other two operators have the analogous signs. For the scalar triple derivative, symmetry permits choosing the smallest coordinate as \(u\), hence \(u<1/3\). This is a conditional statement about this derivative's value, not a proof of all further derivatives.

The [physical kernel theorem](physical-ladder.md) subsequently establishes the remaining kernel hypothesis. The [cancellation continuation](three-loop-cancellation.md) strengthens the operator analysis to all further derivatives on overlapping simplex patches. The full amplitude still includes \(B_u\), whose compensation remains unresolved.

## Negative even contribution

Direct differentiation of the exact coproduct data reduces \(B_u\) to the 13 weight-three functions and the two odd weight-four functions \(G_{4,26},G_{4,27}\). The latter vanish on \(u=v=w=x\): their derivatives along that line vanish by the coproduct formulas and symmetry, and their boundary values at \((1,1,1)\) are zero.

The remaining weight-three functions on the line have

\[
K_3=H_{111}+2\zeta_2H_1,\quad
K_{21}=-H_{101}-H_{111},\quad
K_{111}=H_{001}+H_{011}+H_{101}+H_{111},
\]

where the HPL argument is \(1-x\). After substitution,

\[
\begin{aligned}
16x^3(1-x)^3B_u(x,x,x)={}&
-2(1-2x)(1-x)(H_{001}+H_{011})
-(1-2x)H_{101}\\
&-6(1-x)^2H_{111}
-2(5-10x+6x^2)\zeta_2H_1\\
&-(1-2x)(1-x)\Phi_6(x,x,x).
\end{aligned}
\]

Every displayed term is negative for \(0<x<1/4\). Therefore \(B_u(x,x,x)<0\) throughout the positive diagonal. The full amplitude derivative can still be positive, as its origin asymptotics explicitly show. A successful proof must establish domination of this known negative contribution or regroup it with the ladder terms.

## Computation record

The symbolic derivative calculation uses the exact non-cosmic source already preserved in [three-loop/](three-loop/), with \(\mathcal E^{(3)}=\mathtt{euvw[3]}/8\). It differentiates rational coefficients and coproducts separately, using \(r=\sqrt\Delta\), \(\partial_ir=(\partial_i\Delta)/(2r)\), and \(r^2=\Delta\). The full triple derivative contains six odd weight-five functions, all 27 weight-four functions, and all 13 weight-three functions. This expansion is finite but has artificial discriminant poles; the normalized operator form above is better suited to further sign analysis.

Reproduce the calculations with

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop-mixed/origin.wl
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop-mixed/derive.wl
```

The first script checks the exact differentiation of the first-power origin polynomial and writes [origin.json](three-loop-mixed/origin.json). The second records the exact full derivative and the even contribution. These calculations support the analytic derivations; numerical samples are not used to infer the asymptotic signs.
