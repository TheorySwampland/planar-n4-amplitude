# NLL pinch cancellation

The complete next-to-leading-logarithmic insertion has **zero maximal-length contact** between the meromorphic coordinate sewing and the physical localized pair prescription, at every fixed moment \(k\ge0\). Its individual density, momentum, scalar thermal, and energy terms need not have zero contact. Their sum is essential.

The local proof is a total-derivative identity, rather than an inference from low moments. The [independent endpoint calculation](nll-endpoint.md) proves that the combined word primitive also has zero finite endpoint. Together these results close the contour step of the [NLL sewing algebra](nll-sewing.md), within the explicitly conditional terminal representation of [ff-nll-input.md](ff-nll-input.md). This is not an independently established all-loop theorem for the full QFT observables.

## Continued family

Use exactly the meromorphic Born pair family and pole-preserving contour established in [born-pinch-counterterm.md](born-pinch-counterterm.md):

\[
r=q+ij/2,\qquad s=q-ij/2,\qquad
\mu_j(q)=\frac{4\pi^2}
{\cosh\pi(q+ij/2)\cosh\pi(q-ij/2)},
\]

\[
e_j(q)=h(r)+h(s),\qquad
h(r)=\frac12[\psi(\tfrac12+ir)+\psi(\tfrac12-ir)-2\psi(1)].
\]

The Fourier phase is \(e^{2i\ell q}\), with \(\ell=\log[(1-u)/u]=2\sigma\). The fermion coefficient of this family is \(1/2\) at \(j=1\), and the gluon coefficient is \(-1/4\) at \(j=2\). All statements are coefficientwise in the formal moment time.

Continue the **full scalar NLL source** in this family:

\[
b_j=-e_j^2+\frac{\mu_j''}{2\mu_j}-\frac{\pi^2}{3}
+\frac{3\pi^2}{4}\bigl(\tanh\pi r-\tanh\pi s\bigr)^2,
\]

\[
P_{1,j}=2\frac{\mu_j'}{\mu_j},\qquad
H_{1,j}=\frac12e_j''-\frac{\pi^2}{3}e_j-6\zeta_3,
\tag{1}
\]

where primes here mean \(q\)-derivatives. The scalar derivative \(D_+=\partial_r+\partial_s\) becomes exactly \(\partial_q\) on this family. At the physical integer values \(j=1,2\), the two hyperbolic tangents agree, so the extra scalar term vanishes. Also the digamma recurrence gives the physical localized energy, and hence its two-loop derivative correction. Equation (1) therefore restricts to the actual conditional NLL insertion in both localized channels; it does not alter their physical density.

For \(|\operatorname{Re}j|<1\), the Fourier convolution and source derivative identities hold on ordinary convergent contours. At fixed moment their meromorphic continuation gives the coordinate finite part. The same contour transport as in the Born proof is then required to compare it with the fixed-integer physical prescription. Derivatives and the thermal insertion introduce no new pole location; they raise the orders at the existing thermal and digamma poles.

The \(k\)-th NLL moment of this family is the integral of

\[
\mu_j e^{2i\ell q}e_j^k
\left(b_j+\frac{i\ell}{2}P_{1,j}
+k\frac{H_{1,j}}{e_j}\right).
\tag{2}
\]

For \(k=0\), the last term means zero before any division by \(e_j\). Formula (2) retains all four operations used in the word primitive, including \(-e_j^2\).

## Homogeneous local insertion

At the fermion pinch put \(j=1-2\epsilon\), \(\epsilon>0\), and \(d=q^2+\epsilon^2\). The known local expansions are

\[
\mu_j=\frac4d(1+O(q^2,\epsilon^2)),\qquad
e_j=-\frac{\epsilon}{d}+\text{analytic remainder},
\]

\[
\pi\tanh\pi r=\frac1{q-i\epsilon}+\text{analytic remainder},
\qquad
\pi\tanh\pi s=\frac1{q+i\epsilon}+\text{analytic remainder}.
\]

In particular

\[
\pi^2(\tanh\pi r-\tanh\pi s)^2
=-\frac{4\epsilon^2}{d^2}+\text{shorter contribution}.
\]

The leading homogeneous terms of (1), after discarding explicit positive-weight periods, are therefore

\[
b_{\rm p}=\frac{3q^2-5\epsilon^2}{d^2},\qquad
P_{1,\rm p}=-\frac{4q}{d},\qquad
H_{1,\rm p}=\frac{\epsilon(\epsilon^2-3q^2)}{d^3}.
\tag{3}
\]

The \(-5\epsilon^2\) in \(b_{\rm p}\) contains contributions from \(-e^2\), the second density derivative, and the scalar thermal difference. Omitting any of them changes the contact.

Including the fermion coefficient \(1/2\) and the measure \(dq/(2\pi)\), the maximal-length candidate contact is

\[
\frac1\pi\operatorname{FP}_{\epsilon\to0}\int_{\mathbb R}
(-\epsilon)^ke^{2i\ell q}
\left[
\frac{(3k+3)q^2-(k+5)\epsilon^2}{d^{k+3}}
-\frac{2i\ell q}{d^{k+2}}
\right]dq.
\tag{4}
\]

The first bracket has homogeneity \(-k-4\) before \(dq\), and its finite Fourier coefficient has degree at most \(k+3\) in \(\ell\). The explicit \(\ell\) in the momentum term gives the same bound.

## Exact total derivative

Set

\[
a_k(q,\epsilon,\ell)=
\frac{(-\epsilon)^ke^{2i\ell q}}{(q^2+\epsilon^2)^{k+2}}.
\]

Direct differentiation gives the pointwise identity

\[
\boxed{
(-\epsilon)^ke^{2i\ell q}
\left[
\frac{(3k+3)q^2-(k+5)\epsilon^2}{d^{k+3}}
-\frac{2i\ell q}{d^{k+2}}
\right]
=\epsilon\partial_\epsilon a_k-\partial_q(qa_k).
}
\tag{5}
\]

The \(q\)-derivative integrates to zero on the real line: \(qa_k\) decays as \(q^{-2k-3}\) for real \(\ell\). Consequently (4) equals

\[
\operatorname{FP}_{\epsilon\to0}\epsilon\partial_\epsilon A_k,
\qquad
A_k=\frac{(-\epsilon)^k}{\pi}\int_{\mathbb R}
\frac{e^{2i\ell q}}{(q^2+\epsilon^2)^{k+2}}dq.
\tag{6}
\]

For \(\ell>0\), \(A_k\) is obtained by differentiating \(e^{-2\epsilon\ell}/\epsilon\) with respect to \(\epsilon^2\). It has an ordinary Laurent expansion in \(\epsilon\), with no \(\log\epsilon\). The Euler derivative \(\epsilon\partial_\epsilon\) annihilates its constant coefficient. Thus

\[
\boxed{\operatorname{FP}_{\epsilon\to0}\epsilon\partial_\epsilon A_k=0
\qquad\text{for every }k\ge0.}
\tag{7}
\]

No even/odd moment exception is needed. Reflection extends the result to \(\ell<0\), and the regular limit covers \(\ell=0\).

This cancellation concerns the meromorphic-continuation contact. The separate fixed-integer fermion contour differs from its symmetric finite part only by the lower-length term already computed in [ff-nll-closure.md](ff-nll-closure.md): at \(k=0\) it is \(-8\zeta_2\sigma\), at \(k=1\) its residue is zero, and at \(k\ge2\) the combined insertion is regular. Hence no additional maximal-length term is introduced in passing to the stated physical fermion prescription.

## Gluon cluster

At \(j=2-2\epsilon\), the same two transported thermal branches pinch at \(q=\pm i/2\). With \(q=q_\star+x\), their homogeneous local data are

\[
\mu_j=-\frac4{x^2+\epsilon^2}(1+O(x^2,\epsilon^2)),\qquad
e_j=-\frac{\epsilon}{x^2+\epsilon^2}+\text{analytic remainder}.
\]

The leading hyperbolic-tangent difference is again \(2i\epsilon/[\pi(x^2+\epsilon^2)]\), up to an irrelevant overall sign. Thus (3)–(5) apply at each cluster, with \(q\) replaced by \(x\), multiplied by the density sign, the fixed gluon coefficient, and the external Fourier factor \(e^{2i\ell q_\star}=e^{\mp\ell}\).

The contour difference is a finite signed sum of residues at the two transported poles, as in the Born proof. Equation (5) proves the cancellation for each residue separately: a total \(x\)-derivative has zero residue, and differentiation in \(\epsilon\) commutes with the residue at a continuously transported pole. Hence each leading local residue is \(\epsilon\partial_\epsilon\operatorname{Res}a_k\). Its Laurent finite part is zero. The known opposite contour orientations therefore cause no remaining maximal-length term, even before adding the two clusters.

The straight real contour is regular at \(j=2\), so its limit is precisely the physical gluon expression. No further cluster is crossed on the continuation from the initial strip to \(j=2\).

## Bound on the remainder

The homogeneity argument also controls every term omitted from (3).

* Replacing one singular energy factor, of degree \(-1\), by its analytic remainder raises the joint \((q,\epsilon)\) degree by at least one.
* The correction to the leading thermal density has positive joint degree. The expansion of a hyperbolic tangent beyond its simple pole has degree at least one, so its contribution to a quadratic thermal factor raises the degree by at least two.
* Derivatives of the analytic energy remainder remain analytic. Replacing the degree-\(-3\) principal two-loop energy by such a term raises degree by at least three.
* Derivatives of the analytic density correction obey the same degree counting after multiplication by the complete density. Explicit factors of \(\ell\) from the momentum insertion have already been included in the principal bound.

The maximum Fourier-log degree is reduced by the increase in joint degree. Therefore every omitted non-period term has iterated length at most \(k+2\), below the required \(k+3\). Explicit \(\pi^2\) and zeta terms multiply shorter iterated integrals and also do not contribute at that length. At the gluon clusters the regular energy has a nonzero constant; using it still raises degree by one and is covered by the first item. Rational external factors \(e^{\pm\ell}\) do not restore iterated length.

This argument is local to the finitely many transported pole clusters. Outside fixed neighborhoods of them, the continued source converges to its physical fixed-integer value. Consequently there is no unspecified nonlocal contact function.

## Combined endpoint and sewing

Let

\[
P=-\frac12Q''-\frac38[X,[X,Q]]
+\frac t8(XQXQ+QXQX-2QX^2Q)
\]

be the combined coordinate primitive. The [NLL endpoint theorem](nll-endpoint.md) computes its two-block coefficients and proves

\[
\operatorname{FP}_{x=0}T_{\partial_t^kP(0)}(p(x),q(x))=0
\qquad(k\ge0)
\]

at length \(k+3\). This vanishing is for the sum \(P\); its individual terms generally have nonzero endpoint and contact contributions.

Equations (5)–(7) and the gluon argument show that the physical-minus-coordinate difference of the same combined source is also zero at this length. Together with the separately derived rational-kernel sewing algebra, this gives

\[
\boxed{
u(1-u)\,\mathcal S_{k+3}(C_k+kD_{k-1})
=\operatorname{rev}\mathcal S_{k+3}
\mathcal I[\Phi_1E^k+kE_1E^{k-1}],
\qquad k\ge0,
}
\]

with both second terms absent at \(k=0\). The result is conditional on the NLL transition and sheet-completeness assumptions stated in the input note. It establishes this first-power, next-logarithm moment identity under those representations; it does not supply the full physical terminal transition, higher collinear powers, lower logarithms, or the general ambient-cut/restriction theorem.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/nll-pinch.py
    uv run research/antipodal-amplitude-duality/work/nll-endpoint.py

[nll-pinch.py](nll-pinch.py) checks the homogeneous source normalization and the pointwise identity symbolically for an arbitrary nonnegative integer \(k\). Its [JSON record](nll-pinch.json) also retains a short finite-part implementation check. The all-order proof is the total derivative and homogeneous-degree argument above; the endpoint is proved independently by the linked two-block calculation.
