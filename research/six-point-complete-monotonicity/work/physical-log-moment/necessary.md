# Necessary pure constraint for the physical rung

Research date: 2026-11-15. The source-free third Horn equation admits an exact, small necessary test of the [physical-rung family](../physical-log-moment.md). At Mellin degree one it leaves a four-dimensional affine space in the supplied odd weight-six basis. For the aligned coefficient, parameter-exchange symmetry reduces that space to the two known odd ladder functions. The leading degree-two equation leaves additional primitive freedom. These statements neither establish that the integral belongs to the supplied pure basis nor identify its branch constants.

## Equation and convention

Set $r=\sqrt\Delta$ and expand the gamma-normalized family without factorials,

\[
\mathcal J_W(s,t)=\sum_{p,q\geq0}s^pt^qS_{pq},\qquad
S_{00}=H_2=\frac{-G[5,49]+G[5,53]+G[5,54]}{4r}.
\]

The exact source-free equation is

\[
L_w(s,t)\mathcal J_W=0,\qquad
L_w(s,t)=\theta_w(\theta_w+s)
-w(\theta_u+\theta_w+1)(\theta_v+\theta_w+1),
\]

so that, with $L_w^0=L_w(0,0)$,

\[
L_w^0S_{pq}=-\theta_wS_{p-1,q},\qquad S_{-1,q}=0.
\tag{1}
\]

The supplied coproducts verify $L_w^0H_2=0$ exactly. The tests below assume $rS_{pq}$ is a constant linear combination of the supplied parity-odd $G[5+p+q,n]$. They give necessary constraints within that ansatz; the author basis is not the full algebra of hexagon functions and omits some period extensions.

## Full degree-one space

Use the thirteen odd weight-six functions $G[6,100],\ldots,G[6,112]$. The full operator $L_w^0$, including both function-weight-five and function-weight-four descendants, has rank nine on this space. Define

\[
N_6=\operatorname{span}\{G[6,100],G[6,103],G[6,106],G[6,109]\}
\]

and

\[
\begin{aligned}
32P={}&-2G[6,101]-2G[6,102]-2G[6,104]-2G[6,105]\\
&-G[6,107]+G[6,108]+G[6,110]-G[6,111]+G[6,112].
\end{aligned}
\]

Then the complete solutions of (1) in this ansatz are

\[
\boxed{rS_{10}\in P+N_6,\qquad rS_{01}\in N_6.}
\tag{2}
\]

The particular solution and every null vector are obtained from an exact rational linear system built from the cached [full weight-six Horn operator](../joint-mellin/horn-operator-6.m). Substitution leaves zero full $L_w^0$ residual. The script does not rerun the earlier joint-family identification.

The [degree-six primitive functional](../joint-mellin/cubic-primitive.md) has

\[
\Lambda_6(P)=-\frac38,\qquad
\bigl(\Lambda_6G[6,100],\Lambda_6G[6,103],
\Lambda_6G[6,106],\Lambda_6G[6,109]\bigr)=(4,4,10,10).
\]

Thus (2) alone fixes no primitive image. In particular, $-3/8$ is the image of a chosen particular solution, not of the physical integral.

## Aligned exchange symmetry

The exchange $\alpha_3\leftrightarrow\alpha_5$, accompanied by the corresponding even-parameter exchange, induces $u\leftrightarrow v$, preserves $W(A,B)=W(B,A)$, and sends the aligned logarithm $\log(\alpha_3/\alpha_5)$ to its negative. The gamma normalization on the aligned ray is even. Therefore $rS_{01}$ is antisymmetric under $u\leftrightarrow v$.

An exact recursive reflection calculation, using all nine coproduct components and the source boundary value at $(1,1,1)$, gives

\[
G[6,100]\leftrightarrow G[6,103],\qquad
G[6,106]\leftrightarrow G[6,109].
\]

Consequently (2) and this symmetry imply

\[
\boxed{rS_{01}\in
\operatorname{span}\{G[6,100]-G[6,103],G[6,106]-G[6,109]\}
=\operatorname{span}\{\mathcal O^{(2)}_1,\mathcal O^{(1)}_3\}.}
\tag{3}
\]

The source-normalized ladder maps used in (3) are

\[
\mathcal O^{(2)}_1=\frac{G[6,100]-G[6,103]}4,\qquad
\mathcal O^{(1)}_3=G[6,100]-G[6,103]
-\frac{G[6,106]-G[6,109]}2.
\]

Both directions have zero $\Lambda_6$ image. Equation (3) is conditional on the pure-basis ansatz but does not assume purity of either inhomogeneous source family. It leaves the two ladder coefficients undetermined.

## Leading degree-two space

At degree two, impose only the function-weight-six part of (1) on the thirty odd weight-seven functions. This part is already cached in [horn-leading-7.m](../joint-mellin/horn-leading-7.m). Write $q_w=-\partial_w\Delta/(2\Delta)$; the retained source is

\[
\left[-\theta_wS_{p-1,q}\right]_{\text{weight }6}
=-wq_wS_{p-1,q}.
\]

The leading operator has rank seventeen and a thirteen-dimensional homogeneous kernel. For either $S_{20}$ or $S_{11}$, retaining the four degree-one parameters in (2) gives a thirty-four-variable affine system of rank seventeen and nullity seventeen. Its projection to those four parameters is surjective. Thus this leading condition adds no compatibility restriction to (2).

For $S_{02}$ the kernel contains the two independent vectors $G[7,210]$ and $G[7,213]$, with

\[
\Lambda_7G[7,210]=-2,\qquad
\Lambda_7G[7,213]=2.
\]

Here $\Lambda_7$ is the [fixed four-loop primitive witness](../four-loop-kernel/odd-structure.md). The leading necessary equation therefore permits a nonzero primitive image. This observation is not an identification of such an image: the lower-function-weight part of $L_w^0$, exchange symmetry at degree two, the two sourced Horn equations, and the physical branch remain to be imposed. No full weight-seven differential operator was rebuilt for this test.

## Reproducible artifact and next constraint

* [necessary.wl](necessary.wl), [necessary.json](necessary.json), and [necessary.m](necessary.m) give the full degree-one affine solution and primitive images.
* [necessary-symmetry.wl](necessary-symmetry.wl), [necessary-symmetry.json](necessary-symmetry.json), and [reflection-odd-6.m](reflection-odd-6.m) give the exact reflection and its antisymmetric kernel.
* [necessary-leading.wl](necessary-leading.wl), [necessary-leading.json](necessary-leading.json), and [necessary-leading.m](necessary-leading.m) give the degree-two leading necessary spaces, with all thirty-component vectors retained.

The independently derived [source-elimination equation](elimination.md) is a stronger exact constraint that can reduce the remaining coefficients without assuming source purity. The present result isolates the small affine input for that calculation; it is not a positive-weight representation or a four-loop amplitude match.
