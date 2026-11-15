# Reversed real-line BFKL symbol generator

The proved Pennington formula gives an explicit all-order noncommutative generating series for the reversed maximal symbols of the real-line BFKL moments. Combining it with the real-line single-valued completion produces a recurrence which removes either end of a word. No fit to finitely many loop orders is needed.

This is an all-order result for the leading-logarithm Regge sector of the BFKL representation. It supplies a definite target for a Born form-factor spectral identity. It does not establish that spectral identity or the full antipodal proposition.

## Formal BFKL series

Let \(X=x_0\), \(Z=x_1\) be noncommuting HPL word labels, with concatenation as multiplication. Define

\[
D(t)=\frac{e^{tX}-1}{X}
:=\sum_{k\ge1}\frac{t^kX^{k-1}}{k!}.
\]

The quotient is a formal power series and does not require an inverse letter. Put

\[
\boxed{
Q(t)=X+2e^{tX/2}\bigl(1-ZD(t)\bigr)^{-1}Z e^{tX/2}.
}
\tag{1}
\]

At maximal weight, the coefficient of \(t^n\) in (1), with each word replaced by its SVHPL at argument \(-z\), is \(\mathcal I_z[E^n]/n!\). Here \(\mathcal I,E\) have exactly the normalization in [bfkl-real-line-kernel.md](bfkl-real-line-kernel.md).

To derive (1), set all positive-weight zeta coefficients to zero in the proved formula of [Broedel–Sprenger, arXiv:1512.04963v1, §6, equations (6.1)–(6.14)](https://arxiv.org/html/1512.04963v1#S6). Its two factors reduce to

\[
\mathcal X=e^{tX/2}(1-ZD(t))^{-1},\qquad
\mathcal Z^{\rm MHV}=\frac t2 Z e^{tX/2}.
\]

The coefficient of \(t^L\) in

\[
\mathcal X\mathcal Z^{\rm MHV}-tZ/2
\]

is \(g_{L-1}^{(L)}=\mathcal I[E^{L-1}]/[4(L-1)!]\), for \(L\ge2\). Restoring the auxiliary \(n=0\) moment, whose SVHPL representative is \(X+2Z\), gives (1). Positive-weight zetas multiply shorter SVHPLs and have zero symbol of length \(n+1\); removing them is therefore exact for the quantity being generated. It is not a prescription for the complete function.

## Real-line completion and reversal

On the boundary line \(z=b/u\), \(b=1-u\), define the physical logarithmic letters

\[
A=[u],\qquad B=[b].
\]

The HPL argument is \(\xi=-z=-b/u\). At weight one,

\[
\mathcal S(H_0(\xi))=B-A,
\qquad
\mathcal S(H_1(\xi))=A.
\tag{2}
\]

Thus the linear letter map is \(X\mapsto B-A\), \(Z\mapsto A\). This uses \(H_1(\xi)=-\log(1-\xi)\); the minus sign is already included in (2).

For a word \(w\), let

\[
\boxed{
C(w)=\sum_{w=pq}p\shuffle\operatorname{rev}(q).
}
\tag{3}
\]

The sum includes the two empty-factor decompositions. The shuffle carries multiplicities. At maximal symbol, the single-valued function has the real-line decomposition

\[
\mathcal L_w(\xi,\xi)
\ \widehat{=}\ \sum_{w=pq}H_p(\xi)H_{\operatorname{rev}(q)}(\xi).
\tag{4}
\]

Equation (4) follows from the single-valued generating product; its associator corrections carry positive-weight zetas. Equivalently, [Broedel–Sprenger equations (2.19)–(2.20)](https://arxiv.org/html/1512.04963v1#S2) identify the right and left differential alphabets modulo those corrections. Since \(\mathcal S(H_w)\) has the reverse of the HPL index order, reversing the symbol of (4) gives precisely (3), followed by (2).

The requested all-order series is consequently

\[
\boxed{
K(t):=
\sum_{n\ge0}\frac{t^n}{n!}
\operatorname{rev}\mathcal S_{n+1}\bigl(\mathcal I_{b/u}[E^n]\bigr)
=\left.C\bigl(Q(t)\bigr)\right|_{X=B-A,\;Z=A}.
}
\tag{5}
\]

The map \(C\) is applied linearly to the complete concatenation series. It must not be replaced by the substitution \(X\mapsto2X\), \(Z\mapsto2Z\) in a noncommutative word. Such a substitution would reproduce only the commutative image and lose the relevant order information.

## Two-end recurrence

The completion has a useful equivalent recursion:

\[
C(\varnothing)=\varnothing,
\qquad
C(a_1\cdots a_k)
=a_1C(a_2\cdots a_k)+a_kC(a_1\cdots a_{k-1}).
\tag{6}
\]

Here \(\varnothing\) denotes the unit empty word. Every nonempty shuffle in (3) begins with either the first letter of \(p\) or the first letter of \(\operatorname{rev}(q)\), which are respectively the left or right end of the original word. Removing that first output letter partitions the sum into the two terms in (6). This proves the recurrence at arbitrary length. For a single letter it correctly gives \(C(a)=2a\).

The coefficients of (1) also have a direct recurrence. Write

\[
H(t)=(1-ZD(t))^{-1}Z=\sum_{n\ge0}t^nH_n.
\]

Then

\[
H_0=Z,\qquad
H_n=Z\sum_{k=1}^n\frac{X^{k-1}}{k!}H_{n-k},
\tag{7}
\]

and

\[
Q_0=X+2Z,\qquad
Q_n=2\sum_{r+s+j=n}\frac{X^r H_j X^s}{2^{r+s}r!s!}\quad(n\ge1).
\tag{8}
\]

Equations (2), (6)–(8) determine \(K_n=[t^n]K(t)\) using only exact rational arithmetic and finite word operations. The closed form (1) is invariant under word reversal: use \((1-ZD)^{-1}Z=Z(1-DZ)^{-1}\). This supplies a structural implementation check, not an extra physical assumption.

The first two coefficients fix the normalization,

\[
K_0=2(A+B),\qquad K_1=4(A\otimes B+B\otimes A).
\]

They correspond respectively to \(\mathcal I[1]=2\log(ub)\) and \(\mathcal I[E]=4\log u\log b\), with no change of coupling or angular signature.

## Cut normalization

Let \(Y=\log(1-\hat v)\) be the large Regge logarithm and let \(D_L\) denote the first-entry tail with the clockwise normalization used in [the real-line kernel note](bfkl-real-line-kernel.md). Its leading-logarithm symbol, if the stated physical cut-to-restricted-tail identification holds, obeys

\[
\boxed{
\operatorname{rev}\mathcal S_{2L-1}(D_L^{\rm LLA})
=-2^{L-2}\,
\mathcal S_{L-1}(Y^{L-1})\shuffle K_{L-1}.
}
\tag{9}
\]

The factorial is already contained in \(K_{L-1}\). The factor \(2^{L-2}\) comes from \(a=2g^2\) and the BFKL normalization. No minus sign from the Hopf antipode has been inserted: (5) and (9) use unsigned word reversal, as required when relating the relevant tails in the main problem. An odd-weight Hopf antipode would add an extra minus sign.

The [Born sewing theorem](leading-log-sewing.md) now proves the corresponding highest-length moment identity for every positive moment, including its physical endpoint correction. This establishes the leading-log boundary-sector mechanism under the stated representations. Subleading Regge logarithms, power corrections, the analytic restriction issue, and the generic all-loop identity remain open.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-lla-symbol-generator.py [--degree <n>]
```

[bfkl-lla-symbol-generator.py](bfkl-lla-symbol-generator.py) implements the recurrences. The default [JSON record](bfkl-lla-symbol-generator.json) contains degrees zero through four as reusable exact tensors, with coefficients normalized as in (5). These tensors are generated from the proved all-order series; they are not a finite-loop fit or an additional independent amplitude check.
