# Born prefactor module

The physical scalar Born evolution has a finite rational prefactor module at highest iterated length. An ambient five-dimensional space contains an invariant four-dimensional physical subspace, with exact constant residue projectors. It further splits into two invariant lines and a two-dimensional quotient. This converts the scalar leading-log calculation into a finite channel system with explicit pure-MPL integral operators.

The localized fermion and gluon sectors also close finitely, in dimensions two and three, as established in [born-pair-prefactor-module.md](born-pair-prefactor-module.md). Their [canonical word evolution](born-pair-word-operator.md) has closed generating functions in the same unit propagator as the BFKL construction. These results remove growth of the rational prefactor basis as an obstacle to the intertwiner. The coefficient identification and its boundary prescription are supplied separately by the [leading-log sewing argument](leading-log-sewing.md), rather than inferred from these channel counts.

## Highest-length reduction

Use independent compact coordinates \(u,v\), put \(b=1-u\), \(c=1-v\), and write the scalar operator of [the closure proof](ope-leading-log-closure.md) as

\[
\mathcal L f(u)=\frac12\log(ub)f(u)
+\frac12\int_0^u\frac{f(u)-f(x)}{u-x}\,dx
+\frac12\int_u^1\frac{f(u)-f(x)}{x-u}\,dx.
\]

For a pure length-\(n\) MPL \(F\), integrating \(F(x)\) against a polynomial or a higher rational pole produces length at most \(n\). For example, integration by parts gives

\[
\int\frac{F(x)}{(x-a)^p}dx
=-\frac{F(x)}{(p-1)(x-a)^{p-1}}
+\frac1{p-1}\int\frac{F'(x)}{(x-a)^{p-1}}dx,
\qquad p\ge2.
\]

Every pure derivative lowers length by one; the remaining integration raises it by at most one. Thus only simple poles of the rational kernel contribute to the length-\(n+1\) associated grade. This is an all-weight statement, not a low-loop observation.

Let \(R(u,v)\) be a rational prefactor and define

\[
P^{(1)}_\alpha R
=\operatorname*{Res}_{x=\alpha}\frac{R(x,v)}{u-x},
\qquad \alpha\in\{0,1,c\},
\]

\[
\mathcal T^{(1)}_\alpha F
=\frac12\int_0^1\frac{F(x,v)}{x-\alpha}dx
-\int_0^u\frac{F(x,v)}{x-\alpha}dx.
\tag{1}
\]

All terms inherit one common tangential endpoint regulator. The full interval in (1) is generally a function of the other coordinate \(v\); it must not be dropped as a constant.

Subtracting \(R(u,v)\mathcal L_1F\) from \(\mathcal L_1(RF)\), then taking simple-pole parts, proves

\[
\boxed{\operatorname{gr}_{n+1}\mathcal L_1(RF)
=R\operatorname{gr}_{n+1}\mathcal L_1F
+\sum_{\alpha=0,1,c}(P^{(1)}_\alpha R)\,
\operatorname{gr}_{n+1}\mathcal T^{(1)}_\alpha F.}
\tag{2}
\]

The second-coordinate formula follows by exchanging \(u,v\), with poles \(0,1,b\). Regulated power divergences in separate terms are kept until the common combination is formed; no independent finite parts are assigned to rational-pole pieces. Boundary terms from the discarded higher poles have the old length and therefore cannot alter (2).

## Physical seed

Put \(D=u+v-1\) and define

\[
R_0=\frac1D,\quad R_u=\frac1{u^2D},\quad
R_b=\frac1{b^2D},\quad R_v=\frac1{v^2D},\quad
R_c=\frac1{c^2D}.
\tag{3}
\]

The exact rational integration of the physical Born seed gives

\[
\begin{aligned}
h_0={}&\frac1{4uc}+\frac1{4vb}\\
&+\frac14\big[(R_b-R_0)\log u+(R_0-R_u)\log b
+(R_c-R_0)\log v+(R_0-R_v)\log c\big].
\end{aligned}
\tag{4}
\]

The first line has length zero and cannot contribute to the maximal length \(k+1\) after \(k\) evolution steps. Equation (4) is obtained by exact partial fractions of the rational \(y\) integral in the closure note; it is not fitted to known moments.

The scalar rational basis can consequently be reduced to

\[
q_u=R_u-R_0,\quad q_b=R_b-R_0,\quad
q_v=R_v-R_0,\quad q_c=R_c-R_0.
\tag{5}
\]

These four functions are linearly independent over \(\mathbb Q\), because each has a double pole on a different boundary divisor. The initial pure coefficient vector is

\[
\mathbf F_0=\frac14(-\log b,\log u,-\log c,\log v)^T.
\tag{6}
\]

## Constant residue projector

In the ordered basis \((q_u,q_b,q_v,q_c)\), the nontrivial endpoint actions are

\[
\begin{array}{c|c}
\text{map}&\text{only nonzero basis image}\\\hline
P^{(1)}_0&q_u\mapsto q_u-q_c\\
P^{(1)}_1&q_b\mapsto q_b-q_v\\
P^{(2)}_0&q_v\mapsto q_v-q_b\\
P^{(2)}_1&q_c\mapsto q_c-q_u
\end{array}
\]

The collision maps are

\[
P^{(1)}_c=1-P^{(1)}_0-P^{(1)}_1,
\qquad
P^{(2)}_b=1-P^{(2)}_0-P^{(2)}_1.
\tag{7}
\]

Within each coordinate, these are mutually orthogonal projectors with ranks \(1,1,2\). The exact matrices and every rational residue identity are exported in [born-prefactor-module.json](born-prefactor-module.json). Endpoint maps from different coordinates need not commute; their collision integrals depend on the other coordinate and supply the corresponding parameter transport.

If \(\mathbf F_k\) denotes the vector of pure maximal-length components, its exact associated-graded evolution is

\[
\boxed{
\mathbf F_{k+1}=
(\mathcal L_1+\mathcal L_2)\mathbf F_k
+\sum_{\alpha=0,1,c}P^{(1)}_\alpha\mathcal T^{(1)}_\alpha\mathbf F_k
+\sum_{\beta=0,1,b}P^{(2)}_\beta\mathcal T^{(2)}_\beta\mathbf F_k.
}
\tag{8}
\]

All operations in (8) mean their length-raising parts. The rational basis is fixed at every \(k\). The physical scalar moment is recovered by multiplying the resulting function by \(4u(1-u)\) after setting the two coordinates equal. This is a genuine two-coordinate recurrence; diagonal data alone do not determine it.

## Triangular channel

The lines

\[
d_1=q_u-q_c,\qquad d_2=q_b-q_v
\]

are invariant under all residue maps. Choose complementary symmetric functions \(s_1=(q_u+q_c)/2\), \(s_2=(q_b+q_v)/2\), and write the coefficient vector in this basis as \((f_1,f_2,g_1,g_2)\). The two quotient components evolve with the same operator

\[
K_Q=\mathcal L_1+\mathcal L_2+\mathcal T_c^{(1)}+\mathcal T_b^{(2)}.
\]

The invariant-line homogeneous operators and forcing terms are

\[
\begin{aligned}
K_1&=\mathcal L_1+\mathcal L_2+\mathcal T_0^{(1)}+\mathcal T_1^{(2)},
&B_1&=\tfrac12(\mathcal T_0^{(1)}-\mathcal T_c^{(1)}-\mathcal T_1^{(2)}+\mathcal T_b^{(2)}),\\
K_2&=\mathcal L_1+\mathcal L_2+\mathcal T_1^{(1)}+\mathcal T_0^{(2)},
&B_2&=\tfrac12(\mathcal T_1^{(1)}-\mathcal T_c^{(1)}-\mathcal T_0^{(2)}+\mathcal T_b^{(2)}).
\end{aligned}
\tag{9}
\]

Thus \(g_i(t)=e^{tK_Q}g_i(0)\) and

\[
f_i(t)=e^{tK_i}f_i(0)+\int_0^t e^{(t-s)K_i}B_i e^{sK_Q}g_i(0)\,ds.
\tag{10}
\]

The seeds are

\[
(f_1,f_2,g_1,g_2)_0
=\left(-\frac{\log b+\log v}{8},
\frac{\log u+\log c}{8},
\frac{\log v-\log b}{4},
\frac{\log u-\log c}{4}\right).
\]

For a one-variable HPL, the fixed full-interval parts of \(\mathcal T_0,\mathcal T_1\) are periods and have zero maximal symbol. They therefore act by minus right-appending \([u]\) and \([1-u]\). The [pure word Hamiltonian](ope-word-hamiltonian.md) then turns \(\mathcal L+\mathcal T_0\) and \(\mathcal L+\mathcal T_1\) into boundary propagators whose unit evolutions are \(e^{tX/2}\) and \(e^{-tX/2}\), with \(X=[1-u]-[u]\). This explains the appearance of the same exponential boundary factors in the BFKL construction. The collision forcing in (9) still contains two-variable functions; replacing it by a one-variable rule has not been justified.

## Special scalar orbit

There is an additional exact reduction that uses the physical seed, rather than arbitrary diagonal data. Let

\[
F_t(\sigma)=e^{t\mathcal H_{1/2}}\operatorname{sech}\sigma,
\qquad
K(y)=-\frac12e^{-|y|}+\frac14e^{-2|y|}.
\]

The coordinate Hamiltonian commutes with real translations. Therefore the exponential generating function of scalar moments is exactly

\[
S_\phi(t;\sigma_1,\sigma_2)
=\int_{\mathbb R}K(y)F_t(\sigma_1+y/2)F_t(\sigma_2-y/2)\,dy,
\tag{11}
\]

coefficientwise in \(t\). This follows directly from the Born Fourier density and its relative-momentum denominator. For every fixed moment, exponential decay of the original densities controls the real integral.

With \(q=\sigma_1-\sigma_2\), \(D_{\rm rel}=-\partial_q^2=-\tfrac14(\partial_{\sigma_1}-\partial_{\sigma_2})^2\), the kernel obeys

\[
(D_{\rm rel}+1)(D_{\rm rel}+4)K=-3\delta(q).
\]

Indeed it solves the homogeneous equation away from zero, is twice continuously differentiable there, and its third derivative has jump \(-3\). Hence

\[
(D_{\rm rel}+1)(D_{\rm rel}+4)S_\phi
=-3F_t(\sigma_1)F_t(\sigma_2).
\tag{12}
\]

This is an exact physical Green equation with a product of the same unit evolutions that enter the BFKL word generator.

On the physical diagonal, set \(A=e^{2\sigma}\) and write the compact unit evolution as \(\mathcal A_t(u)=F_t(\sigma)/\operatorname{sech}\sigma\). Equation (11) becomes a single integral. At order \(t^k\), only the simple-pole part of its rational kernel can contribute length \(k+1\):

\[
S_\phi^{\rm top}(t;A)=\int_0^1
\left[\frac{c_+(A)}{y+A}+\frac{c_-(A)}{y+1/A}\right]
\mathcal A_t\left(\frac{y}{A+y}\right)
\mathcal A_t\left(\frac1{1+Ay}\right)dy,
\tag{13}
\]

\[
c_+=-\frac{2A^2(A+2)}{A^2-1},\qquad
c_- =\frac{2(2A+1)}{A(A^2-1)}.
\]

The exact kernel before taking its simple-pole part is \(-4y(1-y/2)/[(y+A)(y+1/A)]\); its discarded polynomial part is precisely \(2\). In (13), only the top-length part of each unit-evolution coefficient is needed. This identifies a one-dimensional convolution problem for the special physical orbit, stronger than a generic two-coordinate closure statement.

At \(y=-A\), the first compact argument tends to infinity and the second tends to \(1/(1-A^2)\); the other pole exchanges their roles. This is precisely the argument of the folded unit propagator in the [canonical localized solution](born-pair-word-operator.md), whose time is \(2t\). The coincidence is fixed by the rational geometry and the exact paired evolution; a boundary-prescription identification still cannot be inferred solely from evaluating the pole locations.

The homogeneous solutions of (12), \(e^{\pm q},e^{\pm2q}\), correspond to the fixed relative-rapidity poles underlying the fermion and gluon terms. Digamma recurrence gives

\[
\gamma_{1/2}(r-ia/2)+\gamma_{1/2}(r+ia/2)
=2\gamma_{(a+1)/2}(r),\qquad a=1,2.
\tag{14}
\]

Equation (14) is an algebraic spectral identity. Growing homogeneous extensions at the zeroth moment need not belong to the convergence domain of the real-coordinate Hamiltonian. Thus merely adding \(\cosh q\) and \(\cosh2q\) terms to (11) does not by itself prove a physical sewing identity: the matched analytic continuation or finite-part prescription remains necessary. The scalar convolution (11), its Green equation, and the finite prefactor module do not have this ambiguity.

## Reproduction and scope

```sh
uv run research/antipodal-amplitude-duality/work/born-prefactor-module.py
uv run research/antipodal-amplitude-duality/work/born-pair-prefactor-module.py
```

The first script proves the seed partial fractions, every residue map, invariant subspace and triangular reduction, the Green-kernel jump, and the diagonal two-pole decomposition. The second proves the localized modules and their exact lower-length remainders. These are all-weight rational identities, not fits to published loop coefficients. No STATUS file or physical loop calculation is modified by these generators.

These results give a finite-channel physical realization and its pure-word boundary operators. Equality of channel counts or a formal growing-mode extension is not by itself a proof of the coefficient comparison; the separate sewing argument retains the required physical boundary prescription. The original full two-variable all-loop proposition remains open.
