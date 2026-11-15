# Alphabet obstruction to a direct fishnet representation

The one-loop BDS-like three-point form factor already requires a six-dimensional multiplicative letter space. Consequently it cannot be a polynomial with constant coefficients in four-point ladder integrals evaluated at one common pair of arguments. This excludes one direct way of importing a fishnet antipode proof; it neither disproves the requested duality nor excludes a larger integral representation.

## Source and scope

The generalized-fishnet result realizes an antipodal transformation as a common translation of variables in a moment representation. Shift-invariant symmetric polynomials then produce self-dual combinations of ladder determinants. The result applies to that determinant algebra in fishnet theory, and supplies a mechanism to investigate rather than an identity for the observables of this unit. See [Dixon, Duhr, Fernandes and Mishnyakov, arXiv:2610.00803v1, equations (1), (28)–(32)](https://arxiv.org/html/2610.00803v1).

The obstruction below is a derivation in this exploration. Its scope is a *single common* pair of rational arguments \(z(u,v),\bar z(u,v)\), with rational-number coefficients and ordinary sums and products of the pure ladder functions. It also allows arbitrary MPLs in the same four-letter alphabet. Multiple distinct pairs of arguments, additional logarithms, algebraic prefactors, or a more general integration kernel lie outside the claim.

## Minimal multiplicative support

Let \(V=\mathbb Q(u,v)^\times/\mathbb Q^\times\otimes_{\mathbb Z}\mathbb Q\), and set \(w=1-u-v\). Write \([r]\in V\) for the multiplicative class of a rational function, so \([rs]=[r]+[s]\). The six classes

\[
p_1=[u],\quad p_2=[v],\quad p_3=[w],\qquad
r_1=[1-u],\quad r_2=[1-v],\quad r_3=[1-w]
\]

are independent. Indeed, they correspond to six distinct irreducible linear polynomials in \(\mathbb Q[u,v]\); valuation at their six divisors makes any proposed multiplicative relation trivial. Restriction to the open simplex does not change this algebraic independence.

The published one-loop symbol is

\[
\mathcal S_2(\widetilde F_3^{(1)})
=-a\otimes e-a\otimes f-b\otimes f-b\otimes d-c\otimes d-c\otimes e,
\]

where \(a=u/(vw)\), \(b=v/(wu)\), \(c=w/(uv)\), \(d=(1-u)/u\), \(e=(1-v)/v\), and \(f=(1-w)/w\). This is [arXiv:2204.11901v2, equation (57)](https://arxiv.org/html/2204.11901v2#S5.E57); its BDS-like normalization agrees at maximal symbol level with the target normalization.

Since \([b]+[c]=-2p_1\), and cyclically, this becomes

\[
T=2\sum_{i=1}^3p_i\otimes(r_i-p_i).
\]

For a tensor \(T\in V\otimes V\), any alphabet subspace \(W\) satisfying \(T\in W\otimes W\) must contain both contraction images \((\mathrm{id}\otimes\lambda)T\) and \((\lambda\otimes\mathrm{id})T\) for all linear functionals \(\lambda\). Here these images span respectively \(\langle p_1,p_2,p_3\rangle\) and \(\langle r_1-p_1,r_2-p_2,r_3-p_3\rangle\). Their sum has dimension six. Thus every common symbol alphabet for this tensor has multiplicative rank at least six. The ordinary matrix rank of \(T\) is only three; using that rank alone would miss the obstruction.

In the ordered basis \((p_1,p_2,p_3,r_1,r_2,r_3)\), the coefficient matrix is

\[
C=2\begin{pmatrix}-I_3&I_3\\0&0\end{pmatrix}.
\]

The required support rank is \(\operatorname{rank}[C\ C^{\mathsf T}]=6\). The companion [exact calculation](fishnet_support_rank.py) constructs the tensor directly from the six published words and computes both ranks using rational arithmetic.

## Consequence for a fishnet mechanism

For a fixed pair \(z,\bar z\), the ladder formula involves classical polylogarithms of \(z,\bar z\) and powers of \(\log(z\bar z)\). Its symbols therefore lie in the tensor algebra on

\[
W=\langle[z],[\bar z],[1-z],[1-\bar z]\rangle,
\qquad \dim W\leq4.
\]

Shuffle products, determinants, constant linear combinations, and word reversal all preserve this common alphabet space. A rational substitution for \(z,\bar z\) maps it to a subspace of \(V\) of dimension at most four, even when each individual substituted letter factors into many polynomials. It therefore cannot produce \(T\).

An attempted transfer of the fishnet moment proof must consequently introduce enough extra argument or kernel structure to accommodate the six-dimensional support, already at one loop. Finding such structure remains a viable route; simply identifying this form factor with a single four-point ladder-determinant algebra is ruled out under the assumptions stated above.

## Reproduction

Run from the repository root:

```sh
uv run research/antipodal-amplitude-duality/work/fishnet_support_rank.py
```

The script reports tensor rank three and joint slot-support rank six. No external Python dependency is needed. This is an exact check of the displayed algebra, not an independent computation of a QFT observable or a solution of the all-loop problem.
