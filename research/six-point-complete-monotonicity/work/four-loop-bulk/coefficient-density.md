# Exact moment density for every normal pair

The all-index HPL projection gives an exact one-dimensional moment representation of every genuinely mixed Taylor coefficient:

$$
\boxed{c_{ijk}=\int_0^1 r^{k-1}\mathcal W_{ij}(r)\,dr,
\qquad i,j,k\ge1.}
\tag{1}
$$

The density is explicitly determined by the physical amplitude's fixed-pair HPL expression and has transcendental weight at most six. Uniform positivity for arbitrary $i,j$ has not been proved. The special cases [$(1,1)$](density-sign.md) and [$(2,2)$](density22-sign.md) now have complete global density proofs, with strict Hausdorff consequences at every third-index order. The general representation is a precise alternative to an all-$k$ coefficient scan and to identifying a new weight-seven Feynman kernel.

## Exact generating function

The [radial recurrence](recurrence.md) establishes, for every fixed $i,j\ge1$,

$$
F_{ij}(t)=[a^ib^j]\mathcal E^{(4)}(1-at,1-bt,1-t)
=t^{i+j}\sum_{k\ge0}c_{ijk}t^k,
$$

$$
F_{ij}(t)=\sum_{p,\omega}A^{ij}_{p\omega}\,t^pH_\omega(t),
\qquad 0\le p\le i+j,\quad |\omega|\le7.
\tag{2}
$$

There are at most 128 binary HPL slots including the empty word, independent of $i,j$. Every nonempty word ends in one. The coefficients retain the exact rational and zeta normalization of the supplied amplitude. Equation (2), rather than a finite set of Taylor values, is the input to this reduction.

Define

$$
J_{ij}(t)=t^{-i-j}F_{ij}(t).
$$

Its apparent origin pole is removable by the exact physical $t^{i+j}$ vanishing. It is holomorphic on the plane slit along $[1,\infty)$, has at most logarithmic-power growth at infinity, and has integrable logarithmic endpoint singularities. These statements follow directly from the finite HPL expression and its polynomial degree bound.

## Subtracted dispersion relation

Use the upper-minus-lower discontinuity convention

$$
\rho_{ij}(s)=\frac{J_{ij}(s+i0)-J_{ij}(s-i0)}{2\pi i},
\qquad s>1.
$$

Cauchy's formula for $(J_{ij}(t)-J_{ij}(0))/t$ can be deformed onto the single cut. The large contour vanishes because its integrand decays as $\log^7|t|/|t|^2$, and the threshold indent vanishes because logarithmic singularities are integrable. Thus

$$
J_{ij}(t)-c_{ij0}
=t\int_1^\infty\frac{\rho_{ij}(s)}{s(s-t)}\,ds
=t\int_0^1\frac{\mathcal W_{ij}(r)}{1-rt}\,dr,
\tag{3}
$$

where

$$
\mathcal W_{ij}(r)=\rho_{ij}(1/r)
=r^{i+j}\frac{\operatorname{Disc}F_{ij}(1/r)}{2\pi i}.
\tag{4}
$$

Expansion of the geometric denominator for $|t|<1$ proves (1). Every $k\ge1$ is covered; the face coefficient $c_{ij0}$ is the subtraction constant and does not enter the moment integral. The degree bound in (2) is essential: it ensures that only one subtraction is needed, independently of the transverse indices.

This deformation concerns a univariate HPL function after exact transverse projection. It does not assume a product of three cut planes for the unprojected amplitude, or a global multivariate Bernstein representation.

## Finite density form

For a nonempty HPL word define

$$
\mu_\omega(r)=\frac{\operatorname{Disc}H_\omega(1/r)}{2\pi i}.
$$

Then the density is exactly

$$
\boxed{\mathcal W_{ij}(r)
=\sum_{p,\omega\ne\varnothing}
A^{ij}_{p\omega}\,r^{i+j-p}\mu_\omega(r).}
\tag{5}
$$

All polynomial exponents are nonnegative. Empty-word terms disappear under the discontinuity; possible rational poles from dividing individual terms by $t^{i+j}$ cancel in the combined analytic function. The kernels $\mu_\omega$ are real HPL/logarithmic functions of weight $|\omega|-1\le6$, with the usual powers of $\pi^2$ included by the exact monodromy.

On $0<r<1$ their differential recurrences are

$$
\frac{d}{dr}\mu_{0\omega}(r)=-\frac{\mu_\omega(r)}r,
\qquad
\frac{d}{dr}\mu_{1\omega}(r)=\frac{\mu_\omega(r)}{r(1-r)}.
\tag{6}
$$

The base discontinuity is $\mu_1=1$. Boundary constants and logarithmic threshold terms are fixed by HPL analytic continuation, not by freely choosing integration constants in (6). For example,

$$
\mu_{0^{p-1}1}(r)=\frac{(-\log r)^{p-1}}{(p-1)!},
\qquad
\mu_{11}(r)=\log\frac r{1-r}.
$$

The second example changes sign although $H_{11}$ has nonnegative Taylor coefficients. Accordingly, density positivity is a sufficient condition stronger than coefficient positivity and cannot be inferred from the latter or from the signs of individual HPL coefficients.

## Concrete sufficient mechanism

A uniform proof of

$$
\mathcal W_{ij}(r)\ge0
\qquad(i,j\ge1,\ 0<r<1)
$$

would give every bulk coefficient through (1). A nonzero density for each pair would give strict positivity. More generally, a signed density with explicitly nonnegative Mellin moments would suffice, but its moment bound must hold for every $k$, not only a finite sample.

The source recurrence determines the coefficient polynomials in (5), and the common binomial-kernel identity organizes their dependence on $i,j$. Equation (6) lowers the remaining transcendental weight by one. These are finite structures on which a grouped inequality could act. However, the reversed binomial polynomials can change sign on $(0,1)$, and no positive invariant family for the complete source combination has yet been found. No density sign or all-$k$ moment theorem is claimed here.

The later [upper-primitive lemma](upper-density.md) gives a weaker sufficient mechanism when the raw density changes sign: a positive finite upper primitive controls all higher moments, leaving finitely many lower-index slabs. Its uniform endpoint budget is still to be established for the full amplitude.
