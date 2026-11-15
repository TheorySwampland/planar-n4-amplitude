# Four-loop bulk boundary line

The function

\[
H_4(1,1,w)=-\partial_u\partial_v\partial_w
\mathcal E^{(4)}(1,1,w)
\]

is strictly completely monotone in $w$ for $0<w<1$. Equivalently, if

\[
\mathcal E^{(4)}(1-x,1-y,1-z)
=\sum_{i,j,n\ge0}c_{ijn}x^iy^jz^n,
\]

then

\[
\boxed{c_{11n}>0\qquad\text{for every }n\ge1.}
\]

This is a full infinite-index result for a boundary line of the bulk derivative. It is separate from the mixed-face theorem, which concerns coefficients with one index zero. It supplies a necessary boundary test for the proposed cube theorem for $H_4$ and does not prove that three-variable theorem or the full four-loop amplitude claim. The line itself lies outside $P$. The newly assembled argument remains pending independent review.

The proof combines an exact 193-term polynomial-times-HPL restriction, a uniform harmonic tail for $n\ge100000$, and rigorous enclosures for exactly its 99,999 remaining indices. No coordinate transport or interior numerical amplitude scan is used.

## Exact restriction

Use radial parameters $\alpha,\beta$, unrelated to the coupling $a$, and set

\[
(u,v,w)=(1-\alpha t,1-\beta t,1-t),\qquad
R=\sqrt{(1-\alpha-\beta)^2-4\alpha\beta(1-t)}.
\]

The square root is $\sqrt\Delta=tR$, with $R=1$ at $\alpha=\beta=0$. Work modulo $\alpha^2=\beta^2=0$. The exact radial logarithmic kernels become

\[
\begin{array}{c|c}
\text{letter}&\partial_t\log(\text{letter})\\\hline
u&-\alpha\\
v&-\beta\\
w&-1/(1-t)\\
1-u,1-v,1-w&1/t\\
y_u&-\alpha-2\alpha\beta\\
y_v&-\beta-2\alpha\beta\\
y_w&1/(1-t)+2\alpha\beta.
\end{array}
\]

[The kernel derivation](four-loop-bulk-line/kernel-proof.md) contracts the exact ordinary dlog formulas before taking the limit in the transverse parameters. This order matters: factors such as $\beta/(1-v)=1/t$ must cancel before setting $\beta=0$. [kernels.json](four-loop-bulk-line/kernels.json) retains the untruncated formulas and the four-sector matrices.

Let $M_\ell$ be the exact source coproduct matrices and define

\[
\begin{aligned}
A_0&=M_{1-u}+M_{1-v}+M_{1-w},&
A_1&=-M_w+M_{y_w},\\
C_u&=-M_u-M_{y_u},&C_v&=-M_v-M_{y_v},\\
C_{uv}&=2(-M_{y_u}-M_{y_v}+M_{y_w}),&
L(t)&=A_0/t+A_1/(1-t).
\end{aligned}
\]

For a basis vector expanded as $F_{00}+\alpha F_{10}+\beta F_{01}+\alpha\beta F_{11}$, the exact equations are

\[
\begin{aligned}
F_{00}'&=LF_{00},\\
F_{10}'&=LF_{10}+C_uF_{00},\\
F_{01}'&=LF_{01}+C_vF_{00},\\
F_{11}'&=LF_{11}+C_uF_{01}+C_vF_{10}+C_{uv}F_{00}.
\end{aligned}
\]

The first sector starts at the supplied $(1,1,1)$ constants, and the other sectors have zero constant. Every matrix lowers weight by one. Therefore the equations are solved successively by exact integration with kernels $dt/t$, $dt/(1-t)$, and $dt$. The last kernel introduces only polynomial factors multiplying ordinary binary HPLs.

[derive.py](four-loop-bulk-line/derive.py) performs this integration over rational zeta polynomials using the unchanged exact four-loop system. The physical projection is $\mathcal E^{(4)}=\mathtt{euvw}[4]/16$ in the task coupling. The highest-weight additive constant has no transverse coefficient and is omitted; every required boundary constant is of weight at most seven. In particular, no numerical interpretation of $\zeta(5,3)$ enters this derivative theorem.

The result is the exact expression

\[
B(t):=[\alpha\beta]\mathcal E^{(4)}(1-\alpha t,1-\beta t,1-t)
=\sum_{p=0}^2\sum_\omega A_{p\omega}\,t^pH_\omega(t)
=t^2\sum_{n\ge0}c_{11n}t^n,
\]

with all 193 terms recorded in [hpl.json](four-loop-bulk-line/hpl.json). Its binary-word suffix closure contains only 94 states. Exact normalization checks establish that the zero-transverse sector equals the existing physical pure-line function, the two first-transverse sectors are symmetric, $B$ has no constant or linear term, and its quadratic coefficient equals the known mixed-face coefficient

\[
c_{110}=\frac{286}{35}\zeta_2^3-\frac12\zeta_2\zeta_3+\frac54\zeta_5.
\]

The first new bulk coefficient is

\[
c_{111}=\frac{286}{35}\zeta_2^3-4\zeta_2^2
-\frac34\zeta_2\zeta_3-\frac78\zeta_2
+\frac{15}{8}\zeta_5-\frac12>0.
\]

The target function is recovered without a further normalization:

\[
H_4(1,1,1-t)=\frac{d}{dt}\left(\frac{B(t)}{t^2}\right)
=\sum_{n\ge1}n c_{11n}t^{n-1}.
\]

## Uniform coefficient tail

Write $a_\omega(n)=[t^n]H_\omega(t)$, $q=\zeta_2$, $s=\zeta_3$, and $h=H_{n-1}$. First combine every polynomial multiplier at $t=1$, so $A_\omega=\sum_pA_{p\omega}$. This retains cancellations between positive and negative shifted contributions before bounding them.

For an all-ones word, $n a_{1^{r+1}}(n)=e_r(1,1/2,\ldots,1/(n-1))$. For a word $1^r\nu$ with a convergent tail beginning in zero, positivity of the nested sums gives

\[
n a_{1^r\nu}(n)\le H_\nu(1)e_{r-1}
\le\zeta_{|\nu|}e_{r-1}.
\]

The last inequality follows from the positive multiple-zeta sum formula, whose source and convention are recorded in [the first-normal proof](four-loop-face/first-normal.md). A leading-zero word also obeys $n a_{0\nu}(n)=a_\nu(n)\le1$. The latter bound follows by replacing every exponent in its nested sum by one and using $\prod_{k=1}^{n-1}(1+1/k)=n$.

Keep positive all-ones terms, bound every negative convergent tail, and drop other nonnegative contributions. The resulting lower bound for the unshifted coefficient is $\sum_{r=0}^4 b_re_r$, where

\[
\begin{aligned}
b_0&=\frac{101}{10}q^3-\frac{63}{20}q^2-\frac q4-\frac s4-3\zeta_5-\frac{35}{8},\\
b_1&=-\frac{71}{20}q^2-2qs-\frac{3q}{4}-\frac s2+\frac{\zeta_5}{2}-\frac12,\\
b_2&=\frac{26}{5}q^2-3q,\\
b_3&=-\frac{15q}{8}-\frac{3s}{2},\\
b_4&=\frac{15}{8}(q-1).
\end{aligned}
\]

Here $b_0,b_2,b_4$ are positive and $b_1,b_3$ are negative. Using

\[
e_2\ge\frac{h^2-q}{2},\qquad
e_3\le\frac{h^3}{6},\qquad
e_4\ge\frac{h^4-6qh^2+8h+3-12q^2/5}{24},
\]

gives the explicit quartic

\[
P(h)=b_0+b_1h+\frac{b_2}{2}(h^2-q)
+\frac{b_3}{6}h^3
+\frac{b_4}{24}(h^4-6qh^2+8h+3-12q^2/5).
\]

The bounds on $e_2,e_4$ follow from Newton's identities, $H^{(2)}\le q$, $H^{(3)}\ge1$, and $H^{(4)}\le\zeta_4=2q^2/5$.

The actual coefficient uses $a_\omega(n+2-p)$, so the shifts must still be controlled. If the word has depth $d$ and first composition exponent $k$, then for $r=0,1,2$,

\[
n|a_\omega(n+r)-a_\omega(n)|
\le\frac r n\left[
\frac{kH_{n+1}^{d-1}}{(d-1)!}
+\mathbf1_{d\ge2}\frac{H_{n+1}^{d-2}}{(d-2)!}
\right].
\]

This follows by splitting the change in the outer denominator from the added terms of the inner harmonic sum. It controls the actual shifts without assuming that individual HPL Taylor coefficients are monotone.

Summing these bounds with the exact $|A_{p\omega}|$ gives a degree-five polynomial $D(X)=\sum_{j=0}^5D_jX^j$, recorded in [the tail certificate](four-loop-bulk-line/tail-bound/certificate.json). Its coefficients are positive. For $N=100000$ and $n\ge N$, directed rational harmonic sums certify $H_{N-1}>12$ and $H_{N+1}<13$. Since $H_{n+1}/n$ decreases, the shift error is bounded by

\[
R_N(h)=\frac1N\left[
\sum_{j=0}^4D_j(h+2/N)^j+13D_5(h+2/N)^4\right].
\]

Thus $n c_{11n}\ge Q(h):=P(h)-R_N(h)$. Every coefficient of $Q(12+x)$ is strictly positive. From constant through fourth degree, the certified rational lower bounds exceed

\[
63.2161,\qquad78.7900,\qquad18.2455,\qquad1.60223,\qquad0.0503526.
\]

Consequently $c_{11n}>0$ for every $n\ge100000$. [The tail proof](four-loop-bulk-line/tail-bound/proof.md) and [its exact generator](four-loop-bulk-line/tail-bound/certificate.py) retain the per-word inequalities, shift polynomial, rational zeta enclosures, and harmonic gates. No amplitude coefficient was sampled to establish this infinite tail.

## Complete finite remainder

Exactly $1\le n\le99999$ remains. The HPL coefficients satisfy the positive recurrences

\[
a_{0\omega}(m)=\frac{a_\omega(m)}m,\qquad
a_{1\omega}(m)=\frac1m\sum_{k=0}^{m-1}a_\omega(k).
\]

[The finite engine](four-loop-bulk-line/certificate.cpp) streams the 94 suffix states, stores their cumulative sums and three successive coefficient rows, and combines the exact shifted expression for $c_{11n}$. Its rational data come from [prepare-certificate.py](four-loop-bulk-line/prepare-certificate.py). All zeta inputs and subsequent arithmetic are rigorously enclosed with Arb, including the signed final linear combinations.

[The completed finite certificate](four-loop-bulk-line/certificate.json) reports 99,999 strictly positive intervals, no negative or unresolved interval, and agreement with the exact $c_{111}$ normalization above. It used 128-bit arithmetic in FLINT 3.6.0, retained at least 107 relative accuracy bits, and took 1.33 seconds. The minimum occurs at $n=99999$:

\[
c_{11,99999}\in
[0.01803141002680442789966959\ \mathbin{\pm}\ 4.49\cdot10^{-28}].
\]

[Every finite enclosure](four-loop-bulk-line/certificate-coefficient.jsonl) is retained. [The output verification](four-loop-bulk-line/verification.json) checks the exact index set, strict positivity of all printed rational lower endpoints, the adjoining finite/tail cutoffs, and source/data/code/output hashes. It does not recompute the coefficients. This is the exhaustive complement of the analytic proof, not a finite scan used to infer an infinite result.

## Consequence and scope

The polynomial-times-HPL expression converges locally uniformly for $|t|<1$. Its exact order-two zero at $t=0$ removes the apparent pole in $B(t)/t^2$. Hence termwise differentiation is valid throughout $0<t<1$. Since every $c_{11n}$ with $n\ge1$ is positive,

\[
(-1)^m\frac{d^m}{dw^m}H_4(1,1,w)>0
\qquad(m\ge0,\ 0<w<1).
\]

Permutation symmetry gives the analogous two other boundary lines. Derivatives of $H_4$ in directions transverse to these lines, the full mixed bulk theorem, the complete four-loop amplitude proposition, and the all-loop question remain open.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-bulk-line/derive.py
uv run research/six-point-complete-monotonicity/work/four-loop-bulk-line/tail-bound/certificate.py
uv run research/six-point-complete-monotonicity/work/four-loop-bulk-line/prepare-certificate.py
clang++ -O3 -std=c++17 -I/opt/homebrew/include -L/opt/homebrew/lib -Wl,-rpath,/opt/homebrew/lib research/six-point-complete-monotonicity/work/four-loop-bulk-line/certificate.cpp -lflint -lgmp -lmpfr -o /tmp/four-loop-bulk-line-certificate
/tmp/four-loop-bulk-line-certificate research/six-point-complete-monotonicity/work/four-loop-bulk-line/certificate-data.txt 99999 128 research/six-point-complete-monotonicity/work/four-loop-bulk-line/certificate
uv run research/six-point-complete-monotonicity/work/four-loop-bulk-line/verify-certificate.py
```

The Homebrew include/library paths identify the local FLINT installation and may be replaced by another compatible installation. The original source, prior face and line results, numerical transport files, and research status were not modified by this task.
