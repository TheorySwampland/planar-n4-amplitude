# Exact three-index coefficient recurrence

The actual four-loop amplitude admits a finite coefficient recurrence around $(1,1,1)$ that divides only by the positive Taylor degree. The square-root degeneration does not require division by the vanishing Gram polynomial. The construction below also gives an exact finite HPL expression for every fixed-pair generating function

\[
F_{ij}(t)=t^{i+j}\sum_{n\ge0}c_{ijn}t^n,
\qquad
\mathcal E^{(4)}(1-x,1-y,1-z)=\sum c_{ijn}x^iy^jz^n.
\]

This is a structural setup for the remaining bulk proof, not a sign theorem. No coefficient box or numerical point scan is evaluated here. The source is the unchanged projected exact four-loop coproduct system, with physical normalization $\mathcal E^{(4)}=\mathtt{euvw}[4]/16$ in the task coupling $a$.

## Radial projection

Set

\[
u=1-\alpha t,\quad v=1-\beta t,\quad w=1-t,
\qquad
Q=(1-\alpha-\beta)^2-4\alpha\beta(1-t),\quad R=\sqrt Q.
\]

Then $\sqrt\Delta=tR$, with the branch $R=1$ at $\alpha=\beta=0$. The radial parameters are unrelated to the coupling. The exact dlog kernels, already derived without transverse truncation in [the bulk-line kernel proof](../four-loop-bulk-line/kernel-proof.md), are

\[
\begin{aligned}
K_u&=-\frac\alpha{1-\alpha t},&
K_v&=-\frac\beta{1-\beta t},&K_w&=-\frac1{1-t},\\
K_{1-u}&=K_{1-v}=K_{1-w}=\frac1t,\\
K_{y_u}&=-\frac{\alpha(1-\alpha+\beta)}{(1-\alpha t)R},&
K_{y_v}&=-\frac{\beta(1+\alpha-\beta)}{(1-\beta t)R},&
K_{y_w}&=\frac{1-\alpha-\beta}{(1-t)R}.
\end{aligned}
\]

These formulas are applied to the combined function differential with its supplied boundary conditions. Removable factors are canceled before setting a radial parameter to zero.

The full inverse-root expansion is a finite sum at every pair of indices:

\[
[\alpha^i\beta^j]R^{-1}
=\sum_{m=0}^{\min(i,j)}
\frac{(i+j)!}{m!^2(i-m)!(j-m)!}(1-t)^m.
\]

For $i,j\ge1$, put $N=i+j$ and

\[
h_{ij}(z)=\sum_{r=0}^{\min(i,j)-1}
\binom{i-1}{r}\binom{j-1}{r}z^r.
\]

The three mixed parity kernels simplify further:

\[
\begin{aligned}
-[\alpha^i\beta^j]K_{y_u}
&=\frac{2i}{N}\binom Ni h_{ij}(1-t),\\
-[\alpha^i\beta^j]K_{y_v}
&=\frac{2j}{N}\binom Ni h_{ij}(1-t),\\
[\alpha^i\beta^j]K_{y_w}
&=\frac{2ij}{N}\binom Ni
\sum_r\frac{\binom{i-1}{r}\binom{j-1}{r}}{r+1}(1-t)^r.
\end{aligned}
\]

[The radial kernel proof](radial-kernel.md) establishes these identities for arbitrary indices. Thus the mixed kernel matrix at displacement $(i,j)$ is

\[
\frac2N\binom Ni\sum_r
\binom{i-1}{r}\binom{j-1}{r}(1-t)^r
\left[-iM_{y_u}-jM_{y_v}+\frac{ij}{r+1}M_{y_w}\right].
\]

The pure transverse displacements are simpler: at $(i,0)$ the matrix kernel is $-t^{i-1}(M_u+M_{y_u})$, and at $(0,j)$ it is $-t^{j-1}(M_v+M_{y_v})$. The unshifted sector uses

\[
A_0/t+A_1/(1-t),\qquad
A_0=M_{1-u}+M_{1-v}+M_{1-w},\quad A_1=-M_w+M_{y_w}.
\]

These are explicit finite sums, with no square-root manipulation remaining at a requested transverse order.

## Finite HPL projection

For each source weight and pair $(i,j)$, convolve the displayed kernel displacements with lower-weight sectors, then integrate in $t$. The unshifted sector starts at the exact author-basis boundary constants; every nonzero transverse sector starts at zero. Polynomial kernels require only integrals

\[
J_p(\omega)=\int_0^t s^pH_\omega(s)\,ds,
\qquad p\ge0.
\]

Integration by parts reduces $J_p$ to polynomial-times-HPL expressions of no greater HPL word length. The kernels $dt/t$ and $dt/(1-t)$ each increase word length by at most one. Every nonzero transverse sector requires at least one polynomial-kernel insertion. Consequently, at physical weight eight,

\[
F_{ij}(t)=\sum_{p=0}^{i+j}\sum_{|\omega|\le7}
A^{ij}_{p\omega}\,t^pH_\omega(t)
\qquad(i+j>0),
\]

where each nonempty word ends in one and the coefficients are exact rational polynomials in the supplied lower-weight zeta constants. There are at most 128 binary HPL slots, including the empty word, independently of $i,j$. Polynomial degree grows only to $i+j$. The weight-eight additive amplitude constant does not enter these sectors. [The coefficient derivation](radial-coefficient-proof.md) records the degree induction and vector/scalar recurrences in detail.

[recurrence.py](recurrence.py) implements arbitrary fixed-pair projections using exact rational arithmetic and the established polynomial-HPL integrator. The bounded $(2,2)$ construction produced [the exact generating function](recurrence-projection-2-2.json)

\[
F_{22}(t)=t^4\sum_{n\ge0}c_{22n}t^n
\]

with 333 nonzero polynomial-times-HPL terms in 1.46 seconds. The maximum polynomial degree is four and maximum word length is seven. Exact implementation checks establish agreement of its embedded $(1,1)$ sector with the completed bulk-line expression, vanishing below the required $t^4$ order, and the known $c_{220}$ face normalization. No new Taylor coefficient sign was evaluated. [The kernel data](recurrence-kernel-2-2.json) and [run record](recurrence-run-2-2.log) are retained with the source hashes in the projection.

For any such expression, every third-index coefficient follows from

\[
c_{ijn}=\sum_{p,\omega}A^{ij}_{p\omega}
a_\omega(n+i+j-p),\qquad
a_\omega(m)=[t^m]H_\omega(t).
\]

The two HPL coefficient recurrences use only suffix values and prefix sums. This gives an exact all-$n$ object for each pair rather than a derivative cutoff. The same harmonic and shift-error methods used for $c_{11n}$ can therefore be applied to new fixed pairs, but no such sign proof is asserted here for $(2,2)$ or for arbitrary pairs.

## Recurrence without Gram division

A second form avoids the growing transverse kernel convolution entirely. Split the exact author basis by parity. Write $E$ for even states and

\[
O=G_{\rm odd}/R.
\]

The normalization is by $R$, not by $\sqrt\Delta=tR$. In particular, every odd state still has zero initial constant. Let $D=t\partial_t$, and define the ordinary Euler matrix operator and parity numerator operator

\[
\begin{aligned}
\mathscr L={}&A_0
-\frac{\alpha t}{1-\alpha t}M_u
-\frac{\beta t}{1-\beta t}M_v
-\frac{t}{1-t}M_w,\\
\mathscr Y={}&-\frac{\alpha t(1-\alpha+\beta)}{1-\alpha t}M_{y_u}
-\frac{\beta t(1+\alpha-\beta)}{1-\beta t}M_{y_v}
+\frac{t(1-\alpha-\beta)}{1-t}M_{y_w}.
\end{aligned}
\]

Using $D R/R=2\alpha\beta t/Q$ gives the exact equations

\[
\boxed{
\begin{aligned}
D E&=\mathscr L_{ee}E+\mathscr Y_{eo}O,\\
Q D O&=Q\mathscr L_{oo}O-2\alpha\beta t\,O+\mathscr Y_{oe}E.
\end{aligned}}
\]

The block subscripts select the parity of the output and input states. [The structural data](recurrence-gram-free.json) infer parity from every exact source matrix entry and retain the source hashes and block counts: 390 states are even and 52 are odd. One isolated weight-seven period state is anchored as even by its nonzero boundary value; every odd boundary value is exactly zero. The normalization is an exact change of basis in the formal ring around $\alpha=\beta=0$, where $Q$ has constant term one. No assumption about positivity of the normalized odd functions is made.

Here

\[
Q=1-2\alpha-2\beta+\alpha^2+\beta^2-2\alpha\beta+4\alpha\beta t.
\]

Let $o^r_{ij,n}$ be a coefficient of odd state $r$, and let $q_{abc}$ be the seven coefficients of $Q$. If

\[
S=Q\mathscr L_{oo}O-2\alpha\beta t\,O+\mathscr Y_{oe}E,
\]

then, for $n>0$,

\[
\boxed{
n o^r_{ij,n}=S^r_{ij,n}
-\sum_{(a,b,c)\ne(0,0,0)}
q_{abc}(n-c)o^r_{i-a,j-b,n-c}.}
\]

Negative indices mean zero. Each self-state term on the right has strictly smaller transverse degree $i+j$, and all matrix couplings lower source weight. Thus the update is triangular; the only division is by $n$. The apparent singularity of the Gram determinant at the cube vertex never becomes a coefficient denominator.

The three rational kernels are prefix-sum operators. For example,

\[
(P_\alpha f)_{ij,n}
=\sum_{d\ge1}f_{i-d,j,n-d}
=f_{i-1,j,n-1}+(P_\alpha f)_{i-1,j,n-1},
\]

and similarly for $P_\beta$, while

\[
(P_t f)_{ij,n}=f_{ij,n-1}+(P_t f)_{ij,n-1}.
\]

These correspond to $\alpha t/(1-\alpha t)$, $\beta t/(1-\beta t)$, and $t/(1-t)$. Multiplication by the remaining linear factors and by $Q$ uses only finitely many neighboring coefficients. One may process increasing $n$, then increasing source weight, then increasing transverse degree. For a rectangle $0\le i\le I$, $0\le j\le J$, storage is $O(442(I+1)(J+1))$ and does not grow with the number of processed $n$ values. The work per coefficient uses the fixed sparse source matrices and a bounded number of index shifts; it has no additional convolution over all transverse displacements. By the amplitude's permutation symmetry, the two smaller target indices can be assigned to the transverse rectangle and the largest index streamed.

The physical target is even, so its output coefficient obeys

\[
c_{ijk}=[\alpha^i\beta^j t^{i+j+k}]\mathcal E^{(4)}
(1-\alpha t,1-\beta t,1-t).
\]

The finite-band system is therefore a direct setup for the entire all-positive-index amplitude sector, with the original normalization and all lower-weight compensations retained. This update is derived and its source blocks are checked, but it has not yet been implemented as a numerical or interval coefficient engine. The completed computation in this task is the exact HPL projection described above.

## Remaining sign problem

The radial coefficient formulas have positive coefficients in powers of $1-t$, but this does not make the Taylor update positive. For example,

\[
-[\alpha^2\beta^2]K_{y_u}=12-6t,
\qquad [\alpha^2\beta^2]K_{y_w}=18-6t.
\]

Their ordinary Taylor coefficients already have both signs. The exact source matrices are also signed, and the finite-band odd recurrence contains signed neighboring coefficients. A proof still needs a cone preserved by the combined updates, quantitative compensation between source states, or uniform bounds on the resulting coefficient functions. Pointwise positivity of the scalar radial kernels alone cannot establish that conclusion.

The two forms serve complementary purposes: the fixed-pair HPL expression exposes harmonic asymptotics and finite tail bounds, while the finite-band system gives bounded-memory coefficient propagation and a compact target for invariant inequalities. Neither is substituted for a proof of the full four-loop bulk premise.

## Reproduction

The completed bounded projection can be regenerated from the repository root with

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-bulk/recurrence.py --i 2 --j 2
```

The script declares `sympy` and `gmpy2` dependencies and writes only the new recurrence artifacts. Other positive fixed pairs use the same exact code. [The provenance manifest](recurrence-manifest.json) binds the exact source, code, proof, and projection artifacts. No large rectangle was launched, and no previous source, certificate, transport result, or research-status file was modified.
