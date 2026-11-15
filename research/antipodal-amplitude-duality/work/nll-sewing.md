# Conditional next-log antipodal sewing

The first-power next-to-leading-logarithmic symbol identity holds at every fixed moment under the explicit NLL terminal representation:

\[
\boxed{u(1-u)\,\mathcal S_{k+3}(C_k+kD_{k-1})
=\operatorname{rev}\mathcal S_{k+3}
\mathcal I[\Phi_1E^k+kE_1E^{k-1}],\qquad k\ge0.}
\tag{0}
\]

Both second terms are absent at \(k=0\). This note derives the complete coordinate sewing algebra from the source insertion. The [endpoint theorem](nll-endpoint.md) and [pinch theorem](nll-pinch.md) separately prove that both combined finite terms vanish at every order, completing the passage to the prescribed moments. The result is exploratory and awaits independent review.

The qualification is substantive: the scalar NLO terminal coefficient is calibrated to independent two-loop data within a bounded ansatz, and the localized delta terminals and mixed-sheet completeness remain physical assumptions. Equation (0) does not settle the full two-variable all-loop proposition or the general interchange of the amplitude cut with discriminant restriction.

Use the [physical NLL input](ff-nll-input.md), whose terminal assumptions remain explicit there, and the [leading-log sewing curve](leading-log-sewing.md). Write

\[
b=1-u,\qquad a=b/u=e^{2\sigma},\qquad \ell=\log a,
\]

\[
U=[u],\quad B=[b],\quad X=B-U,\quad S=U+B,
\qquad Q'=\tfrac12(Q^2-X^2),\quad Q(0)=S.
\]

All products below are concatenation unless a shuffle is displayed. Let \(A=e^{t\mathsf L_0}1\), and let \(H_w(z)\) have symbol \(w\) in last-letter differential order. The bilocal completion of a word series \(W\) is

\[
T_W(p,q)=\sum_w W_w\sum_{w=rs}H_r(p)H_{\operatorname{rev}s}(q).
\]

On

\[
p=\frac{x}{a+x},\qquad q=\frac1{1+ax},\qquad
K=\frac1x-\frac1{x+a}-\frac1{x+1/a},
\]

the sum of the two \(X\) differentials vanishes. The ordinary spatial coordinate is constant along the curve: \(X(p)+X(q)=2\ell\).

## Spectral insertion

Let \(D=\partial_r+\partial_s\) on the scalar pair and \(D=\partial_r\) on either localized pair. The primary input gives

\[
P_1\rho_0=2D\rho_0,
\]

\[
\rho_0(b+H_0^2)
=\frac12D^2\rho_0-\frac{\pi^2}3\rho_0
+\delta_{\phi}\frac{3\pi^2}4
\bigl(\tanh\pi r-\tanh\pi s\bigr)^2\rho_0.
\tag{1}
\]

The maximal-length energy correction is \(H_1=\tfrac12D^2H_0\), after omitting the explicit positive-weight-period terms. Thus the NLL source splits into four operations: \(-H_0^2\), the universal density and momentum derivative, the scalar thermal difference, and the two-loop energy insertion.

The \(-H_0^2\) term is minus the second moment derivative of the leading-log integral. In the normalization \(ub\,\mathcal N\), its coordinate word primitive is

\[
-\frac12Q''.
\tag{2}
\]

Its moment index is at least two, so the previously fixed leading-log normalization applies. Its coordinate endpoint is retained until all four NLL pieces have been combined. Using the physical leading-log identity for this piece while subtracting the full NLL endpoint a second time would mix the two prescriptions.

## Evolved Fourier derivative

The physical scalar word operator obeys

\[
\mathsf L_0(Xw)=X\mathsf L_0(w).
\tag{3}
\]

Indeed \(\mathsf D_0X=[X,S]/2\), which cancels the commutator of left multiplication by \(S/2\) with left multiplication by \(X\). Consequently

\[
e^{t\mathsf L_0}X=XA,\qquad
e^{t\mathsf L_0}(X\shuffle X)=2X^2A.
\tag{4}
\]

This is also the specialization of the shuffle commutator hierarchy to the unit seed. It must not be confused with \(X\shuffle A\).

Set

\[
A_z=H_A(z),\qquad B_z=H_{XA}(z),\qquad C_z=H_{X^2A}(z).
\]

Fourier transforming the first and second rapidity derivatives of the scalar density gives \(-iB_z\) and \(-2C_z\), after division by the scalar \(\operatorname{sech}\) prefactor. The universal density-plus-momentum insertion in (1) therefore becomes

\[
-(C_pA_q+A_pC_q+B_pB_q)
+\ell(B_pA_q+A_pB_q).
\tag{5}
\]

The scalar-only extra term becomes

\[
-\frac34(C_pA_q-2B_pB_q+A_pC_q).
\tag{6}
\]

The explicitly period-valued term omitted in (6) has shorter iterated length. Equations (5) and (6) are spectral Fourier identities, rather than fitted word formulas.

## Universal primitive

The variation \(\delta_ZQ=2A\,\delta Z\,\operatorname{rev}A\), with \(Z=U\), gives the bilocal primitives of each product in (5). The complete rational Born kernel has logarithmic part \(K/(ub)\); its remaining polynomial and double-pole terms lower the maximal iterated length by integration by parts.

At the diagonal, multiplication by the ordinary \(\ell\) is shuffle multiplication by \(X\). The completion map obeys \(\mathcal C(X)=2X\), so moving this multiplication **before** completion introduces a factor \(1/2\). The universal primitive is therefore

\[
P_{\rm univ}=
\frac12\left[-X^2Q-XQX-QX^2
+\frac12X\shuffle(XQ+QX)\right].
\tag{7}
\]

Define the concatenation derivation \(E_X\) by

\[
E_X(U)=UX,\qquad E_X(B)=BX.
\]

Shuffle multiplication by a single \(X\) is \(E_X+\operatorname{left}X\). Substituting in (7) yields

\[
P_{\rm univ}=\frac14\{X,R\},\qquad R=E_XQ-QX.
\tag{8}
\]

The Riccati equation implies

\[
R'=\frac12(QR+RQ)+\frac12(QXQ-X^3),\qquad R(0)=0.
\]

The forcing term itself solves the homogeneous linearized equation, so uniqueness of formal power-series solutions proves

\[
R=\frac t2(QXQ-X^3),
\qquad
\boxed{P_{\rm univ}=\frac t8
(XQXQ+QXQX-2X^4).}
\tag{9}
\]

In particular, the universal insertion vanishes at \(t=0\), as it must from direct spectral integration by parts.

## Energy and scalar impact

The two-loop pure scalar energy is the negative second member of the commuting word hierarchy. Its independent flow obeys

\[
\partial_{t_2}Q=\frac12(QX^2Q-X^4).
\]

Inserting it once at moment time \(t\) gives the coordinate primitive

\[
P_{\rm energy}=-\frac t4(QX^2Q-X^4).
\tag{10}
\]

For the scalar thermal term, variation of \([X,[X,Q]]\) gives exactly twice the bracket in (6). Thus its primitive with the complete logarithmic kernel is

\[
P_{\rm scalar}=-\frac38[X,[X,Q]].
\tag{11}
\]

The replacement of the scalar kernel by the complete kernel has a physical interpretation but requires its contact correction. In the meromorphic paired family \(r=q+ij/2\), \(s=q-ij/2\), the thermal difference in (1) vanishes at \(j=1,2\), by the imaginary period of \(\tanh\). Thus its physical localized-pair insertion is zero. The corresponding coordinate finite parts can still carry pinch terms. This is exactly the extra contour contribution that (11) requires; it has not been set to zero.

Combining (9) and (10), the \(X^4\) terms cancel. Equations (2) and (11) give

\[
\boxed{P_{\rm sew}=
-\frac12Q''-\frac38[X,[X,Q]]
+\frac t8(XQXQ+QXQX-2QX^2Q).}
\tag{12}
\]

This is precisely the [independent BFKL NLL generator](bfkl-nll-symbol-generator.json). The identification follows from the source derivatives and Riccati algebra, with no loop-dependent fitted coefficient.

## Zeroth scalar impact integral

At \(t=0\), (6) can be integrated directly without replacing the scalar kernel. It is

\[
\mathcal E_0=\int_0^1R_\phi(x)
\left(\frac34\ell^2-\frac94\log^2x\right)dx
\quad\text{modulo shorter length},
\]

\[
R_\phi=2+\frac{A_a}{x+a}+\frac{B_a}{x+1/a},\qquad
A_a=-\frac{2a^2(a+2)}{a^2-1},\quad
B_a=\frac{2(2a+1)}{a(a^2-1)}.
\]

The exact residue sum is

\[
A_a+B_a=-\frac{2(a+1)^2}{a}=-\frac2{ub}.
\tag{13}
\]

Using \(\int_0^1\log^2x\,dx/(x+c)=-2\operatorname{Li}_3(-1/c)\) and the real-negative trilogarithm inversion formula, the cubic logarithms cancel. Since \(\mathcal S_3\operatorname{Li}_3(-a)=UXX\), the result is

\[
\mathcal S_3\mathcal E_0
=\frac32(A_a+B_a)(2UXX-XUX-XXU).
\]

Direct completion gives

\[
\mathcal C([X,[X,S]])=8(2UXX-XUX-XXU),
\]

and therefore

\[
\boxed{ub\,\mathcal S_3\mathcal E_0
=-\frac38\mathcal C([X,[X,S]]).}
\tag{14}
\]

The completion here is deconcatenation followed by shuffle and reversal; a concatenation Lie polynomial is not primitive for that coproduct. Equation (14) proves the zeroth impact insertion analytically. The full physical two-loop comparison, including its constants and contour, is recorded independently with the source input.

## Endpoint and contour

The new scalar thermal difference, density derivatives, and two-loop energy generate higher pinch poles. Their combined contact has now been calculated directly in [nll-pinch.md](nll-pinch.md). Near each transported pole cluster, its maximal-length integrand is

\[
\epsilon\partial_\epsilon a_k-\partial_q(qa_k),\qquad
a_k=\frac{(-\epsilon)^ke^{2i\ell q}}{(q^2+\epsilon^2)^{k+2}}.
\]

The total \(q\)-derivative has zero integral or residue. The remaining Euler derivative has zero Laurent finite part. Analytic corrections have length at most \(k+2\), below the required \(k+3\). This proves zero maximal-length coordinate-to-physical contact for the complete NLL insertion, including the two gluon clusters; it does not assert zero contact for its individual pieces.

Independently, [nll-endpoint.md](nll-endpoint.md) reduces the endpoint to the \(U^aB^b\) coefficients of \(P\). A two-by-two quotient gives those coefficients exactly, and a binomial identity proves

\[
\operatorname{FP}_{x=0}T_{\partial_t^kP(0)}=0
\qquad(k\ge0).
\]

Thus (12) has neither a surviving maximal-length endpoint nor a missing contour contact. Combining it with the independently derived BFKL generator proves (0). The identity removes the candidate extra \(1-2u\) letter from the maximal-length NLL coefficient within the stated representation; the broader conditional MPL theorem does not by itself remove that letter from other logarithmic degrees.

The rational-kernel argument and all formal series statements are coefficientwise at fixed moment. They do not exchange an infinite perturbative sum with a spectral integral. The terminal assumptions of the NLL source and the separate physical cut/restriction issue also remain.

```sh
uv run --with sympy research/antipodal-amplitude-duality/work/nll-sewing.py
```

[nll-sewing.json](nll-sewing.json) records the exact scalar residue identity and the word-algebra checks through ordinary moment degree five. These bounded checks verify implementation; the all-order algebra follows from (3), the linearized Riccati equation, and the source decomposition.
