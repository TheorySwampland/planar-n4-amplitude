# Uniform Born small-pair residue

The factorized FFOPE terminal gives a uniform residue functional for **any number of small conjugate fermion pairs attached to a fixed large-particle pair**. Its measure, Vandermonde factor, factorial, and large-pair normalization can be derived before evaluating the residues. The remaining object is a linear contraction of the single creation-pentagon tensor, with a joint small-sheet contour. It is not the hexagon matrix norm appearing in the standard auxiliary-root integral.

This produces the required all-level input for a separate-charge/descendant lift. It does not prove a closed hypergeometric block or resum the residue functional. The scalar mixed-tensor convention retains the qualification in [next-twist-normalization.md](next-twist-normalization.md). All formulas are conditional on the published factorized terminal ansatz and its sheet-aware delta pairings.

## Single creation-tensor contraction

Let \(\Pi_N^{\mathbf A}{}_{\mathbf B}(\mathbf u;\mathbf v)\) be the **single** creation-pentagon matrix for the ordered state

\[
\psi^{A_1}(u_1)\cdots\psi^{A_N}(u_N)
\bar\psi_{B_1}(v_1)\cdots\bar\psi_{B_N}(v_N),
\]

in the same physical normalization as the two- and four-fermion matrices in appendix E of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2). All dynamical one-particle pentagon factors are stripped from \(\Pi_N\). Write \(w_0\) for order reversal. Define

\[
\boxed{\mathcal M_N(\mathbf u)=
\sum_{A_1,\ldots,A_N=1}^{4}
\Pi_N^{A_1\ldots A_N}{}_{A_N\ldots A_1}
(\mathbf u;w_0\mathbf u),\qquad \mathcal M_0=1.}
\tag{1}
\]

This is precisely the contraction selected by the direct terminal pairing \(u_i=v_{N+1-i}\). If

\[
\Pi_N=\sum_{\sigma\in S_N}\pi_\sigma
\prod_i\delta^{A_i}_{B_{\sigma(i)}},
\]

then (1) is equivalently

\[
\mathcal M_N(\mathbf u)=
\sum_{\sigma\in S_N}4^{c(w_0\sigma)}
\pi_\sigma(\mathbf u;w_0\mathbf u),
\tag{2}
\]

where \(c\) counts permutation cycles. In particular, the matrix contraction already includes all flavor multiplicities; it must not be multiplied by another \(4^N\).

The first two values, in the independently checked convention, are

\[
\boxed{\mathcal M_1=2,\qquad
\mathcal M_2(u_1,u_2)=
\frac{4(u_1-u_2)^2+22}{[(u_1-u_2)^2+1][(u_1-u_2)^2+4]}.}
\tag{3}
\]

For \(N=2\), equation (2) gives \(4\pi_1+16\pi_2\), exactly the matrix used in [the fermion attachment normalization](next-twist-fermion-normalization.md). The generic ordered tensor is addressed by the twisted-component and Watson construction in section 2.2 and the creation continuation in section 3 of [Matrix Pentagons, arXiv:1607.06555v3](https://arxiv.org/abs/1607.06555v3). The accompanying `TensorSU4.nb` contains the rational Watson/mirror solver. Those rules offer an algorithm at a specified \(N\); neither that algorithm nor (1) is an already evaluated uniform formula for the contracted matrix at arbitrary \(N\). Phase conventions must be retained when converting its tensor to the physical FFOPE convention.

## Gluon bound pair with arbitrary small-pair number

Let a conjugate gluon bound pair have positive charge \(a\), shared large rapidity \(r\), and normalized Born density \(\rho_a(r)\) from [bound-pair-leading-log.md](bound-pair-leading-log.md). Attach \(n\) small fermion–antifermion pairs, with paired rapidities \(\mathbf t=(t_1,\ldots,t_n)\). Define \(\Delta(\mathbf t)=\prod_{i<j}(t_i-t_j)\). The normalized multiplier is

\[
\boxed{\mathcal R_{a,n}(r)=
\frac{(-1)^n}{n!}
\oint_{\mathcal C_S^{[n]}}
\prod_{i=1}^{n}\frac{dt_i}{2\pi}
\frac{\displaystyle\prod_i t_i^2\,\Delta(\mathbf t)^2}
{\displaystyle\prod_i[(r-t_i)^2+a^2/4]}
\,\mathcal M_n(\mathbf t).}
\tag{4}
\]

The empty integral gives \(\mathcal R_{a,0}=1\). The source of every factor is fixed:

* The \(n!\) equivalent terminal pairings cancel one of the two identical-particle factorials \((n!)^2\), leaving \(1/n!\).
* Each surviving small measure supplies \(-1\) at Born order.
* Four mixed gluon/small-fermion pentagons for pair \(i\) give the inverse factor \(t_i^2/[(r-t_i)^2+a^2/4]\).
* The two ordered same-helicity pentagons connecting small pairs \(i,j\) multiply to \((t_i-t_j)^{-2}\), while the conjugate pentagons equal one at Born order. Their inverse gives \(\Delta(\mathbf t)^2\).
* Since gluons are \(SU(4)\) singlets, their presence does not change the fermion matrix contraction \(\mathcal M_n\).

These statements follow from the multi-particle FF pairing rule in section 4.2 of arXiv:2112.10569v2 and the small-sheet pentagons and measures in [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), with the mixed bound-state prefactors of [arXiv:1508.02987v2](https://arxiv.org/abs/1508.02987v2). The mixed convention factors cancel in each complete conjugate-pair product, as in the independently normalized \(a=1,n=1\) calculation.

Equation (4) gives the actual all-\(n\) residue measure within those assumptions. It does not replace \(\mathcal M_n\) by a product of one-pair constants.

## Large fermion pair with arbitrary small-pair number

For one large fermion–antifermion pair and \(n\) small pairs, the same contracted matrix is needed with \(N=n+1\). The normalized multiplier relative to \(\rho_\psi=2\pi^2\operatorname{csch}^2\pi r\) is

\[
\boxed{\mathcal R_{\psi,n}(r)=
\frac{(-1)^n}{2n!}
\oint_{\mathcal C_S^{[n]}}
\prod_{i=1}^{n}\frac{dt_i}{2\pi}
\left(\prod_i t_i^2\right)\Delta(\mathbf t)^2
\,\mathcal M_{n+1}(r,\mathbf t).}
\tag{5}
\]

The normalization is not inferred from the gluon expression. The full state initially has \(N\) identical fermions and \(N\) identical antifermions. The \(N!\) terminal pairings and \(N\) choices of the surviving large pair give

\[
\frac{N!\,N}{(N!)^2}=\frac1{n!}.
\tag{6}
\]

The localized large measure and conjugate pentagon supply \(\rho_\psi/2\); the missing factor two is contained in \(\mathcal M_1=2\). Hence \(\mathcal R_{\psi,0}=1\) exactly. Large/small cross pentagons give \(t_i^2\), and small/small cross pentagons give the same Vandermonde as in (4). At \(n=1\), (5) reproduces the independently normalized multiplier \(5r^2/4-2ir-1/2\).

## Scalar counterpart

The scalar parent retains two independent large rapidities \(r,s\). Choose the ordered creation tensor

\[
\Pi_{\phi,n}^{\mathbf A;ij}{}_{\mathbf B}
(\mathbf t;r,s;\mathbf v)
\]

for \(n\) fermions, the two scalars, and \(n\) antifermions. Strip the same dynamical pentagon factors as in (4)–(5), and use the physical standalone scalar-pair creation matrix \(\Pi_{\phi,0}^{ij}(r,s)\). Define the normalized linear contraction

\[
\boxed{\mathcal M_n^\phi(r,s;\mathbf t)=
\frac{
\displaystyle\sum_{i=1}^{6}\sum_{A_1,\ldots,A_n=1}^{4}
\Pi_{\phi,n}^{\mathbf A;ii}{}_{w_0\mathbf A}
(\mathbf t;r,s;w_0\mathbf t)
}{\displaystyle\sum_{i=1}^{6}\Pi_{\phi,0}^{ii}(r,s)}.}
\tag{7}
\]

Then \(\mathcal M_0^\phi=1\), and the scalar residue functional is

\[
\boxed{\mathcal R_{\phi,n}(r,s)=
\frac{(-1)^n}{n!}
\oint_{\mathcal C_S^{[n]}}
\prod_{i=1}^{n}\frac{dt_i}{2\pi}
\left(\prod_i t_i^2\right)\Delta(\mathbf t)^2
\,\mathcal M_n^\phi(r,s;\mathbf t).}
\tag{8}
\]

The scalar flavor trace and scalar symmetry factor \(1/2\) cancel between this channel and its parent. No multi-scalar FF transition with more than two scalars is needed: the terminal is the two-scalar transition times the small conjugate-pair transitions. The nontrivial additional object is the **mixed creation tensor** in (7).

For the convention selected in [next-twist-normalization.md](next-twist-normalization.md),

\[
\mathcal M_1^\phi(r,s;t)=
\frac{2(t-r)(t-s)+21/2}{[(t-r)^2+9/4][(t-s)^2+9/4]}.
\tag{9}
\]

Equation (8) then gives

\[
\mathcal R_{\phi,1}
=-\frac12-i(r+s)+\frac{5(r+s)^2}{2[(r-s)^2+9]}.
\]

The scalar dynamical/matrix sign conversion remains the already documented qualification. Formula (7) specifies exactly which full physical tensor and normalization are required; the negative standalone scalar matrix in one appendix must not silently be divided into a mixed tensor written in a different convention.

## Joint contour and the first interaction

The notation \(\mathcal C_S^{[n]}\) means the joint small-sheet contour inherited from the finite-coupling ordered OPE, including the ordering/prescriptions for relative poles. It does **not** mean independently replacing each integral by a real-line finite part. At one small pair the contour deforms to finite circles around the known lower poles. At several pairs, the matrix factor also has singular divisors \(t_i-t_j=\pm i,\pm2i,\ldots\). Choosing all residue strings and their relative orientations requires the joint prescription. The one-effective-particle string analysis in section 2 of [arXiv:1606.00423v1](https://arxiv.org/abs/1606.00423v1) illustrates this issue but is not a proof of the two-effective-particle FFOPE resummation.

Already the known \(\mathcal M_2\) gives the exact interaction

\[
\boxed{(t_1-t_2)^2\mathcal M_2(t_1,t_2)
=4-\frac6{(t_1-t_2)^2+1}+\frac8{(t_1-t_2)^2+4}.}
\tag{10}
\]

The right side is not the product \(\mathcal M_1\mathcal M_1=4\). Thus independent attachment/exponentiation would omit finite relative-pole contributions. Equation (10) does not exclude a nontrivial eventual hypergeometric resummation, but such a resummation cannot be inferred by iterating the one-pair residue. No unverified two-pair contour coefficient is used as a physical prediction here.

The auxiliary-root integral in arXiv:1606.00423v1 computes the matrix contraction of **two pentagons** in the hexagon POPE. The FFOPE residue requires (1) or (7), a single creation tensor contracted with the terminal pairing. The difference is visible already for one fermion pair: the single creation matrix trace is \(4i/(u-v+2i)\), whereas the hexagon creation/annihilation matrix factor is \(4/[(u-v)^2+4]\). At the terminal delta they evaluate to two and one, respectively. Therefore the hexagon matrix integral cannot simply be inserted into (4)–(8); an additional projection or integral identity must first relate the two contractions.

## Why the ordinary block is insufficient input

The one-pair gluon-bound-state residue can be evaluated for every \(a\):

\[
\boxed{\mathcal R_{a,1}(r)
=-2i\operatorname{Res}_{t=r-ia/2}
\frac{t^2}{(r-t)^2+a^2/4}
=-\frac{(a+2ir)^2}{2a}.}
\tag{11}
\]

This agrees with the first coefficient of

\[
T^{2a}\,{}_2F_1(a+2ir,a+2ir;2a;-T^2),
\]

explaining why a single ordinary block appears plausible. The corresponding first coefficient for a twist-two pair with total \(m=r+s\) is \(-1/2-im+m^2/2\). The independently found fermion and calibrated scalar attachment factors instead have quadratic terms \(5m^2/16\) and \(5m^2/[2((r-s)^2+9)]\).

The [boundary analysis](two-particle-descendant-block.md) identifies the precise missing hypothesis. Section 5.2 of [arXiv:1102.0062v1](https://arxiv.org/abs/1102.0062v1) derives the hypergeometric recurrence using the hexagon boundary geometry and its compensating conformal transformation. The recurrence is

\[
4n(h+n-1)c_n+(h+2n-2+2im)^2c_{n-1}=0.
\tag{12}
\]

The existence of an \(SL(2)_\tau\) representation fixes descendant norms but does not impose the same boundary overlap on the wrapped FF terminal. For a fixed irreducible primary, the general descendant coefficient instead has the form \(f_n p_n/[n!(h)_n]\), with separate terminal and creation overlaps. A wrapped-terminal Ward identity is required to replace both overlaps by the hexagon Pochhammer factors.

If that extra Ward identity is assumed, the twist-four excesses over the single twist-two block are

\[
\Delta_F=0,\qquad \Delta_\psi=-\frac{3m^2}{16},\qquad
\Delta_\phi=-\frac{m^2[(r-s)^2+4]}{2[(r-s)^2+9]}.
\tag{13}
\]

They would then be new-global-primary contributions. Without the Ward identity, (13) establishes only failure of the transplanted block; it cannot distinguish new-primary mixing from a different terminal descendant overlap. A two-particle tensor product in any case permits an infinite tower of global Casimir primaries and multiplicity labels. The relative rapidity and that primary/attachment information must not be erased before the contraction is understood.

## Separate activity lift

Introduce independent formal activities \(Q\) and \(Z\): \(Q^a\) marks the large gluon-bound-pair charge, while \(Z^n\) marks the number of small conjugate pairs. The scalar and fermion parents have \(Q\)-degree one. Define

\[
\mathscr D_a(Z;r)=\sum_{n\ge0}Z^n\mathcal R_{a,n}(r),\quad
\mathscr D_\psi(Z;r)=\sum_{n\ge0}Z^n\mathcal R_{\psi,n}(r),\quad
\mathscr D_\phi(Z;r,s)=\sum_{n\ge0}Z^n\mathcal R_{\phi,n}(r,s).
\tag{14}
\]

These are formal residue series, not asserted closed analytic functions. The Born highest-log moment generator before physical specialization is

\[
\begin{aligned}
\mathscr G(\lambda;Q,Z;A)={}&
\sum_{a\ge1}Q^a\int\frac{dr}{2\pi}\rho_a(r)A^{2ir}
e^{\lambda\gamma_{1+a/2}(r)/2}\mathscr D_a(Z;r)\\
&+Q\int\frac{dr}{2\pi}\rho_\psi(r)A^{2ir}
e^{\lambda\gamma_1(r)/2}\mathscr D_\psi(Z;r)\\
&+Q\int\frac{dr\,ds}{(2\pi)^2}\rho_\phi(r,s)A^{i(r+s)}
e^{\lambda[\gamma_{1/2}(r)+\gamma_{1/2}(s)]/4}\mathscr D_\phi(Z;r,s).
\end{aligned}
\tag{15}
\]

Every small fermion has \(E_S=1+O(g^6)\) and zero Born momentum, so the one-loop evolution in (15) depends on the large charge/species and rapidities, while \(n\) changes the bare twist and source only. This is the uniform three-source evolution underlying the requested lift. The physical specialization is

\[
Q=Z=T^2,
\tag{16}
\]

so a bound channel has twist \(2(a+n)\), while scalar/fermion channels have twist \(2(1+n)\). Charge and descendant number must remain separate through the evolution; equal total twist does not identify the distinct energies. The scalar source additionally keeps both \(r,s\), or a bilocal coordinate lift, until the last step.

Equations (4), (5), (7), and (8) identify the uniform unknowns precisely. In the gluon and fermion sectors it is the same all-\(N\) linear matrix contraction \(\mathcal M_N\) and its joint-contour residue sum. In the scalar sector it is the mixed contraction \(\mathcal M_n^\phi\) in a fixed common convention. Their resummation, or a suitable wrapped-boundary Ward identity that evaluates them, is the missing step. Finitely many attachment coefficients, separate fixed-twist MPL closure, and the one-effective-particle hexagon block do not supply it.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/all-twist-born-descendant.py
```

The [certificate](all-twist-born-descendant.json) records the general-charge one-pair residue, exact interaction (10), conditional block excesses, and the uniform factorial reductions. It explicitly excludes an unverified \(T^6\) prediction. Primary source 1102.0062v1 and its provenance are pinned by the block analysis. The Matrix Pentagons ancillary `anc/TensorSU4.nb` has also been extracted and hashed, but has not been executed. No unbounded charge/descendant sum or exchange of limits is asserted in (15).
