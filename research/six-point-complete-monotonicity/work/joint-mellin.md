# Joint Mellin candidate

Research date: 2026-11-15. This is a controlled candidate construction for the new four-loop odd sector, not an identification with an amplitude function. The parameter family and its raw positive moments are well defined. A two-dimensional quotient of quartic parameter weights has the same cyclic representation type as the detected new amplitude classes. Whether their function-level images match those classes remains open. The deductions await independent review.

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

This choice of gamma normalization is compatible with all three old rays. Compatibility is not a proof that every joint coefficient, multiplied by $\sqrt\Delta$, is a pure hexagon function of the expected weight. That identification, and its final-entry relations, still need to be derived.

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

The exact [four-loop primitive witness](four-loop-kernel.md) detects at least two new cyclic classes beyond all cyclic ladders and lower-weight products. Its cyclic matrix has rank two and annihilates the sum of the three orientations. The quartic plane above is therefore a specific candidate with the correct elementary cyclic structure, rather than a dimension count for actual amplitude functions.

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

## Exact reduced integral and next test

[The reduced-integral assessment](joint-mellin/assessment.md) integrates three projective parameters explicitly and gives a positive-domain three-parameter representation of $\mathcal J(s,t)$. Its additional logarithm is independent of the one-ratio logarithm, and its one-parameter restriction reproduces the established family exactly. It also records the cyclic sign obstruction above.

The decisive next step is to determine the joint coefficients' differential or coproduct system, including finite constants, and evaluate the existing primitive witness on their weight-seven images. A diagonal value comparison cannot perform that test: both candidate complementary directions and the detected bulk obstruction vanish there. No span identification, new amplitude decomposition, or four-loop sign theorem follows from the present construction alone.
