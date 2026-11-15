# Antipode and the collinear jet

Word reversal does not preserve the collinear power order even for pure weight-two MPLs in the physical six-letter alphabet. A function beginning at order \(v^2\) can have a reversed-symbol representative beginning at order \(v\), with a nonpolynomial tangential coefficient. Therefore an OPE power truncation cannot automatically be transported through the antipode. This is a limitation on that proposed proof method, not a physical counterexample to the duality.

A finite graded connection gives the correct first-power operation: invert the full transport before selecting the scalar coefficient. Its boundary matrix and the side on which the first normal insertion acts both matter. The formulas below make that missing boundary-module information explicit.

## Six-letter example

On \(u,v,w>0\), \(u+v+w=1\), define

\[
z_1=\frac{v}{1-u},\qquad
z_2=\frac{v}{u+v},\qquad
z_3=\frac{v}{(1-u)(u+v)}.
\]

All three lie in \((0,1)\). Their complements are

\[
1-z_1=\frac{w}{1-u},\qquad
1-z_2=\frac{u}{1-w},\qquad
1-z_3=\frac{uw}{(1-u)(1-w)}=\widehat v.
\]

Thus every letter in their dilogarithm symbols factors into \(u,v,w,1-u,1-v,1-w\). Consider the specified real analytic representatives

\[
f=\operatorname{Li}_2(z_1)+\operatorname{Li}_2(z_2)-\operatorname{Li}_2(z_3),
\]

\[
g=\operatorname{Li}_2(1-z_1)+\operatorname{Li}_2(1-z_2)
-\operatorname{Li}_2(1-z_3)-\zeta_2.
\]

The dilogarithm symbol immediately gives

\[
\mathcal S_2(g)=\operatorname{rev}\mathcal S_2(f).
\tag{1}
\]

Both functions tend to zero as \(v\to0\) at fixed \(0<u<1\). Nevertheless,

\[
f=\frac{v^2}{2u(1-u)}+O(v^3),
\tag{2}
\]

whereas

\[
g=v\left[\frac{\log u}{1-u}+\frac{\log(1-u)}u\right]
+O(v^2\log v).
\tag{3}
\]

The coefficient in (3) is nonzero throughout this interval; at \(u=1/2\) it is \(-4\log2\). The additive constant was fixed explicitly, and cannot account for the discrepancy in positive powers.

For the derivation, write \(z_i=c_i v+O(v^2)\), with

\[
(c_1,c_2,c_3)=\left(\frac1{1-u},\frac1u,\frac1{u(1-u)}\right),
\qquad c_1+c_2-c_3=0.
\]

The first Taylor coefficient of \(f\) therefore cancels, and expanding \(\operatorname{Li}_2(z)=z+z^2/4+\cdots\) gives (2). Euler's identity gives

\[
g=-f-\log z_1\log(1-z_1)-\log z_2\log(1-z_2)
+\log z_3\log(1-z_3).
\]

Its order-\(v\log v\) coefficient cancels by the same linear relation among the \(c_i\). Its remaining order-\(v\) coefficient is \(c_1\log c_1+c_2\log c_2-c_3\log c_3\), which is exactly (3). This is an analytic derivation on the positive simplex, without a branch convention inferred from numerical values.

The example uses the alphabet and uniform weight relevant to the problem, but is not asserted to satisfy the physical observable's complete first-entry, symmetry, or dynamical constraints. It proves that those algebraic ingredients alone do not justify commuting an OPE truncation with reversal. A proof restricted to a stronger physical subspace must establish that preservation separately.

The subsequent [physical two-loop jet calculation](physical-collinear-jet.md) exhibits the distinction in the independently defined observables themselves: the amplitude's first-power coefficient has no length-three symbol, whereas the form factor's has eight nonzero words. The separate [Regge-boundary calculation](antipodal-regge-boundary.md) locates the missing data in the large-channel first-entry tail, whose scalar Euclidean leading value is invisible.

In the actual form-factor OPE coordinates,

\[
u=\frac1{1+S^2+T^2},\qquad v=\frac{T^2}{1+T^2},
\]

equation (2) starts at \(T^4\), whereas (3) starts at \(T^2\). Its leading coefficient is

\[
(1+S^2)\left[2\log S-
\frac{1+S^2}{S^2}\log(1+S^2)\right].
\tag{4}
\]

Thus a nonpolynomial function of \(\sigma=\log S\) can appear after reversal even when the original \(T^2\) coefficient is zero. This directly addresses the limitation of the [nearest-pole one-gluon calculation](amplitude-soft-kernel.md): establishing that an amplitude sector is power suppressed before the antipode would not, by itself, establish its suppression after the antipode.

## Connection formula

Assume a finite weight-graded logarithmic system has independently been constructed, as in the [dual-connection criterion](connection-route.md). On a transverse path \(x=v\) at fixed \(u\), write

\[
\frac{dU}{dx}=\left(\frac{R_0}{x}+\sum_{k\ge1}x^{k-1}R_k(u)\right)U,
\tag{5}
\]

where the matrices strictly raise weight, so \(R_0\) and its adjoint action are nilpotent. The connection's finite grading truncates every matrix series used below.

For the six-letter connection \(\Omega=\sum_\ell M_\ell d\log\ell\), its transverse coefficients are explicitly

\[
R_0=M_v,\qquad
R_k=-\frac{M_w}{(1-u)^k}-M_{1-v}
+\frac{(-1)^{k-1}M_{1-w}}{u^k},\quad k\ge1.
\tag{6}
\]

The remaining letters are constant along this transverse path. Choosing the normal fundamental solution in Frobenius form gives

\[
U=H(x,u)x^{R_0}B(u),\qquad
H=1+\sum_{m\ge1}x^mH_m(u).
\tag{7}
\]

Here \(B(u)\) contains the tangential boundary transport. Substitution into (5) yields

\[
(m-\operatorname{ad}_{R_0})H_m
=\sum_{k=1}^mR_kH_{m-k},\qquad H_0=1.
\tag{8}
\]

For \(m>0\), the inverse is the finite nilpotent geometric series

\[
(m-\operatorname{ad}_{R_0})^{-1}
=\sum_{j\ge0}\frac{\operatorname{ad}_{R_0}^{\,j}}{m^{j+1}}.
\]

In particular \(H_1=(1-\operatorname{ad}_{R_0})^{-1}R_1\). This derives the normal jet without assuming a commuting connection or discarding logarithms of \(x\).

The symbol antipode acts on the full path transport by inversion. Thus

\[
U^{-1}=B(u)^{-1}x^{-R_0}H(x,u)^{-1}
=B(u)^{-1}x^{-R_0}[1-xH_1+O(x^2)].
\tag{9}
\]

For fixed scalar vectors \(a,b\), the ordinary and inverse-transport first-power coefficients are therefore

\[
[x]a^TUb=a^TH_1x^{R_0}B(u)b,
\]

\[
[x]a^TU^{-1}b=-a^TB(u)^{-1}x^{-R_0}H_1b.
\tag{10}
\]

Here \([x]\) leaves the full logarithmic polynomial from \(x^{\pm R_0}\); it extracts only the positive power. The boundary matrix moves to the other side of the normal insertion. Knowing only one scalar coefficient in the first expression does not determine the second. The physical amplitude/form-factor identification would additionally require the scalar-vector exchange and physical module map specified in the dual-connection criterion.

This does not mean that every higher power of the full matrix \(U\) is needed to compute its inverse first jet: \(U_0\) and \(U_1\) suffice. The distinction is between a complete matrix jet and a scalar OPE truncation, which can discard states and boundary transport needed after inversion. Equation (8) is a concrete reconstruction method if the physical module is available; no such all-loop module is assumed established here.

## Check and continuation

[antipode-collinear-jet.py](antipode-collinear-jet.py) verifies (1) in the reduced six-letter tensor basis and derives (2)–(3) exactly. It also checks (8)–(10) in a noncommuting finite graded matrix model. The general matrix formulas follow from the displayed derivation, not from that finite example. Exact records are in [antipode-collinear-jet.json](antipode-collinear-jet.json).

```sh
uv run research/antipodal-amplitude-duality/work/antipode-collinear-jet.py
```

For an OPE mechanism, the next useful object is the physical boundary module and its first normal insertion, or a spectral transform that retains equivalent information. A leading scalar Fourier residue and a terminal two-particle kernel cannot be identified merely because they govern the same ordinary power before reversal. This result sharpens the missing operation; it does not prove physical MPL closure or the all-loop duality.
