# Joint Mellin candidate

Research date: 2026-11-15. This controlled candidate construction has now undergone an exact primitive test: its quartic family cannot supply the required new four-loop amplitude classes, even after adding cyclic ladders and all lower-weight products. The raw positive kernels and exact parameter family remain valid subsidiary results. The parameter-level cyclic dimension did not identify the required function classes. The deductions await independent review.

## Joint family

Use the projective scalar-hexagon polynomial $F(\alpha;u,v,w)$ and measure $d\mu_\alpha$ from [hexagon-weight.md](hexagon-weight.md). Its exponent-deformed family is

\[
\boxed{
\mathcal J(s,t;u,v,w)=
\frac{2}{\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)}
\int d\mu_\alpha\,
\frac{\alpha_1^s\alpha_3^t\alpha_5^{-s-t}}{F^3}.
}
\]

The exponent sum is zero, so the weight is projectively invariant. On each of the three rays where one exponent vanishes, the gamma factor reduces to $\Gamma(1+r)\Gamma(1-r)$ and the weight becomes one of the established cyclic one-ratio Mellin weights, with a possible reversal $r\mapsto-r$.

The family converges absolutely and is analytic near $(s,t)=(0,0)$. Indeed its weight is a product of two positive parameter ratios raised to small complex powers. The elementary bound on a product by the sum of its squares reduces absolute convergence in a sufficiently small joint strip to the already established one-ratio Mellin bounds. The same comparison, with a slightly larger strip, controls every fixed logarithmic moment and every fixed external derivative on compact positive kinematic sets.

This choice of gamma normalization is compatible with all three old rays. Compatibility alone does not prove purity. The subsequent [exact differential identification](joint-mellin/identification.md) constructs pure Horn-system solutions through degree four; [branch classification](joint-mellin/branch-class.md) transfers their primitive images to the actual integral, while retaining possible period-product corrections in a full-function identity.

## Quartic parameter quotient

Set

\[
x=\log(\alpha_1/\alpha_3),\qquad
y=\log(\alpha_3/\alpha_5),\qquad
\ell_3=\log(\alpha_5/\alpha_1)=-x-y.
\]

Cyclic permutation acts by $T(x,y)=(y,-x-y)$. The binary quartic space has dimension five, whereas

\[
\operatorname{span}\{x^4,y^4,(x+y)^4\}
\]

has dimension three. An explicit complementary cyclic plane is

\[
p=x^3y-xy^3,
\qquad q=Tp=x^3y+3x^2y^2+2xy^3,
\qquad Tq=-p-q.
\]

The five displayed polynomials are linearly independent. At quadratic degree, in contrast, the three cyclic squares already span the entire three-dimensional space. This parameter-level distinction is consistent with the need for a new sector at weight seven, but does not prove it: integration or integration-by-parts identities may identify different parameter weights.

The exact [four-loop primitive witness](four-loop-kernel.md) detects at least two new cyclic classes beyond all cyclic ladders and lower-weight products. Its cyclic matrix has rank two and annihilates the sum of the three orientations. The quartic plane above supplied a specific candidate with the correct elementary cyclic structure. The completed functional test below shows that this parameter observation was insufficient.

## Positive representatives

Pure vectors in the complementary cyclic plane cannot be separately positive functions on a permutation-invariant kinematic domain, unless their images vanish. Their three cyclic images sum to zero. Any nonzero image that were nonnegative everywhere would make all three cyclic images nonnegative at a fixed point, contradicting that zero sum. Such a complementary image also vanishes on the entire symmetric diagonal.

There are, however, positive representatives before projecting away the known sector:

\[
P_1=x^2y^2,\qquad P_2=y^2(x+y)^2,\qquad
P_3=x^2(x+y)^2.
\]

They obey

\[
\boxed{P_1+P_2+P_3=\frac12[x^4+y^4+(x+y)^4].}
\]

Their classes modulo the old cyclic quartic span have rank two. Define raw scalar moments

\[
K_i(u,v,w)=2\int d\mu_\alpha\,\frac{P_i}{F^3}.
\]

Each $K_i$ is CM on the positive octant: the parameter weight is nonnegative, and every signed external derivative of the affine denominator inserts a nonnegative Feynman-parameter monomial. Local domination and convergence follow from the joint Mellin strip above. This raw-moment statement includes every derivative order.

The cyclic sum of the $K_i$ is already expressible in the old one-ratio quartic moments by the polynomial identity. Thus their potentially new information resides in compensated cyclic differences, while each positive representative includes a known common component. Pointwise independence of the $P_i$ modulo old weights does not establish independence of their integrals modulo old functions.

The gamma normalization only adds lower-degree logarithmic moments multiplied by zeta constants at total Mellin degree four. If the expected weight and pure-function identifications hold, those additions are lower-weight products and are invisible to the degree-seven primitive coproduct witness. This observation does not replace the missing purity proof.

## Exact reduced integral and completed test

[The reduced-integral assessment](joint-mellin/assessment.md) integrates three projective parameters explicitly and gives a positive-domain three-parameter representation of $\mathcal J(s,t)$. Its additional logarithm is independent of the one-ratio logarithm, and its one-parameter restriction reproduces the established family exactly. It also records the cyclic sign obstruction above.

The [Horn equations](joint-mellin/differential.md), [physical Mellin–Barnes branch](joint-mellin/mellin-barnes.md), and [homogeneous branch classification](joint-mellin/branch-class.md) now make the primitive test exact. All three cyclic degree-seven witnesses annihilate all five quartic joint moments, while their matrix on the amplitude's odd first coproducts has rank two. The [quartic comparison](joint-mellin/quartic-comparison.md) therefore excludes the entire quartic joint family, together with cyclic ladders and all lower products, as a span for the required amplitude sector. The same conclusion applies to the raw positive quartic representatives because gamma normalization changes only lower-product terms.

The family is not functionally trivial: its cubic mixed moment has a nonzero degree-six primitive image outside the old rays. It simply occupies the wrong quartic subspace for this amplitude. No CM counterexample follows, and the full four-loop bulk theorem remains open. A different kernel must preserve more structure than quartic logarithmic insertions in this one-loop hexagon measure.
