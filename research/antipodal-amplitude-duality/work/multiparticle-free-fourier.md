# Four-scalar rational Fourier integral

The actual normalized four-scalar Born contribution has a constructive MPL representation of iterated length at most six. Its Fourier transform is a finite sum of rational four-variable cube integrals with a degree-two logarithmic numerator. Exact polynomial reduction proves that every integration remains linear. This is a result for the first genuine four-scalar state at \(g^8T^4\), under the published multiparticle terminal representation; it does not assume that the four-scalar state is determined by the solved first-power sector.

The [density derivation](multiparticle-free-density.md) supplies its complete normalization, matrix contraction, and Gamma cancellation from [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), including the independent nearest-pole coefficient \(18e^{4\sigma}\). The present argument starts from that density rather than a scalar graph chosen independently of its physical numerator.

## Physical seed

Write \(r_{ij}=r_i-r_j\), \(t_i=\tanh(\pi r_i)\), and
\[
\mathcal E=\{12,14,32,34\}.
\]
This is the complete bipartite cycle between the odd and even scalar positions. With the three equivalent dynamical structures and the symmetry factor already included, the coefficient of \(g^8T^4\) is the Fourier integral of

\[
\rho_4(r)=
\frac{18\pi^6 N(r)\,r_{13}r_{24}(t_1-t_3)(t_2-t_4)}
{\prod_{i=1}^4\cosh(\pi r_i)
\prod_{ij\in\mathcal E}[(r_{ij}^2+1)(r_{ij}^2+4)]},
\tag{1}
\]

with measure \(\prod_i dr_i/(2\pi)\) and phase
\(\exp(2i\sum_i r_i\sigma_i)\).
The physical answer sets \(\sigma_i=\sigma\) after the operations below. The quartic polynomial \(N\) is the explicitly contracted matrix numerator in the linked density note. Its translation-invariant expression is especially short. Put

\[
x=r_{13},\quad y=r_{24},\quad
z=\frac{r_1+r_3-r_2-r_4}{2}.
\]

Then

\[
N=
\frac7{16}(x^2+y^2-4z^2+8)^2
+\frac{x^2y^2}{4}+4(x^2+y^2)+36.
\tag{2}
\]

In particular the physical real-rapidity numerator is positive. Equation (2) is only a rewriting of the actual matrix contraction, not an independent ansatz for it.

## Green representation

For every edge, use

\[
\frac1{(\delta^2+1)(\delta^2+4)}
=\int_{\mathbb R}G(y)e^{i\delta y}\,dy,\qquad
G(y)=\frac16e^{-|y|}-\frac1{12}e^{-2|y|}.
\tag{3}
\]

Orient the four edges from \(\{1,3\}\) to \(\{2,4\}\). Their incidence matrix \(B\), in vertex order \((1,3,2,4)\) and edge order \((12,14,32,34)\), is

\[
B=\begin{pmatrix}
1&1&0&0\\
0&0&1&1\\
-1&0&-1&0\\
0&-1&0&-1
\end{pmatrix}.
\tag{4}
\]

The columns sum to zero. Let
\[
\alpha_i=\sigma_i+\tfrac12(By)_i.
\]
The elementary transforms are

\[
\int\frac{dr}{2\pi}\pi\operatorname{sech}(\pi r)e^{2ir\alpha}
=\tfrac12\operatorname{sech}\alpha,
\]

\[
\int\frac{dr}{2\pi}\pi\operatorname{sech}(\pi r)
[\pi\tanh(\pi r)]e^{2ir\alpha}
=i\alpha\operatorname{sech}\alpha.
\tag{5}
\]

The powers of \(\pi\) in (1) organize as four normalized one-body factors and two thermal differences. Define

\[
\mathcal J(\sigma_1,\ldots,\sigma_4)
=-\frac14\int_{\mathbb R^4}
\prod_{e\in\mathcal E}[G(y_e)dy_e]\,
(\alpha_1-\alpha_3)(\alpha_2-\alpha_4)
\prod_{i=1}^4\operatorname{sech}\alpha_i.
\tag{6}
\]

Multiplication by a rapidity becomes
\(\mathcal D_i=(2i)^{-1}\partial_{\sigma_i}\). Therefore the normalized physical Born coefficient is

\[
\boxed{
\mathcal F_4(\sigma)
=18\left[
N(\mathcal D)\,(\mathcal D_1-\mathcal D_3)
(\mathcal D_2-\mathcal D_4)\,
\mathcal J(\sigma_1,\ldots,\sigma_4)
\right]_{\sigma_i=\sigma}.
}
\tag{7}
\]

The independent coordinates in (7) matter: the polynomial rapidity factors must be applied before restriction to the diagonal.

All manipulations are justified on real external \(\sigma_i\) by absolute convergence. The one-body spectral factors decay exponentially, and each Green factor has exponential decay. The thermal numerator grows only polynomially in the Fourier variables. Differentiating a finite number of times remains dominated by such an integrable function.

## Rational cube

Put \(A_i=e^{2\sigma_i}\). Split the four real \(y_e\) integrations into their sixteen sign chambers and set \(y_e=\epsilon_e\log x_e\), \(0<x_e<1\), \(\epsilon_e=\pm1\). Expand each Green factor into the two rates \(a_e=1,2\), with coefficients \(c_1=1/6,\ c_2=-1/12\). Define the Laurent monomials

\[
M_i(x)=\prod_e x_e^{\epsilon_e B_{ie}},
\qquad
\prod_iM_i=1.
\]

The scalar gauge gives the exact rational identity

\[
\frac{\prod_i\operatorname{sech}\alpha_i}
{\prod_i\operatorname{sech}\sigma_i}
=\prod_i\frac{1+A_i}{1+A_iM_i}.
\tag{8}
\]

There is no remaining square root in (8), because the incidence columns sum to zero. Also

\[
\alpha_1-\alpha_3=\frac12\log\frac{A_1M_1}{A_3M_3},
\qquad
\alpha_2-\alpha_4=\frac12\log\frac{A_2M_2}{A_4M_4}.
\]

Consequently \(\mathcal J/\prod_i\operatorname{sech}\sigma_i\) is the finite sum

\[
-\frac1{16}
\sum_{\epsilon\in\{\pm1\}^4}
\sum_{a\in\{1,2\}^4}
\left(\prod_ec_{a_e}\right)
\int_{[0,1]^4}
\left(\prod_ex_e^{a_e-1}dx_e\right)
\prod_i\frac{1+A_i}{1+A_iM_i}
\log\frac{A_1M_1}{A_3M_3}
\log\frac{A_2M_2}{A_4M_4}.
\tag{9}
\]

Thus all integration poles are monomials or the four binomials \(1+A_iM_i\). The logarithmic numerator has degree two and introduces only the already present zero/end-point letters.

## Exact linear reduction

A binomial can be represented by an integer exponent row \(v\) and a sign \((-1)^p\), meaning
\[
\prod_ex_e^{v_e}\prod_iA_i^{v_i}=(-1)^p.
\]
After clearing monomials, its degree in \(x_e\) is \(|v_e|\). For two rows linear in \(x_e\), their resultant is represented, up to monomial factors, by
\[
v'_j=w_ev_j-v_ew_j,\qquad
p'=w_ep-v_ep_w\pmod2.
\tag{10}
\]
The endpoint \(x_e=1\) deletes that coordinate. Leading coefficients and the endpoint \(x_e=0\) contribute only monomial factors unless the polynomial is independent of \(x_e\), in which case it is carried forward.

The [exact certificate](multiparticle-free-fourier.json) implements (10), retaining every pairwise resultant and every endpoint factor. No compatibility pruning is used. For the integration order
\[
x_{12},\quad x_{14},\quad x_{32},\quad x_{34},
\]
the number of nonmonomial factors evolves as
\[
4\longrightarrow5\longrightarrow7\longrightarrow10\longrightarrow16.
\]
At every stage all factors are linear in the next integration variable. The same assertion is checked for all sixteen edge orientations. Rate choices change only the monomial numerator, so the certificate covers all 256 terms in (9).

The final external binomials consist of

* \(1+A_i\), for all four vertices;
* \(1-A_1A_2,\ 1-A_1A_4,\ 1-A_2A_3,\ 1-A_3A_4\);
* \(1+A_iA_jA_k\), for all four triples;
* \(1-A_1A_2A_3A_4\);
* \(1+A_1A_2^2A_3A_4,\ 1+A_1^2A_2A_3A_4,\ 1-A_1^2A_2^2A_3A_4\).

External monomials \(A_i\) are included as well. The last three factors depend on the chosen elimination order and may be superfluous. This is a sufficient integration alphabet, not a claim that every factor is an actual singularity of the summed physical density.

Successive partial fractions and hyperlogarithmic integration now produce MPLs. Higher rational poles caused by the external differential operator (7) do not enlarge the zero loci, and differentiation does not increase iterated length. Four integrations applied to a degree-two logarithmic numerator yield the bound

\[
\boxed{\operatorname{length}\mathcal F_4\le6.}
\tag{11}
\]

On the physical diagonal \(A_i=A\), the scalar gauge is rational,
\(\operatorname{sech}^4\sigma=16A^2/(1+A)^4\). The sufficient alphabet factors over the roots of unity of orders \(1,2,3,4,6,10\); equivalently it can be described using
\[
A,\quad 1\pm A,\quad 1+A^2,\quad
1-A+A^2,\quad 1+A+A^2,\quad
1-A+A^2-A^3+A^4.
\]
These extra cyclotomic factors are an upper bound from the unreduced integration problem. Their survival or cancellation requires the actual integrated result, and no enlarged physical form-factor alphabet is inferred from them.

## Determinant structure

There is an exact Cauchy representation of the cycle denominator. Set \(x=(r_1,r_3)\), \(y=(r_2,r_4)\), and \(C_a(x_i,y_j)=1/(x_i-y_j+a)\). Then

\[
\det C_a=-\frac{\Delta(x)\Delta(y)}
{\prod_{i,j=1}^2(x_i-y_j+a)},\qquad
\Delta(x)=x_1-x_2,\quad\Delta(y)=y_1-y_2.
\]

It follows that

\[
\frac1{\prod_{ij\in\mathcal E}[(r_{ij}^2+1)(r_{ij}^2+4)]}
=\frac{\prod_{a\in\{i,-i,2i,-2i\}}\det C_a}
{\Delta(x)^4\Delta(y)^4}.
\tag{12}
\]

The two thermal factors in (1) are also Vandermondes of \(\tanh(\pi x_i)\) and \(\tanh(\pi y_i)\). Thus the seed has a concrete structure built from Cauchy determinants and two biorthogonal Vandermondes. However, (12) leaves the actual matrix numerator \(N\) divided by the third powers of the ordinary Vandermondes after combining (1). It is not a two-determinant Andréief integrand, and no Fredholm determinant or Pfaffian resummation follows from this factorization alone. The apparent same-group poles cancel against the vanishing determinants; they are absent in the original physical density.

## General scalar pattern

The published \(2m\)-scalar dynamical factor splits the particles into two groups of size \(m\). Its numerator contains all cross-group two-particle FF transitions, and its denominator the reversed same-group ones. Combined with the creation pentagon, this cancels the cross-group Gamma factors and leaves inverse pairs \(P_{ij}P_{ji}\) inside each group.

The independent creation normalization in the density note gives the universal onset \(g^{2m^2}\). Gamma reflection then produces, before the unknown higher matrix contraction,
\[
g^{2m^2}\pi^{m^2+m}
\frac{\prod_{\text{within group}}r_{ij}\sinh(\pi r_{ij})}
{\prod_i\cosh^m(\pi r_i)}.
\]
Equivalently its thermal part is
\[
g^{2m^2}\prod_{i=1}^{2m}[\pi\operatorname{sech}(\pi r_i)]
\prod_{\text{within group}}
[r_{ij}\,\pi(t_i-t_j)].
\tag{13}
\]

There are \(m(m-1)\) thermal differences and \(m^2\) cross-group rational edge factors coming from the FF dynamical part. For \(m=2\), the explicit matrix contraction cancels the remaining same-group denominator and gives exactly (1). For \(m>2\), the matrix part has not been supplied in the primary finite-coupling proposal, so the corresponding cancellation and pole class cannot be assumed.

If that same rational pole structure extends and its integrations admit MPL reduction, the elementary length count would be
\[
m^2+m(m-1)=2m^2-m
\]
at the Born onset \(L=m^2\). This is a conditional pattern, not an established all-particle theorem.

Even the bare graph integration needs a broader method beyond the square. In the natural edge order for \(K_{3,3}\), the simple reduction develops a binomial quadratic in the fifth integration variable after four eliminations. A generic example requires a square root of an external monomial. This is not an elliptic obstruction: a monomial Kummer cover can split such a binomial. The certificate records the specific witness without claiming that every possible reduction order fails.

## Fixed-state perturbative closure

The [binomial cube theorem](multiparticle-free-toric.md) extends the integration argument beyond a particular linear variable order. It proves MPL closure for every fixed rational cube integral with integer binomial pole orders, rational monomial powers, and finite logarithmic numerator, after a finite monomial root cover.

This gives an all-loop corollary for the **actual four-scalar state**, under the same finite-coupling scalar and multiparticle terminal ansatz. The Gamma prefactors are coupling-independent, so their cancellation in the density note is not restricted to Born order. The contracted matrix part is also coupling-independent. At every fixed relative coupling order, the remaining dynamical correction is a finite sum of products of one-variable polygammas and source periods. The BES mode and Neumann-series finiteness argument in [first-power-conditional-closure.md](first-power-conditional-closure.md) applies to each of the finitely many pair factors. Inverse factors pose no problem, because their source logarithms simply enter with the opposite sign before expansion.

Each polygamma multiplier admits its elementary Mellin representation. Multiplying a rapidity density by that representation introduces an additional variable \(z\), a thermal factor \(1-z\) or \(1-z^2\), and a rational monomial shift of the corresponding \(A_i\). Higher polygamma order adds a finite power of \(\log z\). Rational shifts and the scalar gauge introduce at worst rational monomial powers, which are allowed by the binomial theorem. The original factors \(1+A_iM_i\) remain binomials after every such shift. Source periods are known coefficients, not new integration geometry.

Thus the enlarged finite integral at each perturbative order stays in the class proved by that theorem. This statement does not require the four-variable sufficient alphabet above to remain unchanged; its cover and alphabet may grow with the fixed coefficient.

At loop \(L\ge4\), the four-scalar state has logarithmic degree \(0\le k\le L-4\). The source-degree count is the same as for the two-particle representation: a relative density coefficient at order \(g^{2n}\) has multiplier degree at most \(2n\), an energy coefficient at order \(g^{2m}\) at most \(2m-1\), and a corrected momentum coefficient with its external \(\sigma_i\) at most \(2m\). After selecting \(k\) energy factors, the added multiplier degree is at most \(2(L-4)-k\). Combining this with (11) proves

\[
\boxed{
\operatorname{length}
\left([T^4\tau^k]\mathcal W_{3,\phi^4}^{(L)}\right)
\le 2L-2-k,\qquad
L\ge4,\quad 0\le k\le L-4,
}
\tag{14}
\]

and MPL representability of each such coefficient. This is an upper length bound with rational or algebraic prefactors, not a uniform-purity or physical-alphabet theorem.

All four rapidities in this state are scalar. On the inherited real contour the rational relative poles are off the integration domain, and each fixed perturbative coefficient has exponential decay multiplied by at most polynomial/logarithmic growth. The argument therefore has an ordinary convergent starting chamber. It does not need the unresolved small-fermion contact prescription.

## Global scope

The four-scalar state is new information that is absent from the first collinear power. Its Born coefficient occupies an iterated-length band at most six at loop four, below the possible length-seven top part of a positive-power scalar jet. Thus the success of first-power sewing cannot determine this state merely by extrapolating its leading filtration.

The rational Fourier representation and binomial theorem supply a concrete route for treating finite multiparticle sectors, including all perturbative corrections of this four-scalar state under the specified representation. They do not complete the full two-variable problem. General matrix parts, other species, and the unbounded charge/descendant or twist sums still have to be controlled. In particular, having MPL coefficients at every fixed power of \(T\) would not by itself prove that their infinite sum is an MPL.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/multiparticle-free-fourier.py from the repository root.

It verifies the Green identity, every binomial endpoint/resultant step for all sixteen chambers, the common sufficient alphabet, and the stated \(K_{3,3}\) diagnostic. The physical numerator and normalization are checked by the separate density certificate; neither is inferred from linear reducibility.
