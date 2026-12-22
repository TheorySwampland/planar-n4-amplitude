# Weight-seven odd ladder map

Research date: 2026-11-15. The cyclic odd ladder space at weight seven has dimension nine. Its exact full-function vectors in the supplied \(G[7,n]\) basis are now constructed, together with an explicit complementary representative of the four-loop first odd coproduct. That representative is a bookkeeping choice, not a positive or sign-preferred decomposition. The new derivation has not been independently reviewed.

The primary source is [Caron-Huot, Dixon, von Hippel, McLeod, and Papathanasiou, arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361), retained locally as [omega.tex](../two-loop/source/1806.01361v2/README.md). Its section on the coproduct definition of the \(\Omega\) space gives the recursive indexed basis, its full boundary normalization, and the Catalan combination for physical integrals. Table `OmcycvsH` gives nine cyclic odd functions at weight seven, compared with thirty odd hexagon functions. These are full-function counts; no symbol quotient is taken below.

## Finite construction

The supplied [hexagon coproduct file](../three-loop/hexagon_coproducts_5loops.m) has thirty odd functions at weight seven, namely \(G[7,196],\ldots,G[7,225]\). The three indexed odd functions in the orientation \((u,v;w)\) are

\[
\mathcal O^{(1)}_4,\qquad \mathcal O^{(2)}_2,\qquad \mathcal O^{(3)}_0.
\]

Their weights are \(2L+k+1=7\). The source odd coproduct recurrence is

\[
\begin{aligned}
(\mathcal O^{(L)}_k)^{m_u}&=-\mathcal O^{(L)}_{k-1},&
(\mathcal O^{(L)}_k)^{m_v}&=\mathcal O^{(L)}_{k-1},\\
(\mathcal O^{(L)}_k)^{y_u}&=\Omega^{(L)}_k+\widetilde\Omega^{(L)}_{{\rm e},k}
+c^{(L)}_k\widetilde\kappa_{2L+k},\\
(\mathcal O^{(L)}_k)^{y_v}&=\Omega^{(L)}_k+\widetilde\Omega^{(L)}_{{\rm e},k}
-c^{(L)}_k\kappa_{2L+k},\\
(\mathcal O^{(L)}_k)^{y_w}&=\Omega^{(L)}_k
-c^{(L)}_k(\kappa_{2L+k}-\widetilde\kappa_{2L+k}).
\end{aligned}
\]

All other final entries vanish. Here \(c^{(L)}_k=2^{k-1}\binom{k+L-1}{k}\), with the source exceptions \(c^{(-1)}_1=-1\), \(c^{(0)}_0=1/2\). The script also implements the lower even \(\mathcal W,\Omega,\widetilde\Omega_{\rm e}\) and \(\kappa,\widetilde\kappa\) recurrences, so the right sides are constructed in the same full-function basis rather than supplied symbol representatives.

At each weight from one through seven, [ladder-map.wl](ladder-map.wl) solves the rational linear system consisting of all nine first coproducts and the value at \((1,1,1)\). The latter retains every source zeta-valued constant. For example, \(\kappa_n(1,1,1)=-\widetilde\kappa_n(1,1,1)=(2n-2)\zeta_n\) at even \(n>0\), while odd indexed functions vanish there. The source line limits fix the even indexed values. Thus the construction is not ambiguous up to a zeta-valued lower-weight correction.

The change of alphabet is implemented exactly:

\[
F^u=F^a-F^b-F^c-F^{m_u},\qquad F^{1-u}=F^{m_u},
\]

and cyclically. The seven recursive solves succeed with \(2n+1\) source functions at each positive weight \(n\). Cyclic permutations use the already constructed weight-six rotation matrix and solve the weight-seven odd coproduct system. The resulting nine vectors have exact rank nine.

## Explicit orientation

For compactness write \(g_n=G[7,n]\). In the orientation \((u,v;w)\), the resulting source-normalized functions are

\[
\begin{aligned}
\mathcal O^{(1)}_4={}&-\frac{2672}{11}g_{196}-3g_{197}-4g_{198}-4g_{199}
-g_{200}-g_{201}-g_{202}\\
&+\frac12(g_{205}+g_{206}-g_{210}-g_{213}),\\[2pt]
\mathcal O^{(2)}_2={}&-\frac{2448}{11}g_{196}-\frac12g_{197}
-\frac5{16}(g_{198}+g_{199})-\frac18g_{200}
-\frac1{16}(g_{201}+g_{202})+\frac18(g_{205}+g_{206}),\\[2pt]
\mathcal O^{(3)}_0={}&-\frac{268}{11}g_{196}-\frac1{32}g_{197}.
\end{aligned}
\]

All three cyclic orientations are preserved as exact vectors in [ladder-map.json](ladder-map.json). Nonintegral rational values are strings to preserve exactness. [ladder-map.m](ladder-map.m) retains the three displayed vectors in the full 225-component Wolfram basis.

The physical third odd ladder is the source Catalan combination

\[
\boxed{\mathcal O^{(3)}
=\mathcal O^{(3)}_0-\frac14\mathcal O^{(2)}_2
+\frac18\mathcal O^{(1)}_4.}
\]

It is this physical combination whose scalar normalization is covered by the established positive ladder kernel; the three indexed basis vectors are not asserted to have independent positive representations here.

## Constraint-defined extension

[ladder-span.wl](ladder-span.wl) separately imposes the necessary local coproduct restrictions from the source appendix. For one orientation, the first-entry restrictions are

\[
O^a=O^b=O^c=O^{m_w}=O^{m_u}+O^{m_v}=0.
\]

They leave dimension twelve per orientation and cyclic rank twenty-two in the supplied odd basis. Imposing the source's eight allowed adjacent-letter pairs reduces these counts to four per orientation and cyclic rank ten. Therefore these local constraints alone do not define the normalized nine-dimensional ladder space.

The exact extra direction is \(g_{196}\): adjoining it to the constructed nine ladder vectors gives rank ten, and the resulting space equals the cyclic adjacent-pair constraint space. No explicit zeta-product identification of \(g_{196}\) is required for this statement. In particular, the rank-ten space is labelled a constraint-defined extension, not a second count for \(\Omega_{\rm cyc}\). The full exact matrices are in [ladder-span.json](ladder-span.json) and [ladder-span.m](ladder-span.m).

## Four-loop residual

Let

\[
F_u=(\mathcal E^{(4)})^{y_u},\qquad
\mathcal E^{(4)}=\frac1{16}\,\mathrm{euvw}[4],
\]

using the prescribed \(a=2g^2\) coupling. Order the nine ladder vectors by orientation \((u,v;w),(v,w;u),(w,u;v)\), and within each orientation by \(\mathcal O^{(1)}_4,\mathcal O^{(2)}_2,\mathcal O^{(3)}_0\). Row reduction has pivot columns \(196,197,\ldots,204\). Matching those nine coefficients gives the exact identity

\[
F_u=\sum_{r=1}^9\lambda_r L_r+R_u,
\]

\[
(\lambda_1,\ldots,\lambda_9)=
\left(\frac{845}{12032},\frac{1643}{6016},\frac{751}{752},
-\frac{1455}{24064},\frac{939}{3008},-\frac{5869}{1504},
-\frac{1267}{24064},\frac{1549}{6016},-\frac{4365}{1504}\right),
\]

\[
\begin{aligned}
R_u={}&-\frac{1549}{24064}g_{205}-\frac{3051}{48128}g_{206}
-\frac1{1024}g_{207}-\frac{1549}{48128}g_{209}
+\frac{751}{24064}g_{210}-\frac{1737}{48128}g_{211}\\
&-\frac{1549}{48128}g_{212}+\frac{751}{24064}g_{213}
-\frac{1737}{48128}g_{214}-\frac1{512}g_{215}
+\frac1{512}g_{216}+\frac1{512}g_{217}\\
&+\frac1{1024}g_{218}-\frac1{512}g_{219}
+\frac3{1024}g_{220}-\frac1{1024}g_{222}.
\end{aligned}
\]

This is a canonical coordinate complement only after the displayed basis ordering and pivot convention are fixed. Neither the signs of \(\lambda_r\) nor those of \(R_u\)'s basis coefficients imply derivative signs. The identity is useful because it leaves sixteen explicit basis terms for a new integral or differential representation. The exact target, all nine ladders, coordinates, and residual are stored in [ladder-residual.m](ladder-residual.m) and [ladder-map.json](ladder-map.json).

The separate primitive coproduct obstruction excludes a representation of \(F_u\) by the cyclic ladder space plus arbitrary lower-weight products. This does not refute four-loop amplitude complete monotonicity; it identifies a genuinely new functional sector that a kernel proof must retain.

## Reproduction

Run from the repository root:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/four-loop-kernel/ladder-map.wl
```

The script constructs the constraint-defined extension, solves the full source recursions through weight seven, generates all cyclic odd ladders, and computes the displayed finite projection. It performs exact rational linear algebra; no large generic function evaluation or sign scan enters the result.
