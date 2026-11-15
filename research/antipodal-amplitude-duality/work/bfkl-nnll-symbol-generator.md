# NNLL BFKL word generator

The maximal-length next-to-next-to-leading logarithmic BFKL target has a closed all-order generator in the same two-letter concatenation algebra as the LLA and NLL results. It requires no additional integral or word alphabet. The derivation uses the independently published second-order eigenvalue and impact factor, followed by exact marked harmonic-sum operations; no form-factor coefficient is used as input.

Let \(Q(t)\) denote the established LLA series,

\[
Q'=\frac12(Q^2-X^2),\qquad Q(0)=X+2Z.
\]

Write \(\operatorname{ad}_X F=[X,F]\), \(\operatorname{ac}_X F=\{X,F\}\), and define

\[
\mathscr P F=-\frac12F''-\frac38\operatorname{ad}_X^2F,
\qquad
J=\frac18(XQXQ+QXQX-2QX^2Q),
\]

\[
G=\frac12QXQXQ-\frac14\{X^4,Q\}.
\tag{1}
\]

Primes mean the free derivation induced by \(Q'=(Q^2-X^2)/2\), with \(X'=0\). Define two further finite polynomials by

\[
\begin{aligned}
32K={}&-\operatorname{ad}_X^2\operatorname{ac}_X(QXQ)
+\operatorname{ac}_X^2(QX^2Q)\\
&-6\operatorname{ac}_X(QX^3Q)+8QX^4Q,
\end{aligned}
\tag{2}
\]

\[
\begin{aligned}
64H={}&2\operatorname{ac}_X^2(QXQXQ)
-4\operatorname{ac}_X\!\left(QX\{X,Q\}XQ\right)\\
&+8QX^2QX^2Q-\operatorname{ad}_X^2\{X^4,Q\}.
\end{aligned}
\tag{3}
\]

The complete NNLL generator is

\[
\boxed{
\begin{aligned}
W(t)={}&\frac12\mathscr P^2Q-J'+\frac18G
+\frac5{32}\operatorname{ad}_X^2(X^2Q+QX^2)\\
&+t(\mathscr P J+K)+\frac{t^2}{2}H.
\end{aligned}
}
\tag{4}
\]

The displayed derivatives act only on their indicated arguments; the external factors \(t,t^2\) are not differentiated. The three coefficients of \(1,t,t^2\) in (4) are homogeneous free polynomials of lengths \(5,6,7\), containing \(14,23,14\) monomials respectively. Their exact expansions are in the [JSON record](bfkl-nnll-symbol-generator.json).

With the same completion \(\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s)\) as before,

\[
\boxed{
\left.\mathcal C(W(t))\right|_{X=B-U,\,Z=U}
=\sum_{k\ge0}\frac{t^k}{k!}\operatorname{rev}\mathcal S_{k+5}\mathcal N_k,
}
\tag{5}
\]

\[
\mathcal N_k=\mathcal I\!\left[
\Phi^{(2)}E^k+k(\Phi^{(1)}E^{(1)}+E^{(2)})E^{k-1}
+\frac{k(k-1)}2(E^{(1)})^2E^{k-2}
\right].
\tag{6}
\]

Terms with negative powers of \(E\) are absent by their zero combinatorial coefficients. Here \(U=[u]\), \(B=[1-u]\). Equations (4)–(6) establish the all-order maximal-length NNLL amplitude target within the BFKL/SVHPL representation. They do not prove NNLL form-factor sewing or the full antipodal conjecture.

## Primary input

[Broedel–Sprenger, arXiv:1512.04963v1, equation (2.12)](https://arxiv.org/html/1512.04963v1#S2) gives the following maximal-length representatives after dropping terms with explicit positive-weight periods:

\[
E^{(1)}\ \widehat{=}\ -\frac14D^2E+\frac12VDE,
\qquad
\Phi^{(1)}\ \widehat{=}\ -\frac12E^2-\frac38N^2,
\]

\[
\boxed{E^{(2)}\ \widehat{=}\
\frac1{48}D^4E-\frac18VD^3E+\frac18V^2D^2E-\frac18VN^2DE,}
\tag{7}
\]

\[
\boxed{\Phi^{(2)}\ \widehat{=}\
\frac12(\Phi^{(1)})^2-E^{(1)}E+\frac18(DE)^2
+\frac5{64}N^2(N^2+4V^2).}
\tag{8}
\]

The convention is \(D=-i\partial_\nu\), \(V=i\nu/(\nu^2+n^2/4)\), \(N=n/(\nu^2+n^2/4)\), with \(\omega=-a(E+aE^{(1)}+a^2E^{(2)}+\cdots)\) and \(\Phi_{\rm Reg}=1+a\Phi^{(1)}+a^2\Phi^{(2)}+\cdots\). The omitted parts of the primary formulas contain \(\zeta_2,\zeta_3,\zeta_4,\zeta_5\), or their products. Their multiplication by other insertions cannot restore the missing iterated-integral length. This projection therefore also applies inside the products in (6) and (8).

## Multiple marked sum

The [NLL marked-word argument](bfkl-nll-marked-word.md) extends to arbitrarily many harmonic-sum insertions. At the nonzero-spin holomorphic pole, put \(h_m(n)=\sum_{j=1}^n j^{-m}\). For finitely many marks, the exact product

\[
\exp\!\left(th_1(n)+\sum_{m\ge2}s_mh_m(n)\right)
=\prod_{j=1}^n\exp\!\left(\frac tj+\sum_{m\ge2}\frac{s_m}{j^m}\right)
\]

has the same geometric word representation with

\[
f=\exp\!\left(tX+\sum_{m\ge2}s_mX^m\right),\qquad
D_f=(f-1)/X,
\]

\[
Q_{\boldsymbol s}=e^{-tX/2}
\left[X+2fZ(1-D_fZ)^{-1}\right]e^{tX/2}.
\tag{9}
\]

Differentiating any mark yields, also at nonzero values of the other marks,

\[
\partial_{s_m}Q_{\boldsymbol s}
=\frac12(Q_{\boldsymbol s}+X)X^{m-1}(Q_{\boldsymbol s}-X).
\tag{10}
\]

Thus insertion of \(h_m\) is the free derivation

\[
\delta_mX=0,\qquad
\delta_mQ=\frac12(Q+X)X^{m-1}(Q-X).
\tag{11}
\]

Repeated marks are ordinary compositions of these derivations. They commute because they arise from independent scalar parameters in (9). This includes coincident marks: the second derivative of the exponential inserts \(h_m^2\), including its coincident-index term, without a missing combinatorial factor.

Let \(L\) and \(R\) prepend and append \(X\), respectively. The rational insertions are \(V\mapsto-(L+R)/2\), \(N\mapsto L-R\). Since \(D^rE_\psi\mapsto(-1)^rr!h_{r+1}\) modulo periods and \(D^r\chi_\pm=r!\chi_\pm^{r+1}\), multiplication by \(D^rE\) becomes

\[
\boxed{\mathscr A_r=(-1)^rr!\delta_{r+1}
+\frac{(-1)^{r+1}r!}{2}(L^{r+1}-R^{r+1}).}
\tag{12}
\]

Multiplication by \(E\) itself is \(\partial_t\): explicitly \(\mathscr A_0=\delta_1-\operatorname{ad}_X/2\), which gives \(Q'=(Q^2-X^2)/2\). The operators in (11)–(12) act on the full polynomial representing the preceding insertion, rather than on a single distinguished occurrence of \(Q\).

## Reduction

Applying (12) once and twice gives

\[
\mathscr A_1Q=-\frac12(QXQ-X^3),
\qquad
\mathscr A_1^2Q=G.
\tag{13}
\]

The NLL eigenvalue insertion is

\[
\mathscr E_1=-\frac14\mathscr A_2+\frac12\mathscr V\mathscr A_1,
\qquad \mathscr V=-(L+R)/2,
\]

and satisfies \(\mathscr E_1Q=J\). The primary expressions (7)–(8) therefore imply

\[
K=\left(\frac{\mathscr A_4}{48}
-\frac{\mathscr V\mathscr A_3}{8}
+\frac{\mathscr V^2\mathscr A_2}{8}
-\frac{\mathscr V\operatorname{ad}_X^2\mathscr A_1}{8}\right)Q,
\qquad H=\mathscr E_1J.
\tag{14}
\]

Exact expansion of (14) gives (2)–(3); the [energy-word derivation](bfkl-nnll-energy-word.md) records those reductions separately. The impact-factor insertion reduces to

\[
\mathcal I_{\rm hol}[\Phi^{(2)}e^{tE}]
\ \widehat{=}\
\frac12\mathscr P^2Q-J'+\frac18G
+\frac5{32}\operatorname{ad}_X^2(L^2+R^2)Q.
\tag{15}
\]

Here \(N^2+4V^2\mapsto(L-R)^2+(L+R)^2=2(L^2+R^2)\). The mixed insertion is \(\mathcal I_{\rm hol}[\Phi^{(1)}E^{(1)}e^{tE}]=\mathscr P J\). Combining (14)–(15) proves (4).

## Zero mode and phase

The DDP half-residue prescription is unchanged. At \(n=0\), \(N=0\) and every Taylor coefficient of \(E=E_\psi\) contains a positive-weight odd zeta. Derivatives and rational powers of \(V\) can modify rapidity powers but cannot remove that period. The purely rational term in (8) contains \(N^2\) and vanishes at this mode. Thus every NNLL half-residue discarded by the period projection has length below the target. No independent period-free polynomial in \(X\) is missing. All of (4), (13), and (14) vanish under \(Q=X\), consistently with this conclusion.

Set \(\ell_v=\log v\). The boundary energy variable remains \(Y+i\pi+\log[u(1-u)]=\ell_v+i\pi+O(v)\), as established in [bfkl-real-line-kernel.md](bfkl-real-line-kernel.md). With \(t=a\ell_v\), expansion of the Regge integrand gives

\[
\Phi_{\rm Reg}e^{aE\ell_v+a^2E^{(1)}\ell_v+a^3E^{(2)}\ell_v}
=e^{tE}\left[1+a(\Phi^{(1)}+tE^{(1)})
+a^2\left(\Phi^{(2)}+t(\Phi^{(1)}E^{(1)}+E^{(2)})
+\frac{t^2}{2}(E^{(1)})^2\right)+\cdots\right].
\tag{16}
\]

This proves the combinatorial coefficients in (6). The \(i\pi\) shift in the energy, the Regge-pole cosine, and products from taking the logarithm of the Regge formula leave at least one explicit positive-weight period after division by the single discontinuity factor \(2\pi i\). Their length is below \(2L-1\). The higher-loop phase \(i\pi\delta\) has the same property through its cusp coefficients. These discarded terms are not arbitrary products of period-free polylogarithms: such products would retain their shuffle symbols.

The coefficient in (6) has length \(k+5\). Multiplication by \(\ell_v^k\) gives length \(2k+5=2L-1\) at loop \(L=k+3\). Since \(a=2g^2\) and the single Regge cut carries \(a/4\) in \(R/(2\pi i)\),

\[
\left.\frac{R^{(k+3)}_{\rm cont}}{2\pi i}\right|_{\ell_v^k,\,\text{maximal length}}
=\frac{2^{k+1}}{k!}\mathcal N_k.
\tag{17}
\]

Clockwise continuation gives \(D_{\hat v}=-R_{\rm cont}/(2\pi i)\). Under the separately stated ambient cut/restriction identification, the form-factor boundary target is consequently

\[
\boxed{u(1-u)\,\mathcal S_{k+5}[v\ell_v^k]F_3^{(k+3)}
=2^{k+1}[t^k]\mathcal C(W(t)).}
\tag{18}
\]

No physical NNLL form-factor density or contact correction has been supplied by this amplitude calculation.

## Independent normalization anchor

After the generator was derived, the separate [three-loop boundary extraction](antipodal-regge-nnll.py) evaluated the constant-log, weight-five first-power coefficient of the pre-duality 4770-word form-factor symbol. Its [exact record](antipodal-regge-nnll.json) agrees in all 20 nonzero words with

\[
u(1-u)\,\mathcal S_5[v\ell_v^0]F_3^{(3)}
=2\mathcal C(W(0)).
\]

No coefficient in (4) was changed or fitted. This independently fixes the NNLL coupling and energy-scale normalization at its first available order; it does not prove the physical NNLL sewing relation at arbitrary \(k\).

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-nnll-symbol-generator.py [--degree <n>]
```

[bfkl-nnll-symbol-generator.py](bfkl-nnll-symbol-generator.py) implements the primary insertion operators, exact free-polynomial reduction, Riccati series substitution, completion, and physical letter map. The default record contains \(k=0,\ldots,3\), with \(20,54,120,248\) nonzero completed words. Its independently generated \(k=0\) tensor is consumed by the separate normalization check above; the generator itself contains no form-factor data. The separately implemented energy-polynomial reductions agree exactly. The all-order argument is (9)–(16), not an extrapolation from these finite output tensors.
