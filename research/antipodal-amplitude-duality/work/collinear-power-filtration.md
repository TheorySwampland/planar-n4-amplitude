# Collinear power and iterated length

Every positive collinear power has its highest iterated-length coefficient determined by the same leading final-entry tails. In particular, adding more positive powers at that length supplies no information about the kernel already invisible to the first power. The new physical twist-four sewing result tests this relation, but does not remove that global ambiguity.

## Pure-function hypothesis

Let \(F\) be a pure weight-\(n\) MPL with differential

\[
dF=\sum_{\alpha\in\{u,v,w,1-u,1-v,1-w\}}F^\alpha\,d\log\alpha,
\qquad w=1-u-v,
\]

where every tail has weight \(n-1\). Assume its regular-singular collinear expansion exists, and write

\[
F(u,v)=\sum_{m\ge0}v^m F_m(u,\ell),\qquad \ell=\log v.
\]

The leading map \(\Phi\) retains \(\ell\) and the complete leading boundary coefficients. Rational prefactors are kept outside symbols. The statement is conditional on this pure MPL representation; it is not an all-loop derivation of that representation from QFT.

For \(m\ge1\), the coefficient \(F_m\) has iterated length at most \(n-1\). This follows inductively from the differential: the singular normal kernel acts on a positive-power coefficient of a weight-\((n-1)\) tail, of length at most \(n-2\), while the regular kernels act on tails of length at most \(n-1\). Integrating a positive power times a polynomial in \(\ell\) does not increase iterated length. The weight-one case is the ordinary Taylor expansion of the logarithmic letters.

## Every positive power

At fixed \(u\), only four letters have a normal differential. They give

\[
\partial_vF=\frac{F^v}{v}
-\frac{F^w}{1-u-v}-\frac{F^{1-v}}{1-v}
+\frac{F^{1-w}}{u+v}.
\]

In the coefficient of \(v^{m-1}\), every positive-power tail has length at most \(n-2\). At length \(n-1\), only the leading tails of the three regular kernels survive. Also
\(\partial_v(v^mF_m)=v^{m-1}(m+\partial_\ell)F_m\), and \(\partial_\ell\) lowers iterated length. Therefore, for every \(m\ge1\),

\[
\boxed{
m\,\mathcal S_{n-1}(F_m)=
-\frac{\Phi F^w}{(1-u)^m}
-\Phi F^{1-v}
+\frac{(-1)^{m-1}}{u^m}\Phi F^{1-w}.
}
\tag{1}
\]

Symbols of the tails are understood on the right. The coefficient \(1/m\) comes from integration of the positive normal power, not from a logarithmic factorial.

For final entries restricted to \(d=(1-u)/u\), \(e=(1-v)/v\), \(f=(1-w)/w\), let \(E=\mathcal S_{n-1}\Phi F^e\), \(G=\mathcal S_{n-1}\Phi F^f\). Equation (1) becomes

\[
\boxed{
mJ_m=-E+\left[(1-u)^{-m}+(-1)^{m-1}u^{-m}\right]G,
\quad J_m=\mathcal S_{n-1}(F_m).
}
\tag{2}
\]

Thus the whole highest-length positive-power sequence lies in the span of two leading tails. In the constant-coefficient symbol space used in [boundary-injectivity.md](boundary-injectivity.md), \(J_1=0\) implies \(E=G=0\), because its two rational prefactors are independent. Every \(J_m\) then vanishes. The previous all-weight ambiguity family is invisible to **all** these highest-length positive-power maps, not merely to the first one.

This statement does not say that the corresponding functions have no positive-power expansion. Their lower-length coefficients can and do survive.

Nor does it make the earlier examples physical: [recursive branch-cut regularity](boundary-physical-constraint.md) excludes that binary family from the published \(\mathcal C\)-space. Equation (2) remains a general highest-length identity, while injectivity in the stronger physical space is a separate question.

## Antipodal second power

Under the physical first-entry and leading-factorization hypotheses in [antipodal-regge-boundary.md](antipodal-regge-boundary.md), an antipodal symbol has

\[
E=0,\qquad G=-\operatorname{rev}\Phi D_{\widehat v}.
\]

Consequently

\[
\boxed{
J_m=\frac{u(1-u)}m
\left[(1-u)^{-m}+(-1)^{m-1}u^{-m}\right]J_1.
}
\tag{3}
\]

At the second power this gives

\[
\boxed{J_2=\frac{2u-1}{2u(1-u)}J_1.}
\tag{4}
\]

For the Born leading-log moments, \(J_1=\Omega_k/[2u(1-u)]\), where \(\Omega_k=\operatorname{rev}\mathcal S_{k+1}\mathcal I[E_{\rm BFKL}^k]\). The target for the fixed-\(u\) twist-four combination is therefore

\[
\mathcal S_{k+1}
[\mathcal C_k+\mathcal B_k-\partial_A\mathcal B_k]
=\frac{2u-1}{4u^2(1-u)^2}\Omega_k.
\tag{5}
\]

The independently derived [four-channel sewing](next-power-sewing.md) now establishes (5) within its stated Born representation and scalar-sign qualification. Equation (4) predicts the target without applying reversal to an already truncated scalar jet.

## Lower-length information

There is an exact period-free recursion for the full first-power coefficient. Define
\[
T=(1+\partial_\ell)^{-1}
=\sum_{p\ge0}(-\partial_\ell)^p,
\]
which is finite on every fixed-weight logarithmic polynomial. Let
\[
(r_w,r_{1-v},r_{1-w})=
\left(-\frac1{1-u},-1,\frac1u\right).
\]
Repeated use of the singular \(F^v/v\) term yields

\[
\boxed{
F_1=\sum_{j\ge0}T^{j+1}
\sum_{\alpha\in\{w,1-v,1-w\}}
r_\alpha\,\Phi F^{\alpha v^j}.
}
\tag{6}
\]

Here \(F^{\alpha v^j}\) deletes the final suffix consisting of \(\alpha\) followed by \(j\) copies of \(v\); the sum stops when no tail remains. At function level the full leading tails, including boundary periods, are required. On the period-free symbol quotient, their projected tensors determine the corresponding graded expression.

Expansion of \(T^{j+1}\) gives coefficient
\((-1)^p\binom{j+p}{p}\) multiplying \(\partial_\ell^p\). Terms with \(j+p>0\) have shorter iterated length. They are precisely the information discarded by (1). The [full first-jet calculation](boundary-full-jet.md) implements this recursion on the saved constrained spaces and retains its boundary-period qualification.

The distinction can be seen in an elementary exact example. For
\(F=\operatorname{Li}_n(u/(1-v))\), whose letters lie in the physical alphabet,
\[
[v^m]F=
\frac1{m!}\sum_{j=1}^m
\left[{m\atop j}\right]\operatorname{Li}_{n-j}(u),
\tag{7}
\]
where the brackets are unsigned Stirling numbers of the first kind. This follows by expanding \((1-v)^{-r}\) in the defining polylogarithm series. The highest-length term is always \(\operatorname{Li}_{n-1}(u)/m\), while, for example, the second power also contains \(\operatorname{Li}_{n-2}(u)/2\). Formula (1) controls the first term and leaves this genuinely additional lower-length information.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/collinear-power-filtration.py. Its [record](collinear-power-filtration.json) checks eight normal kernels, the antipodal second-power factor, and six exact rising-factorial identities underlying (7). The proof for arbitrary power is the differential and length-filtration argument above.
