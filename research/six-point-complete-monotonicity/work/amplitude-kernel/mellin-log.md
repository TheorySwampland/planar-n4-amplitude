# Complete monotonicity of the combined second Mellin moment

Research date: 2026-11-15. This note proves that the integrated Mellin part of \(\mathcal I_\eta\) in [the full amplitude regrouping](../amplitude-kernel.md) is completely monotone on the entire positive octant. The physical rung part was already proved CM on the unit cube, so the entire \(\mathcal I_\eta\) is now CM there. The remaining actual-amplitude inequality concerns \(-C_{\rm eff}\), or a direct comparison if that sufficient separation fails. Individual auxiliary \(U_2,V_2\) fail CM; their compensation is retained throughout. The new proof is pending independent review.

## Definition and result

Let S=A+B+AB, X=1+uA, Y=1+vB, q=XY, k(q,w)=log(q/w)/(q−w), and B(s)=Γ(1+s)Γ(1−s). Define

\[
U_s=\frac1{B(s)}\int_{A,B>0}\frac{(B/A)^s A[-k_q(q,w)]}{S}\,dA\,dB,
\]

\[
V_s=\frac1{B(s)}\int_{A,B>0}\frac{(B/A)^s B[-k_q(q,w)]}{S}\,dA\,dB,
\]

\[
M_s=-\partial_u[(1-u)V_s]-\partial_v[(1-v)U_s].
\]

Then M2=[s²]Ms is CM for every u,v,w>0. In the amplitude normalization, \(M_{\log}=3M_2/16\) is exactly the contribution proportional to \(m(A,B)=\tfrac12\log^2(B/A)-\zeta_2\) in one orientation of \(\eta_{\rm log}\). Its cyclic sum is therefore CM as well. No amplitude coefficient has been renormalized or replaced in this step.

## A normalized bilinear moment lemma

For a,b>0 and h≥0, set

\[
N_s(a,b,h)=\frac1{B(s)}\int_{x,y>0}(x/y)^s e^{-ax-by-hxy}\,dx\,dy,
\quad N_j=[s^j]N_s.
\]

The following inequalities are the key:

\[
\boxed{N_2\ge0,\qquad \partial_hN_2\le\frac{N_0}{ab},\qquad
(\partial_b-\partial_a)N_1\ge\left(\frac1a+\frac1b\right)N_0.}
\]

To prove them, write p=ab, d=log(b/a), z=h/p. Scaling x,y gives

\[
N_s=p^{-1}e^{sd}n_s(z),
\quad n_s(z)=\frac1{B(s)}\int_{X,Y>0}(X/Y)^s e^{-X-Y-zXY}\,dX\,dY.
\]

The function ns is even in s. Integrating Y yields

\[
n_s(z)=\frac1{\Gamma(1+s)}\int_0^\infty
x^s(1+zx)^{s-1}e^{-x}\,dx.
\]

Let γ be Euler's constant and Lz(x)=log x+log(1+zx)+γ. Coefficient extraction gives

\[
n_0(z)=\int_0^\infty\frac{e^{-x}}{1+zx}\,dx,
\qquad
n_2(z)=\frac12\int_0^\infty\frac{e^{-x}}{1+zx}[L_z(x)^2-\zeta_2]dx.
\]

The probability density proportional to e^(−x)/(1+zx) is a positive mixture of exponential distributions, since

\[
\frac1{1+zx}=\int_0^\infty e^{-t}e^{-ztx}\,dt.
\]

Each conditional exponential law has Var(log X)=ψ1(1)=ζ2, independent of its rate; total variance is at least ζ2. Adding the increasing function log(1+zX) to log X cannot decrease variance: their covariance is nonnegative. Thus E[Lz²]≥Var(Lz)≥ζ2, proving n2≥0.

Differentiating the integral gives

\[
n_2'(z)=\frac12\int_0^\infty\frac{x e^{-x}}{(1+zx)^2}
[1+\zeta_2-(L_z(x)-1)^2]dx.
\]

Put J(z)=∫x e^(−x)/(1+zx)²dx. The normalized weight here is a positive mixture of gamma distributions with shape two, using

\[
(1+zx)^{-2}=\int_0^\infty t e^{-t}e^{-ztx}\,dt.
\]

Conditional log variance is ψ1(2)=ζ2−1. Again adding log(1+zX) cannot decrease variance, so E[(Lz−1)²]≥ζ2−1 and n2'≤J. Finally, under the unit exponential probability law, X is increasing and (1+zX)⁻² decreasing; their covariance is nonpositive. Hence

\[
J(z)\le\int_0^\infty\frac{e^{-x}}{(1+zx)^2}dx\le n_0(z).
\]

We have proved n2≥0 and n2'≤n0. Since n0'≤0 and

\[
N_1=dN_0,\qquad N_2=p^{-1}[n_2(z)+\tfrac12d^2n_0(z)],
\]

it follows that N2≥0 and ∂hN2≤N0/p. Also N0 depends only on p and h, with

\[
N_0=\int_0^\infty\frac{e^{-x}}{p+hx}dx,\qquad \partial_pN_0<0.
\]

Therefore

\[
(\partial_b-\partial_a)N_1
=\left(\frac1a+\frac1b\right)N_0
+d(a-b)\partial_pN_0
\ge\left(\frac1a+\frac1b\right)N_0,
\]

because d and a−b have opposite signs. This proves the lemma without any conjectured Mellin measure.

## Common Laplace representation

The known positive representation of k implies

\[
-k_q(XY,w)=\int_{\alpha,\beta,\sigma>0}\int_0^1
\frac{\alpha\beta}{\sigma}
 e^{-X\alpha-Y\beta-\sigma-w\eta\alpha\beta/\sigma}
\,d\eta\,d\alpha\,d\beta\,d\sigma.
\]

For example, differentiate k with respect to X, divide by Y, introduce the extra Laplace parameter for Y⁻¹, and combine it with β. This gives the displayed formula with η the fraction of the original β parameter.

Thus U and V have the same exponential and positive measure, with weights A and B respectively. Integrating the external weighted divergences by parts in A and B gives the multiplier

\[
s(B-A)+\frac{AB(2+A+B)}S+AB(\alpha+\beta)
\]

against

\[
\frac1{B(s)}\frac{(B/A)^s}{S}\frac{\alpha\beta}{\sigma}
 e^{-\alpha-\beta-\sigma-uA\alpha-vB\beta-w\eta\alpha\beta/\sigma}.
\]

The explicit u,v polynomial factors have disappeared, while the s-dependent term retains their necessary compensation.

## Inverse Laplace density

Set the external Laplace rates

\[
R=A\alpha,\qquad T=B\beta,\qquad Z=\eta\alpha\beta/\sigma.
\]

The transformed α,β,η Jacobian, including αβ/σ, is 1/(AB). The condition η<1 becomes 0<σ<RT/(ABZ), so integrating σ produces 1−exp[−RT/(ABZ)]. Let κ=RT/Z.

Reciprocate A=1/x, B=1/y and integrate the remaining Rx+Ty term by parts under simultaneous scaling of x,y. With D=1+x+y, the inverse Laplace Mellin density becomes

\[
\mathcal L_s(R,T,Z)=\frac1{B(s)}\int_{x,y>0}(x/y)^s e^{-Rx-Ty}
\left[
\frac{2(1-e^{-\kappa xy})}{D^2}
+\frac{2\kappa e^{-\kappa xy}}D
+\frac{s(x-y)(1-e^{-\kappa xy})}{xyD}
\right]dx\,dy.
\]

Thus Ms=∫exp(−uR−vT−wZ)Ls dR dT dZ. Introduce D⁻¹=∫₀∞e^(−τD)dτ and D⁻²=∫₀∞τe^(−τD)dτ, and use (1−e^(−κxy))/(xy)=∫₀κe^(−hxy)dh. The exact density is

\[
\mathcal L_s=\int_0^\infty e^{-\tau}\left[
2\tau\{N_s(a,b,0)-N_s(a,b,\kappa)\}
+2\kappa N_s(a,b,\kappa)
+s\int_0^\kappa(\partial_b-\partial_a)N_s(a,b,h)dh
\right]d\tau,
\]

where a=R+τ and b=T+τ. Derivatives inside this expression act on N with κ held fixed.

## Positive second coefficient

Extract s² and write the finite difference in h as an integral. Then

\[
\boxed{
\mathcal L_2(R,T,Z)=\int_0^\infty e^{-\tau}\left[
2\kappa N_2(a,b,\kappa)
+\int_0^\kappa\{(\partial_b-\partial_a)N_1(a,b,h)
-2\tau\partial_hN_2(a,b,h)\}\,dh
\right]d\tau.}
\]

The lemma gives

\[
(\partial_b-\partial_a)N_1-2\tau\partial_hN_2
\ge\frac{a+b-2\tau}{ab}N_0
=\frac{R+T}{ab}N_0>0.
\]

Both terms in the boxed density are therefore nonnegative. We have obtained the desired positive Laplace representation

\[
\boxed{
M_2(u,v,w)=\int_{R,T,Z>0}
 e^{-uR-vT-wZ}\mathcal L_2(R,T,Z)\,dR\,dT\,dZ,
\qquad\mathcal L_2\ge0.}
\]

Every independent signed derivative simply inserts a nonnegative power of R,T,Z. This proves complete monotonicity of M2, and hence of Mlog=3M2/16, on the full positive octant.

## Convergence and integration by parts

All Mellin manipulations hold first in a fixed strip |Re s|<δ<1. The original U,V integrals and any fixed external derivatives are locally dominated by nearby absolute Mellin moments of the scalar hexagon at a smaller positive kinematic point. Powers of logarithms are controlled by the two Mellin weights with exponents ±δ. The A,B integration-by-parts boundary terms vanish at zero because their powers are A^(1−s), B^(1+s), and at infinity by the positive external Laplace exponential. After reciprocation, the factor 1−exp(−κxy) controls the zero endpoints, and exp(−Rx−Ty) controls infinity.

The bilinear N moments are analytic for |Re s|<1, and all gamma-mixture variance arguments have finite logarithmic moments. These bounds permit coefficient extraction and the stated integrations by parts. Once the nonnegative final density has been obtained, Tonelli and the finite original moment establish finiteness; further external derivatives are dominated by the same Laplace integral at a strictly smaller positive point, as in the earlier scalar-kernel proofs.

The proof is newly derived and has not undergone independent review.

## Scope and complementary result

The density proof uses the variance bound for a quadratic logarithmic moment and a derivative estimate specific to its second coefficient. It does not establish a corresponding bulk theorem for every higher even Mellin moment. The independent [boundary-line theorem](mellin-line.md) does cover every even Mellin coefficient and every signed third-variable derivative on \((1,1,w)\), \(0<w<1\); that stronger index range has a different proof.

The [auxiliary obstruction](mellin-auxiliary-obstruction.md) explains why splitting the combined kernel into individually CM \(U_2\) and \(V_2\) would fail. The positive density above proves the required combination directly and resolves that earlier sufficient-route gap.

The all-loop amplitude proposition, and the full three-loop amplitude theorem, remain unresolved. The present result establishes complete monotonicity of the entire integrated logarithmic part in the exact three-loop regrouping.
