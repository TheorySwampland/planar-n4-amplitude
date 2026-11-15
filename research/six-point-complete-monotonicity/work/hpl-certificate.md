# HPL coefficient certificate

Status: a finite exact certificate establishes complete monotonicity of every one of the **61 supplied four- and five-loop double-small-ratio coefficient functions** on \(0<u<1\). The analytic inequality proofs and exact arithmetic certificate are recorded below. This result is newly derived in this exploration and awaits independent review. It concerns a boundary expansion of the amplitude; it does not prove the full three-variable finite-kinematics conjecture.

## Source and claim

The input is the author ancillary file [eTilde_u_HPL_expressions.dat](higher-loop/1611.08325v2/eTilde_u_HPL_expressions.dat) for [Dixon–von Hippel–McLeod–Trnka, arXiv:1611.08325v2](https://arxiv.org/abs/1611.08325v2). Its SHA-256 is `abeaeec3172f901fed70e868c5c43f200de1a88c428b1625d703b1f4978a9633`. The functions \(\widetilde e_{L,n,k}(u)\) multiply \((-1)^L\log^n(1/v)\log^k(1/w)\) in the leading-power limit \(v,w\to0\). There are 25 supplied functions at four loops and 36 at five loops, including identically zero functions.

For every supplied function at \(L=4,5\), the certificate proves

\[
\widetilde e_{L,n,k}(1-z)=\sum_{r\ge0}a_rz^r,
\qquad a_r\ge0,\qquad |z|<1.
\]

Consequently,

\[
(-1)^j\frac{d^j}{du^j}\widetilde e_{L,n,k}(u)\ge0
\qquad(0<u<1,\ j\ge0).
\]

The statement applies to all Taylor coefficients and all derivative orders; there is no coefficient cutoff. The relation follows by termwise differentiation of the convergent HPL power series at \(z=1-u\). The corresponding leading-power logarithmic polynomial also has every required mixed derivative sign wherever \(0<u,v,w<1\), because each power of \(-\log v\) and \(-\log w\) is completely monotone there and products preserve the property. Power-suppressed corrections and their derivatives are outside this result.

## Coefficient order

Write \(A\succeq B\) when the Taylor coefficients of \(A(z)-B(z)\) at zero are all nonnegative. Every HPL word below uses the alphabet \(0,1\), ends in \(1\), and is evaluated at \(z\). Such an HPL is analytic for \(|z|<1\) and has nonnegative Taylor coefficients. The empty word represents the constant one.

Prepending a common binary word preserves \(\succeq\). This follows because the two integration operators

\[
I_0F(z)=\int_0^z\frac{F(t)}t\,dt,\qquad
I_1F(z)=\int_0^z\frac{F(t)}{1-t}\,dt
\]

preserve nonnegative power-series coefficients when applied to the zero-constant series occurring here. The certificate uses four inequalities.

### Prefix-sum inequality

Associate the HPL word \(0^{s_1-1}1\cdots0^{s_d-1}1\) with the composition \(s=(s_1,\ldots,s_d)\). Its series is

\[
H_s(z)=\sum_{n_1>\cdots>n_d\ge1}
\frac{z^{n_1}}{n_1^{s_1}\cdots n_d^{s_d}}.
\]

Suppose \(s,t\) have the same depth \(d\) and

\[
\sum_{j=1}^k s_j\le\sum_{j=1}^k t_j
\qquad(1\le k\le d).
\]

Then \(H_s\succeq H_t\). To see this, set \(D_k=\sum_{j\le k}(t_j-s_j)\ge0\). The ratio of the \(s\) summand to the \(t\) summand is

\[
\prod_{j=1}^d n_j^{t_j-s_j}
=n_d^{D_d}\prod_{k=1}^{d-1}(n_k/n_{k+1})^{D_k}\ge1.
\]

This includes moving a zero to a later position, and allows differing total weights when the displayed conditions hold.

### Weight-lifting inequality

For any integers \(m\ge1\), \(M\ge2\),

\[
H_{0^{M-1}1}+H_{10^{M-2}1}\succeq H_{0^{m-1}1}.
\]

The coefficient of \(z\) is one on both sides. At \(z^n\), \(n\ge2\), the second term alone has coefficient

\[
\frac1n\sum_{r=1}^{n-1}\frac1{r^{M-1}}\ge\frac1n\ge\frac1{n^m},
\]

which bounds the right-hand coefficient. This inequality, with a common prefix prepended, controls negative lower-weight HPL terms multiplied by odd zeta values.

### Last-zero inequality

For every integer \(d\ge2\),

\[
H_{1^{d-1}01}\succeq d\,H_{01^d}.
\]

Both sides vanish through degree \(d-1\). Fix \(n\ge d\), set \(k=d-1\), and sum over all \(k\)-element subsets \(S\subset\{1,\ldots,n-1\}\). Put \(W(S)=\prod_{j\in S}j^{-1}\) and \(M(S)=\min S\). The ratio of the left-hand coefficient to the coefficient of \(H_{01^d}\) is

\[
n\,\frac{\sum_S W(S)/M(S)}{\sum_S W(S)}
=n\,\mathbb E_W[1/M].
\]

Under the uniform distribution on these subsets, the conditional mean weight at minimum \(m\) is

\[
r(m)=\frac1m\underset{\substack{T\subset\{m+1,\ldots,n-1\}\\|T|=k-1}}{\operatorname{average}}
\prod_{j\in T}\frac1j.
\]

This is decreasing in \(m\): removing the smallest available integer removes the largest reciprocal and decreases the mean of products of a fixed number of reciprocals; the prefactor \(1/m\) also decreases. For completeness, the mean-product assertion follows by conditioning a uniformly chosen subset on whether it contains the largest available reciprocal. The conditional mean containing that reciprocal is at least the conditional mean excluding it, since the last selected reciprocal in any product is bounded above by the largest one.

Thus \(r(M)\) and \(1/M\) are both decreasing functions of the same scalar random variable. Their covariance is nonnegative by the identity

\[
\operatorname{Cov}(a(M),b(M))
=\frac12\sum_{m,\ell}p_mp_\ell
[a(m)-a(\ell)][b(m)-b(\ell)].
\]

It follows that \(\mathbb E_W[1/M]\ge\mathbb E_{\rm unif}[1/M]\). The \(k+1\) gaps of a uniform \(k\)-subset are exchangeable, so \(\mathbb E_{\rm unif}M=n/(k+1)=n/d\). Jensen's inequality gives \(\mathbb E_{\rm unif}[1/M]\ge d/n\), completing the proof. The factor \(d\) is sharp at \(n=d\). The machine certificate uses \(d=2,4,6\), possibly with a common prefix.

### Three-term inequality

One further inequality is

\[
H_{101}+5H_{001}\succeq3H_{011}.
\]

Multiplying the \(z^n\) coefficient by \(n^3\) gives

\[
Q_n=n^2H_{n-1}^{(2)}-3nH_{n-1}+5.
\]

For \(n=1,2,3,4,5\), its values are respectively

\[
5,\quad3,\quad\frac{11}4,\quad\frac{43}9,\quad\frac{1345}{144}.
\]

For \(n\ge6\), use \(H_{n-1}^{(2)}\ge5/4\) and \(H_{n-1}\le1+1/2+(n-3)/3=n/3+1/2\). Then

\[
Q_n\ge\frac{n(n-6)}4+5>0.
\]

For example, the published five-loop coefficient with \((n,k)=(6,1)\) is exactly

\[
\widetilde e_{5,6,1}(u)
=\frac{H_{101}(1-u)+5H_{001}(1-u)-3H_{011}(1-u)}{1536}.
\]

Its complete monotonicity follows from this single inequality, despite the negative HPL coefficient.

## Finite certificate

Each certificate row gives an exact identity

\[
\widetilde e_{L,n,k}(1-z)
=\sum_w r_wH_w(z)
+\sum_e\lambda_e\left(\sum_{w\in\operatorname{input}(e)}b_{e,w}H_w(z)
-H_{\operatorname{output}(e)}(z)\right).
\]

Every bracket is one of the four proven coefficientwise inequalities. Every \(b_{e,w}\) is a nonnegative rational. Every \(\lambda_e\) and \(r_w\) is an explicitly stored polynomial in \(\zeta_2,\zeta_3,\zeta_5,\zeta_7\) with rational coefficients, certified nonnegative by rational interval bounds.

The [exact certificate](hpl-certificate/certificate.json) contains 271 inequality allocations: 158 prefix-sum inequalities, 71 weight-lifting inequalities, 23 last-zero inequalities, and 19 three-term inequalities. It covers all 61 four- and five-loop entries. All polynomial identities are checked exactly; entries declared zero are exact zeros.

For \(s\in\{2,3,5,7\}\), the zeta enclosure uses \(N=10000\), \(D=10^{30}\), and

\[
A_s=\sum_{j=1}^N\left\lfloor D/j^s\right\rfloor.
\]

The elementary integral test gives the rigorous rational interval

\[
\frac{A_s}{D}+\frac1{(s-1)(N+1)^{s-1}}
\le\zeta_s\le
\frac{A_s+N}{D}+\frac1{(s-1)N^{s-1}}.
\]

All allocation and residual signs are determined by rational interval arithmetic using these bounds. The floating-point linear program only discovers a possible allocation pattern. The exact certificate reconstructs that pattern using rational linear algebra with symbolic zeta polynomials, and then checks the resulting identity and signs without floating-point tolerances.

## Reproduction

Run the certificate checker from the repository root:

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/hpl-certificate/verify.py
```

It checks the source hash, coverage of every supplied \(L=4,5\) label, validity of every inequality rule, every symbolic identity, and every rational sign enclosure. The saved [verification result](hpl-certificate/verification.json) reports 61 certified functions and 271 allocations. It does not sample Taylor coefficients.

To rediscover and reconstruct the allocation, run:

```sh
uv run --with mpmath --with scipy --with sympy research/six-point-complete-monotonicity/work/hpl-certificate/search.py
uv run --with scipy --with sympy research/six-point-complete-monotonicity/work/hpl-certificate/certify.py
uv run --with sympy research/six-point-complete-monotonicity/work/hpl-certificate/verify.py
```

The retained [floating search result](hpl-certificate/search.json) is exploratory provenance. The proof artifact is the exact certificate together with the four derivations above.

## Scope

Together with the elementary lower-loop results recorded in the higher-loop route, this extends the complete-monotonicity evidence for the leading double-small-ratio coefficient functions through five loops to a finite analytic certificate. It does not establish uniform control of the power-suppressed remainder under arbitrary derivatives, extend the result into all of \(P\), or give a recurrence valid at every loop order. Those remain separate obstacles to the stated all-loop amplitude conjecture.
