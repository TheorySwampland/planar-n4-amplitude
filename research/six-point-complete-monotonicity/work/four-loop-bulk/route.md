# Three-index four-loop route

The remaining target is positivity of every coefficient

$$
c_{ijk}=[x^iy^jz^k]\mathcal E^{(4)}(1-x,1-y,1-z),
\qquad i,j,k\ge1.
$$

Such positivity would establish complete monotonicity of the actual support-three derivative on the cube and supply the missing bulk premise of the four-loop simplex repair. The mixed face and the $c_{11n}$ family are proved separately; they do not settle the genuinely three-index region or every positive-index slab. No new numerical box is used here.

## Exact finite representation

The [coefficient recurrence](recurrence.md) supplies the most direct finite framework. On

$$
(u,v,w)=(1-at,1-bt,1-t),
$$

the coefficient $[a^ib^j t^n]$ of the physical amplitude is exactly $c_{i,j,n-i-j}$ and vanishes for $n<i+j$. Normalizing the odd states by $R$, where

$$
R^2=(1-a-b)^2-4ab(1-t),
$$

removes the Gram denominator from a finite-band state recurrence. It has only six transverse neighbor shifts in the same-weight odd block, with lower-weight matrix terms otherwise. These neighbor coefficients have mixed signs. A positive induction therefore needs grouped states or weighted inequalities, not just division by the positive total degree.

The [common-kernel formula](radial-kernel.md) gives a uniform grouping before that recurrence is expanded. All three mixed parity kernels use the same binomial polynomial in $1-t$, and the third is a positive integral average of it. This reduces the algebraic complexity for arbitrary transverse indices. Its polynomial coefficients in $t$ nevertheless have mixed signs, already at transverse pair $(2,2)$. Pointwise kernel positivity is not an induction for the desired Taylor coefficients.

The alternative [eight-pole Fuchsian representation](fuchsian.md) retains all three variables without projection and uses constant residue matrices. Its moving algebraic poles and complex paths in balanced deficit directions prevent a direct transcription of the face's positive-word bound. The finite state graph is useful; a full eight-letter weight-eight word expansion has not been attempted.

The same exact HPL projection also gives the [moment density reduction](coefficient-density.md): $c_{ijk}=\int_0^1r^{k-1}\mathcal W_{ij}(r)\,dr$ for all positive indices, where $\mathcal W_{ij}$ is an explicit polynomial combination of HPL discontinuities of weight at most six. The density is independent of $k$. A uniform nonnegative density would settle every third-index order, but this stronger sign condition remains unproved; individual density kernels can change sign.

The actual special cases $\mathcal W_{11}$ and $\mathcal W_{22}$ are now strictly positive throughout $(0,1)$ by the separate [first-pair proof](density-sign.md) and [second-pair proof](density22-sign.md). These are complete function inequalities, not finite density samples. The all-pair statement remains open. The [upper-primitive fallback](upper-density.md) allows a signed density when a suitable finite upper primitive is nonnegative, with its initial moments treated separately.

## Positive principal contribution

The [leading-sector extraction](leading-sector.md) identifies two exact logarithmic sectors of the actual amplitude from its supplied residue matrices:

$$
\frac{S_2^4}{6144}
+\frac{\zeta_2 S_2^2(3S_2+2P_2)}{256},
\qquad
S_2=\sum_i\log^2u_i,\quad
P_2=\sum_{i<j}\log u_i\log u_j.
$$

Their fully mixed part is a 13-term separable logarithmic tensor. Its exact coefficients are finite products of $p!H_{n-1}(\{1\}^{p-1})$, all nonnegative. The leading normalized harmonic term is

$$
\frac1{32}H_{i-1}H_{j-1}H_{k-1}
\left(H_{i-1}^2+H_{j-1}^2+H_{k-1}^2\right).
$$

This is a concrete source of a positive reserve in the genuinely three-index region. The full amplitude minus this tensor remains exact but uncontrolled coefficientwise. Simultaneous-origin asymptotics alone do not bound it uniformly, especially when some indices stay small.

## Required closure

A successful continuation must provide either a sign-preserving grouped recurrence for the physical output, or an explicit coefficient bound on the remainder that is dominated by a retained positive tensor on unbounded regions. In the latter case, any remaining slabs need their own uniform estimates before a finite certificate becomes meaningful. None of those bounds is established by the present finite representations.

The most concrete next object is the normalized-odd recurrence's same-weight six-neighbor operator combined with its lower-weight sources. A useful invariant cone must preserve the physical $t^{i+j}$ vanishing, absorb the negative neighbor terms, and control the amplitude's exact projected combination. Treating all raw source-basis states or all kernels as separately positive is contradicted by their displayed signs and is not assumed.

The subsequent [joint cut-state system](density-generating.md) keeps all pairs in one generating function. [Jacobi integration by parts](jacobi-ibp.md) gives a positive moment operator for absolutely monotone sources, but an exact unbounded counterfamily excludes generic termwise closure even for a positive elementary HPL density. The [all-pair endpoint tensor](density-endpoint-tensor.md) and [positive joint corner polynomial](density-leading.md) supply concrete positive asymptotic contributions while explicitly retaining the missing uniform remainder bound.

The complementary [spectral-kernel result](spectral-kernel.md) proves positivity for the known physical ladder cuts, while isolating a failure of the analogous statement for an active cut of a centered Mellin component. These results support using complete amplitude combinations and their boundary terms, rather than assigning signs to every separated component.

The [threshold theorem](density-threshold.md) now supplies a positive $r\to1$ leading coefficient for every fixed transverse pair, expressed through positive scalar-cut moments. It also proves $c_{ijk}\sim\kappa_{ij}\log^4k/k$ at each fixed pair, hence an eventual positive tail. Together with the $r\to0$ theorem this controls both endpoint signs pairwise. An index-uniform threshold, the middle density, and the remaining initial moments are still needed. The [complete double-scaling density principal](density-principal.md) supplies another finite input to those bounds.
