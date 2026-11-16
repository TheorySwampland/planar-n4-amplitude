# Positive HPL cone for the moment density

Research date: 2026-11-15. There is an exact positive trailing-zero reduction, together with complementary-integral and zero-deletion inequalities, for every binary HPL needed by the fixed-pair density. These lemmas are uniform in the transverse indices. Applied to the exact \(\mathcal W_{11}\) expression, the simplest coefficientwise positive-kernel criterion fails: the coefficient of \(H_{010101}(r)\) is exactly \(-7r/2\). This is an obstruction to that certificate, not a negative density value. No all-index density theorem or additional numerical scan is inferred here.

The [exact moment representation](coefficient-density.md) is

\[
c_{ijk}=\int_0^1r^{k-1}\mathcal W_{ij}(r)\,dr,
\qquad i,j,k\ge1.
\]

The source density is already inverted and normalized in the scanner's read-only [density/w11.json](density/w11.json). The present calculation only reorganizes its real HPL expression; it does not redo the analytic continuation or alter its period constants.

## Positive trailing-zero reduction

Put \(L=-\log r\), so \(L>0\) for \(0<r<1\), and use the usual positive kernels

\[
T_0f(r)=\int_0^r\frac{f(t)}t\,dt,\qquad
T_1f(r)=\int_0^r\frac{f(t)}{1-t}\,dt
\]

whenever the integrals converge. If a nonempty binary word \(v\) ends in one, then \(H_v(r)>0\).

Let \(w\) be any binary word ending in one, and let \(q\ge0\). With shuffle multiplicities retained,

\[
\boxed{
(-1)^qH_{w0^q}(r)
=\sum_{j=0}^q\frac{L^{q-j}}{(q-j)!}
\sum_{\substack{\eta\in w\shuffle0^j\\\eta\text{ ends in }1}}
H_\eta(r).
}
\tag{1}
\]

Every coefficient and every function on the right is nonnegative. Pure-zero words are handled separately by \(H_{0^q}=(-1)^qL^q/q!\); the empty word is one. Examples are

\[
-H_{10}=LH_1+H_{01},\qquad
-H_{010}=LH_{01}+2H_{001},
\]

\[
H_{100}=\frac{L^2}{2}H_1+LH_{01}+H_{001}.
\]

For a direct proof, write \(H_{w0^q}\) as the iterated integral for \(w\), whose innermost coordinate is \(t\), followed by \(H_{0^q}(t)=\log^q(t)/q!\). After multiplying by \((-1)^q\), split

\[
-\log t=L+\log(r/t).
\]

The binomial expansion gives the outer factor \(L^{q-j}/(q-j)!\). The remaining \(\log^j(r/t)/j!\) is the positive ordered integral of \(j\) zero-kernel variables between \(t\) and \(r\). Ordering those variables relative to the variables already belonging to \(w\) gives precisely the shuffles ending in the original final one. Repeated zeros account for the shuffle multiplicities. This proof applies at every weight and does not assign a finite value to a divergent endpoint.

Thus every density term can be converted exactly to the fixed positive kernels

\[
L^mH_v(r),\qquad v=\varnothing\text{ or }v\text{ ending in }1.
\]

For the present density these have total HPL/log weight at most six, independent of \(i,j\).

## Complementary kernel

Let \(v\) begin in zero and end in one. Its endpoint

\[
\zeta_v:=H_v(1)
\]

is a convergent multiple zeta value, and

\[
\boxed{\zeta_v-H_v(r)=\int_r^1\frac{H_{v'}(t)}t\,dt\ge0,}
\tag{2}
\]

where \(v'\) is obtained by deleting the first zero. No regularized value of a leading-one word is used in this inequality.

The useful prefixed version is

\[
\boxed{\zeta_vH_p(r)-H_{pv}(r)
=T_p(\zeta_v-H_v)(r)\ge0,}
\tag{3}
\]

for \(p\) empty or ending in one. This condition on \(p\) ensures that the integral of its constant part converges at zero. In particular,

\[
C_{a,v}(r):=\zeta_v\frac{[-\log(1-r)]^a}{a!}-H_{1^av}(r)\ge0.
\]

These complementary kernels can absorb a negative HPL term into a positive endpoint tail plus an explicit period-times-log term. They preserve the full constant cost of that rearrangement. Every admissible endpoint through weight six is supplied exactly by the scanner's [MZV reduction](density/mzv-reduction.json), so no divergent or numerical endpoint substitution is needed.

## Zero deletion and finite power bound

For a binary word \(v\) ending in one, put \(d=\#1(v)\ge1\). Its Taylor series has nonnegative coefficients and starts at power \(r^d\). Therefore

\[
H_{0v}(r)=\sum_{n\ge d}\frac{a_n}{n}r^n
\le\frac1dH_v(r).
\]

Transport through any binary prefix \(p\) gives

\[
\boxed{\frac1dH_{pv}(r)-H_{p0v}(r)\ge0.}
\tag{4}
\]

Unlike (3), this difference vanishes at zero sufficiently fast, so every binary prefix is permitted. Each transported integral remains convergent.

If \(v\) also starts in zero, its convergent endpoint gives the sharper power-dependent upper bound

\[
\boxed{H_v(r)\le r^d\zeta_v.}
\tag{5}
\]

Indeed \(r^n\le r^d\) for \(n\ge d\), so the positive Taylor series proves (5) term by term. A lower bound is

\[
H_v(r)\ge a_dr^d,
\qquad
a_d=\prod_{j=1}^{|v|}\frac1{\#1(v_jv_{j+1}\cdots v_{|v|})}>0.
\tag{6}
\]

The suffix counts are nonzero because \(v\) ends in one. Formula (6) follows by integrating the leading term successively with the zero or one kernel. These bounds supply rational-power and period-tail generators for a stronger finite cone. The elementary inequality \(L\ge1-r\) can likewise be multiplied by any positive kernel above.

## Polynomial coefficient certificate

After (1), write a density as

\[
\mathcal W_{ij}(r)=\sum_{m,v}P^{ij}_{m,v}(r)L^mH_v(r).
\]

A sufficient certificate is nonnegativity of every coefficient polynomial on \([0,1]\). If

\[
P(r)=\sum_{k=0}^Na_kr^k
=\sum_{j=0}^Nb_j\binom Nj r^j(1-r)^{N-j},
\]

then

\[
b_j=\sum_{k=0}^j a_k\frac{\binom jk}{\binom Nk}.
\]

Nonnegative Bernstein coefficients give an immediate proof. The same procedure can be applied after introducing any finite collection of positive differences (2)–(6). It is uniform in \(i,j\): the positive kernel lemmas are unchanged, while the source recurrence supplies the coefficient polynomials and their degree bound. No uniform inequality for those index-dependent coefficients is proved here.

## Exact \(\mathcal W_{11}\) outcome

The exact 261-term input becomes 121 groups \(P_{m,v}(r)L^mH_v(r)\), with coefficient-polynomial degree at most two. Of these, 37 have nonnegative Bernstein coefficients. The other 84 have a rigorously negative endpoint coefficient, so their coefficient polynomials fail to be nonnegative in an adjacent open subinterval. No sign remained undecided.

The simplest obstruction is independent of every period enclosure:

\[
\boxed{P_{0,010101}(r)=-\frac72r<0\qquad(0<r<1).}
\]

For example, another coefficient is \(P_{0,000001}(r)=7r^2-55r/2<0\). Increasing the Bernstein degree cannot make either negative polynomial nonnegative. Thus the direct coefficientwise criterion in this canonical trailing-zero normal form does not prove the density's sign. Grouping through additional positive differences, or a separate uniform enclosure of the full combination, is required. The negative coefficient alone gives no negative value of the full density.

The coefficient signs involving periods use the exact integral-test intervals

\[
\sum_{n=1}^Nn^{-s}+\frac1{(s-1)(N+1)^{s-1}}
<\zeta_s<
\sum_{n=1}^Nn^{-s}+\frac1{(s-1)N^{s-1}},\qquad s>1.
\]

Signed polynomial interval evaluation in \(\zeta_2,\zeta_3,\zeta_5\) certifies each reported sign using exact fractions, with at most 1024 summands. This is a finite test of coefficient constants, not a scan of density values or Mellin moments.

## Artifact and scope

A subsequent bounded comparison used the already available exact \(\mathcal W_{22}\) density, without a new sign scan. Its same normal form has 122 groups and polynomial degree at most four. No constant multiple of \(\mathcal W_{11}\) repairs its coefficientwise cone: for the coefficient of \(H_{1101}\),

\[
P^{22}_{0,1101}(0)=-\frac3{32},\qquad P^{11}_{0,1101}(0)=0.
\]

Therefore the corresponding coefficient of \(\mathcal W_{22}-c\mathcal W_{11}\) is negative in a neighborhood of zero for every fixed constant \(c\). Another uncancellable coefficient is

\[
P^{22}_{0,01111}(1)=-\frac34,\qquad P^{11}_{0,01111}(1)=0.
\]

There are also incompatible necessary bounds: the \(L^4H_1\) coefficient at \(r=1\) requires \(c\ge23/4\), whereas the \(H_{0111}\) coefficient at \(r=0\) requires \(c\le-11/8\). All these numbers are rational. [density-sign-cone-comparison.json](density-sign-cone-comparison.json) records the exact endpoint coefficients and both input hashes. This excludes only the coefficientwise comparison shortcut; it gives no conclusion about the pointwise sign of \(\mathcal W_{22}-c\mathcal W_{11}\) or either density separately.

[density-sign-cone.py](density-sign-cone.py) implements (1), exact grouping, Bernstein conversion, and rational period-sign bounds. [density-sign-cone.json](density-sign-cone.json) retains the source hash, every grouped coefficient polynomial, its certificate, and the exact failures. The source density files remain read-only. Reproduce the bounded diagnostic with

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-bulk/density-sign-cone.py research/six-point-complete-monotonicity/work/four-loop-bulk/density/w11.json
```

No large linear-programming search was completed in this batch. The durable result here is the positive-kernel machinery and the exact limitation of the simplest cone. The parallel [endpoint and continuous-interval proof](density-sign.md) establishes \(\mathcal W_{11}>0\) and hence \(c_{11k}>0\) for every \(k\ge1\). That result concerns the pair \((i,j)=(1,1)\); it does not establish positivity for arbitrary transverse indices.
