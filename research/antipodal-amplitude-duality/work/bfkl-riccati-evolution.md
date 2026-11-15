# Riccati form of the BFKL evolution

The holomorphic factor in the proved BFKL word generator is exactly the unit-seed evolution of the physical pure-symbol scalar Hamiltonian. Its normalized word evolution satisfies a noncommutative Riccati equation and a linear Robin problem. This identifies one of the required physical evolution operators at all orders; it does not yet identify the complete Born rational-prefactor seed and its boundary terms with the BFKL completion.

The multiplication throughout this note is **word concatenation**, unless a shuffle is explicitly written. In particular, the inverse of a word series is not ordinary division of MPL functions. This distinction is essential when using the result as a physical intertwiner.

## Physical word operator

Use \(U=[u]\), \(B=[1-u]\), and define

\[
S=U+B,\qquad X=B-U,\qquad Z=U.
\]

The [physical top-symbol integration](ope-word-hamiltonian.md) gives

\[
\mathsf L=\mathsf D+\frac12\mathsf M_S,
\qquad \mathsf D(U)=UB,\quad\mathsf D(B)=BU,
\tag{1}
\]

where \(\mathsf D\) is extended as a concatenation derivation and \(\mathsf M_S\) prepends \(S\). Its action is the highest-length part of the compact scalar kernel, not a guessed fit to physical loop coefficients.

The covariant derivation

\[
\nabla=\mathsf D+\tfrac12\operatorname{ad}_S
\]

satisfies

\[
\nabla X=0,\qquad \nabla S=\frac{S^2-X^2}{2}.
\tag{2}
\]

Both identities follow by expanding \(U,B\). Also, for left concatenation by an arbitrary word series \(f\),

\[
[\mathsf L,\mathsf M_f]=\mathsf M_{\nabla f}.
\tag{3}
\]

Therefore \(Q(t)=e^{t\nabla}S\) is characterized uniquely as a formal series by

\[
\boxed{Q'(t)=\frac{Q(t)^2-X^2}{2},\qquad Q(0)=S.}
\tag{4}
\]

The ordinary Taylor coefficients satisfy

\[
Q_{n+1}=\frac1{2(n+1)}
\left(\sum_{j=0}^nQ_jQ_{n-j}-\delta_{n0}X^2\right).
\tag{5}
\]

Equation (4), rather than a finite list of coefficients, is the all-order characterization.

## Exact holomorphic factor

Let

\[
A(t)=e^{t\mathsf L}1,
\qquad
F_R(t)=\cosh(tX/2)-S\frac{\sinh(tX/2)}X.
\tag{6}
\]

The apparent division by \(X\) denotes the formal series \(t/2+t^3X^2/48+\cdots\). There is no inverse letter. The right Robin problem is

\[
F_R''=\frac14F_RX^2,\qquad
F_R(0)=1,\qquad F_R'(0)=-S/2.
\tag{7}
\]

Using (2) in (6) gives \(\nabla F_R=F_R'+SF_R/2\), hence

\[
\mathsf D F_R=F_R'+F_RS/2.
\]

For its two-sided formal inverse, this implies

\[
\mathsf D(F_R^{-1})=(F_R^{-1})'-S F_R^{-1}/2.
\]

The inverse therefore obeys the same initial-value problem as \(A\). Consequently

\[
\boxed{A(t)=F_R(t)^{-1}
=e^{tX/2}\left(1-Z\frac{e^{tX}-1}{X}\right)^{-1}.}
\tag{8}
\]

The ordering in (8) matters. The factorization is \(F_R=(1-ZD)e^{-tX/2}\), where \(D=(e^{tX}-1)/X\). This is precisely the holomorphic factor of the [proved BFKL generator](bfkl-lla-symbol-generator.md).

Equation (3) gives \(e^{t\mathsf L}S=Q(t)A(t)\). On the other hand, differentiating the unit orbit gives \(A'=e^{t\mathsf L}(S/2)\). Thus

\[
\boxed{Q(t)=2A'(t)A(t)^{-1}
=\bigl(e^{t\mathsf L}S\bigr)\bigl(e^{t\mathsf L}1\bigr)^{-1}.}
\tag{9}
\]

Substitution of (8) into (9) recovers

\[
Q=X+2e^{tX/2}(1-ZD)^{-1}Ze^{tX/2}.
\]

This proves the operator identification without assuming the physical leading-log equality. The full physical scalar contribution has a two-coordinate rational-prefactor seed rather than the unit seed of (8); the localized fermion and gluon terms remain part of that comparison.

The involution \(U\leftrightarrow B\) fixes \(S\) and sends \(X\mapsto-X\). It preserves (4), so \(Q\) is invariant at every order. Word reversal also preserves (4) and its initial condition, proving that \(Q\) is palindromic. Neither statement makes its completed real-line symbol palindromic.

## Fixed-interval resolvent

There is a functional realization of (8) on a fixed auxiliary interval. Let \(F_t(x)\) be a word-valued function on \(-1\le x\le1\) satisfying

\[
F_t(x)=1+\frac t2\left[
U\int_x^1F_t(y)dy+B\int_{-1}^xF_t(y)dy\right].
\tag{10}
\]

Differentiation yields \(\partial_xF_t=tXF_t/2\), so \(F_t(x)=e^{txX/2}F_t(0)\). Substitution into (10) at zero gives

\[
\left[e^{-tX/2}-2Z\frac{\sinh(tX/2)}X\right]F_t(0)=1.
\]

The bracket equals \(F_R\), and hence \(F_t(0)=A(t)\). Thus the target factor is also the resolvent of a rank-one-plus-Volterra integral operator on a fixed interval. This is a concrete functional boundary problem, not just a recurrence for formal coefficients.

Equivalently, the coefficient of a length-\(n\) word in \(A\) is the probability of its ascent/descent pattern for \(n\) independent uniform variables in \([-1,1]\), starting at zero. For a letter \(U\), integrate the next variable above the current one; for \(B\), below it. The common density contributes \(2^{-n}\). This follows directly by iterating (10), and explains positivity and normalization of the unit-orbit coefficients. It is an auxiliary integral representation, not a proposed physical probability interpretation of the form factor.

## Two-copy completion

The scalar target requires the completion \(C(w)=\sum_{w=pq}p\shuffle\operatorname{rev}q\). The [bilocal calculation](bfkl-bilocal-completion.md) retains the two factors before the final shuffle and proves the exact closed formula

\[
\mathbb B(Q)=X_L+X_R
+2(J_L+J_R)\frac{X_Le^{tX_L/2}-X_Re^{tX_R/2}}{X_L-X_R}
+2J_LJ_R\frac{e^{tX_L}-e^{tX_R}}{X_L-X_R},
\tag{11}
\]

where \(J=A(t)Z\). The divided differences are formal regular series; no inverse of \(X_L-X_R\) is required.

After the final shuffle, (11) has a useful Volterra sewing form. Define

\[
\mathcal G_a(P,R)=\int_0^a
\bigl(Pe^{sX}\bigr)\shuffle
\bigl(Re^{(a-s)X}\bigr)\,ds.
\]

Then

\[
\boxed{C(Q(t))=2X+
4\left.\partial_a\mathcal G_a(J_t,1)\right|_{a=t/2}
+2\mathcal G_t(J_t,J_t).}
\tag{12}
\]

The derivative holds \(J_t\) fixed. Every coefficient involves only an ordinary polynomial integral in the auxiliary time. Equation (12) expresses the BFKL target using two copies of the actual physical pure-symbol unit propagator and free \(X\)-boundary channels. It provides a specific Duhamel-type sewing to compare with the physical Born Green convolution and its four rational channels.

Completion must still be applied after this two-copy structure is retained. The bilocal note supplies an explicit palindromic kernel witness showing that generic completed data do not determine the quadratic Riccati term. Thus replacing (11) by a scalar Riccati equation on \(C(Q)\) would discard necessary endpoint information.

## Universal sewing primitive

The same structure gives a direct primitive for the kernel encountered in the physical relative-coordinate convolution. For a free variation of \(Z\) at fixed \(X\), the resolvent identity implies

\[
\boxed{\delta_ZQ=2A(t)\,\delta Z\,\operatorname{rev}A(t).}
\tag{13}
\]

Indeed, if \(H=(1-ZD)^{-1}Z\), then \(\delta H=(1-ZD)^{-1}\delta Z(1-DZ)^{-1}\). Multiplying by the two outside exponentials proves (13). This is a noncommutative Fréchet derivative: the variation remains between its two ordered factors.

For a word \(w=a_1\cdots a_n\), define its bilocal letter derivative by

\[
\mathfrak D_a w=\sum_{j:a_j=a}
a_1\cdots a_{j-1}\otimes\operatorname{rev}(a_{j+1}\cdots a_n).
\]

Let \(\mathcal T_t(p,q)\) evaluate \(\mathbb B(Q)\) in two independent symbol-order hyperlogarithm lifts, so a last-letter derivative removes the corresponding final tensor letter. Differentiating its first factor or its second factor selects the same free-letter split. Consequently, at maximal iterated length,

\[
d\mathcal T_t=
\langle\mathfrak D_XQ\rangle_{p,q}\,[dX(p)+dX(q)]
+\langle\mathfrak D_ZQ\rangle_{p,q}\,[dZ(p)+dZ(q)].
\tag{14}
\]

Reversing the right factor in (13) gives \(\mathfrak D_ZQ=2A\otimes A\). If \(a_t\) denotes the corresponding one-variable unit lift, its contribution in (14) is therefore \(2a_t(p)a_t(q)\).

On the physical sewing path, put \(a=e^{2\sigma}\) and

\[
p=\frac{x}{a+x},\qquad q=\frac1{1+ax}.
\]

Their logarithmic coordinates obey

\[
X(p)=\log a-\log x,\qquad X(q)=\log a+\log x,
\]

so \(d_x[X(p)+X(q)]=0\). Since \(Z(p)=\log p\) and \(Z(q)=\log q\), equation (14) reduces to

\[
\boxed{
\frac{d\mathcal T_t(p,q)}{dx}
\ \widehat{=}\ 2a_t(p)a_t(q)
\left[\frac1x-\frac1{x+a}-\frac1{x+1/a}\right].}
\tag{15}
\]

The hat retains the maximal-length meaning; positive-weight boundary constants are not supplied by the word generator. Equation (15) is an all-order chain-rule identity, not a finite fit. It gives a universal primitive for a concrete physical sewing kernel once the rational prefactors and localized species have been combined into that kernel.

At \(x=1\), both arguments are \(u=1/(1+a)\), so the endpoint is the completed target. At \(x=0\), the two arguments approach different boundary points, \(p=0\) and \(q=1\). Their common regulated finite part and the physical spectral prescription must be matched explicitly. A naive assignment of zero to this lower endpoint is not part of (15). Thus the primitive locates, rather than silently removes, the remaining boundary normalization.

The [complete leading-log sewing proof](leading-log-sewing.md) supplies that matching: the endpoint polynomial is exactly canceled by the physical fermion/gluon pinch correction at every positive moment. The unit-propagator and primitive identities here are independent inputs to that proof, not assumptions of the desired physical equality.

## Check and remaining identification

[bfkl-riccati-evolution.py](bfkl-riccati-evolution.py) verifies the new realizations through degree six with exact free-word arithmetic: the two-sided Robin inverse, covariant flow, logarithmic derivative, reflections, free \(Z\) derivative, and equality with the existing completed BFKL generator. It also checks the rational sewing chain rule exactly. These finite checks validate the implementation; the all-order claims follow from the displayed derivations. The record is [bfkl-riccati-evolution.json](bfkl-riccati-evolution.json).

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-riccati-evolution.py
```

The remaining physical step is to transport the full two-coordinate Born seed, rational prefactors, and localized boundary terms into (11) or (12). Equal channel counts, the unit-seed identity, or generic diagonal restriction do not establish that map. No all-loop antipodal identity for the complete observable is claimed here.
