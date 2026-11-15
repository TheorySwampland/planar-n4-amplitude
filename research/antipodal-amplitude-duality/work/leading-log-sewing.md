# Leading-log antipodal intertwiner

The leading-twist, highest-collinear-logarithm symbol identity now follows at every perturbative order from the independently normalized Born form-factor OPE and the leading-log BFKL representation. In the conventions already fixed in the [closure theorem](ope-leading-log-closure.md), the result is

\[
\boxed{2u(1-u)\,\mathcal S_{k+1}\mathcal B_k
=\operatorname{rev}\mathcal S_{k+1}\mathcal I[E^k],
\qquad k\ge1.}
\tag{1}
\]

The proof identifies the physical scalar word evolution with the BFKL holomorphic factor, integrates its bilocal variation along the actual Born sewing curve, and fixes the endpoint polynomial using the physical fermion/gluon contour pinches. A naive coordinate finite part misses this last term.

This is a sector result under the stated physical OPE and BFKL representations. It does not establish the original full two-variable all-loop proposition, MPL closure of lower logarithms or higher collinear powers, or the general interchange of a channel discontinuity with discriminant restriction. The proof is exploratory and awaits independent review.

## Independent input

Let \(b=1-u\), \(a=e^{2\sigma}=b/u\), and \(\ell=\log a\). The moments \(\mathcal B_k\) are computed from the scalar, fermion, and gluon Born densities with an insertion of \((\gamma_{\rm tot}/4)^k\). Their spectral definitions and prescribed contours are in [born-lla-transform.md](born-lla-transform.md); their MPL existence at every fixed \(k\) is proved in [ope-leading-log-closure.md](ope-leading-log-closure.md). No finite-coupling terminal CDD ansatz is needed for these highest logarithms.

The independent BFKL input is the [proved word generator](bfkl-lla-symbol-generator.md). In the completed concatenation algebra, put

\[
U=[u],\qquad B=[b],\qquad X=B-U,\qquad Z=U,
\]

\[
Q'=\frac12(Q^2-X^2),\qquad Q(0)=X+2Z=U+B.
\tag{2}
\]

Write \(q_k=\partial_t^kQ(0)\). For the real-line completion

\[
\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s),
\]

the BFKL theorem gives

\[
\mathcal C(q_k)=\operatorname{rev}\mathcal S_{k+1}\mathcal I[E^k].
\tag{3}
\]

These statements concern symbols; concatenation in (2) is not ordinary multiplication of functions. The proof of the BFKL generator, rather than an extrapolation from finite coefficients, is identified in the linked source note.

## Physical unit evolution

For the compact scalar Hamiltonian, [ope-word-hamiltonian.md](ope-word-hamiltonian.md) proves the exact highest-length rule

\[
\mathsf L=\mathsf D+\tfrac12\mathsf M_{U+B},
\qquad \mathsf D(U)=UB,\quad \mathsf D(B)=BU.
\]

Its unit-seed propagator is

\[
\mathscr A(t)=e^{t\mathsf L}1
=e^{tX/2}\left(1-Z\frac{e^{tX}-1}{X}\right)^{-1},
\qquad Q=2\mathscr A'\mathscr A^{-1}.
\tag{4}
\]

The [Riccati/Robin derivation](bfkl-riccati-evolution.md) proves (4) at every order. Let \(a_t(z)\) denote the HPL realization of its word series at argument \(z\). The physical one-body scalar function is \(F_t(\sigma)=\operatorname{sech}\sigma\,a_t((1+e^{2\sigma})^{-1})\) at highest length. Positive-weight periods in other representatives cannot affect the next highest-length integration.

The exact physical scalar Born orbit is the Green convolution

\[
\mathcal B^\phi(t,\sigma)=
-\frac12\int_{\mathbb R}dy\left(e^{-|y|}-\frac12e^{-2|y|}\right)
F_t(\sigma+y/2)F_t(\sigma-y/2).
\tag{5}
\]

It follows from the actual rational relative-rapidity denominator and translation invariance of the one-body energy. The [physical prefactor module](born-prefactor-module.md) and [contour derivation](born-pinch-counterterm.md) record this step independently of the BFKL target.

## Bilocal primitive

Before final shuffle multiplication, define

\[
\mathscr T(t;p,q)=\sum_w Q_w(t)\sum_{w=rs}H_r(p)H_{\operatorname{rev}(s)}(q),
\tag{6}
\]

where the symbol letters of \(H\) are \(X=[(1-z)/z]\), \(Z=[z]\). At \(p=q=u\), its symbol is precisely \(\mathcal C(Q)\).

Varying the independent letter \(Z\) in (2) gives a linear equation with initial value \(2\delta Z\). Its exact solution is

\[
\delta_ZQ=2\mathscr A\,\delta Z\,\operatorname{rev}\mathscr A.
\tag{7}
\]

The bilocal chain rule therefore gives a particularly simple primitive on the physical curve

\[
p=\frac{x}{a+x},\qquad q=\frac1{1+ax},\qquad 0<x<1.
\]

Indeed \(d\log[(1-p)/p]+d\log[(1-q)/q]=0\), so the \(X\)-variation cancels, while \(d\log(pq)=[1/x-1/(x+a)-1/(x+1/a)]dx\). Equation (7) implies

\[
\boxed{d_x\mathscr T
=2a_t(p)a_t(q)
\left[\frac1x-\frac1{x+a}-\frac1{x+1/a}\right]dx.}
\tag{8}
\]

This is an all-order primitive for the required symmetric sewing kernel. The derivation retains both copies until after integration; it does not close an arbitrary diagonal scalar evolution.

## Complete coordinate kernel

The scalar kernel (5), with \(x=e^{-|y|}\), gives

\[
R_\phi=-\frac{4a(x-x^2/2)}{(a+x)(1+ax)}.
\]

The localized pairs are represented by the meromorphic continuation of the growing homogeneous kernels \(+\tfrac12\cosh y\) and \(-\tfrac14\cosh2y\), respectively. Their coordinate finite-part kernels are

\[
R_\psi=\frac{2a(x+x^{-1})}{(a+x)(1+ax)},\qquad
R_F=-\frac{a(x^2+x^{-2})}{(a+x)(1+ax)}.
\]

The difference between these coordinate finite parts and the physical spectral prescriptions is evaluated in the next section; they are not identified prematurely. Their sum obeys the exact rational identity

\[
\boxed{2ub(R_\phi+R_\psi+R_F)
=2\left[\frac1x-\frac1{x+a}-\frac1{x+1/a}\right]
+2ub(1-x^{-2}).}
\tag{9}
\]

At order \(t^k/k!\), the product \(a_t(p)a_t(q)\) has length \(k\). Integrating its polynomial or double-pole part in (9) by parts gives length at most \(k\): the boundary term has that length, and differentiating the pure input lowers length before a new simple integration. The same bound holds for the endpoint finite parts. Therefore only the first term in (9) contributes to length \(k+1\).

Let \(\widetilde{\mathcal B}_k\) denote this coordinate finite-part result. Equation (8) gives, at highest length,

\[
2ub\,\mathcal S_{k+1}\widetilde{\mathcal B}_k
=\mathcal C(q_k)-\mathcal S_{k+1}T_k(\ell),
\tag{10}
\]

where \(T_k\) is the finite part of (6) at \(x=0\). It must not be discarded.

## Endpoint and pinch cancellation

At \(x=0\), the only surviving highest-length words are the two-block words \(U^rB^s\). The [endpoint theorem](bfkl-endpoint-contact.md) proves their coefficients from the Riccati recursion and obtains

\[
T_{2m}=0,\qquad
T_{2m-1}(\ell)=
\frac{(-1)^m2^{2-2m}\ell^{2m}}
{m!(m-1)!(2m-1)}.
\tag{11}
\]

For example, \(T_1=-\ell^2\). This is why a naive coordinate finite part fails even at the first nontrivial moment.

The [physical pinch calculation](born-pinch-counterterm.md) fixes the difference between the two prescriptions. Introduce an auxiliary relative shift \(j\). For \(|\operatorname{Re}j|<1\), the bilateral coordinate convolution equals the spectral integral with rapidities \(r\pm ij/2\). Its coefficientwise Mellin continuation defines the coordinate finite part. The physical fermion and gluon integrals instead use their specified straight or finite-part rapidity contours at \(j=1,2\).

At \(j=1-2\epsilon\), the fermion pinch at \(r=0\) has density \(4/(r^2+\epsilon^2)\) and energy principal part \(-\epsilon/(r^2+\epsilon^2)\). Including the fermion coefficient, its highest-length contact is

\[
C_k(\ell)=\operatorname{FP}_{\epsilon\to0}
\frac{(-\epsilon)^k}{\pi}
\int_{\mathbb R}\frac{e^{2i\ell r}}{(r^2+\epsilon^2)^{k+1}}dr.
\]

For \(k\ge1\), rescaling \(r=\epsilon z\) isolates a convergent beta moment for the finite Fourier coefficient. It gives

\[
C_{2m}=0,\qquad
C_{2m-1}(\ell)=
\frac{(-1)^{m+1}2^{2-2m}\ell^{2m}}
{m!(m-1)!(2m-1)}=-T_{2m-1}(\ell).
\tag{12}
\]

Continuing the contour to \(j=2\) produces two pinches centered at \(r=\pm i/2\). Their density has the opposite sign, while the gluon prefactor is \(-1/4\). With the contour orientations tracked, their total contribution is \(\cosh\ell\,C_k\). Regular terms in the energy lower the Fourier-logarithm degree to at most \(k\); higher density corrections also have lower length or carry positive-weight periods. The companion proof accounts for all crossed poles, rather than inferring the contact from a local model alone.

Consequently the complete prescription difference is

\[
\mathcal S_{k+1}(\widetilde{\mathcal B}_k-\mathcal B_k)
=(1+\cosh\ell)\mathcal S_{k+1}C_k
=\frac{\mathcal S_{k+1}C_k}{2ub}.
\tag{13}
\]

Insert (11)–(13) into (10):

\[
2ub\,\mathcal S_{k+1}\mathcal B_k
=\mathcal C(q_k)-\mathcal S_{k+1}(T_k+C_k)
=\mathcal C(q_k).
\]

Equation (3) now proves (1) for every fixed \(k\ge1\). The zeroth moment is excluded: its framing/contact terms have the same length as the target, and the beta-moment argument is not applicable. The physical normalization and BDS-like conversion at that order remain the separately fixed one-loop input.

## Consequence and remaining scope

At loop \(L=k+1\), the ordinary coefficient of \(v(\log v)^k\) in the connected form-factor OPE is \(2^k\mathcal B_k/k!\). Thus (1) gives

\[
\mathcal S_L(c_L)
=\frac{2^{L-2}}{(L-1)!\,u(1-u)}
\operatorname{rev}\mathcal S_L\mathcal I[E^{L-1}],\qquad L\ge2,
\]

with exactly the normalization of the [Regge boundary criterion](antipodal-regge-boundary.md). This proves its leading-log moment identity directly from the two representations, rather than using the desired duality as input. It also removes the possible extra \(1-2u\) letter from this highest-length coefficient at every order, because the BFKL completion uses only \(u,1-u\).

The calculation is coefficientwise at fixed moment. It neither interchanges an unbounded perturbative sum with an integral nor claims finite-coupling equality of the generating functions. Generic positive \(a\) suffices; physical analyticity and reflection extend the identities through the removable point \(a=1\).

To infer the full original proposition still requires the lower logarithms, higher collinear powers, global physical identification on the simplex, and the complete MPL representation with its boundary periods. The separate issue of transporting an ambient physical cut through the discriminant restriction also remains. No completion of those requirements is claimed here.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/leading-log-sewing.py
```

[leading-log-sewing.json](leading-log-sewing.json) records the exact coordinate-kernel decomposition, local pinch principal parts, and normalization checks. The linked word, boundary, and contour scripts certify their respective steps. The all-order conclusion follows from the displayed word recursion, meromorphic contour argument, and beta/binomial identities; finite tables serve only as implementation checks.
