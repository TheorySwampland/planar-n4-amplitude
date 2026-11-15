# Purity test for the joint Mellin lift

Research date: 2026-11-15. The joint Mellin lift passes a stronger test than its one-parameter boundary restrictions: its coefficient of total Mellin degree \(m\), after multiplication by \(\sqrt\Delta\), has a representation as a pure multiple polylogarithm of weight \(m+3\) over an algebraic kinematic alphabet. A three-step simple-pole integration proves this statement. It does **not** yet identify that alphabet with the nine-letter hexagon alphabet, or place the resulting function in the supplied \(G\) basis. The new derivation has not been independently reviewed.

An independent necessary alphabet test also passes at every degree: the finite Landau divisors are contained in the usual hexagon set, and the leading Landau coefficient uses only logarithms of its rational letters. Thus neither a mixed-weight term nor a new finite Landau divisor obstructs this candidate. Subsequent exact cubic and quartic identification, with physical branch control, has determined their primitive images and excluded the quartic family as a representation of the required amplitude sector. The all-degree alphabet question remains separate.

Use the family and fixed normalization in [joint-mellin.md](../joint-mellin.md), and the exact integral reduction in [assessment.md](assessment.md). Write

\[
\epsilon=1-u-v-w,\qquad \Delta=\epsilon^2-4uvw.
\]

## Three simple-pole integration

The reduced formula is

\[
\mathcal J_{s,t}=\gamma(s,t)
\int_0^\infty\!dx\int_0^\infty\!dy\int_0^1\!d\eta\,
\frac{\exp(sL_1+tL_2)}{(x+1+y)\,[p_1x+p_0]},
\]

where

\[
\gamma(s,t)=\frac{\Gamma(1-s)}{\Gamma(1+t)\Gamma(1-s-t)},
\quad L_1=\log x-\log(x+1+y)-\log\eta,
\quad L_2=\log x-\log y,
\]

\[
a=w+(1-w)\eta,\qquad p_1=ay+\eta v,\qquad p_0=\eta u(y+v).
\]

The small-strip domination already established for the family justifies extracting every fixed logarithmic coefficient. The logarithm of the prefactor is

\[
\log\gamma(s,t)=\sum_{n\ge2}\frac{\zeta_n}{n}
\left[s^n-(-t)^n-(s+t)^n\right].
\]

Thus every coefficient of total degree \(r\) in \(\gamma\) has weight \(r\). There is no Euler-constant term or rational factor such as \((1-s)^{-1}\); the latter cancelled in the exact parameter reduction. It is therefore enough to prove the weight statement for a homogeneous degree-\(m\) polynomial in \(L_1,L_2\).

For the first integration, define

\[
R(y,\eta)=p_0-(1+y)p_1
=-ay^2+[\eta(u-v)-a]y+\eta v(u-1).
\]

The exact partial fraction is

\[
\frac1{(x+1+y)(p_1x+p_0)}
=\frac1R\left[\frac1{x+1+y}-\frac1{x+p_0/p_1}\right].
\]

The logarithmic insertion is a pure weight-\(m\) hyperlogarithm in \(x\), with letters \(0,-1-y\) and weight-one constants \(\log y,\log\eta\). Integrating either displayed simple pole increases the weight by one. Hence the first integration gives

\[
\frac{H_{m+1}(y,\eta)}{R(y,\eta)},
\]

where \(H_{m+1}\) is pure of weight \(m+1\), and no further rational prefactor has appeared. If an individual partial fraction has a divergent endpoint, its tangential-basepoint regularization is used; the convergent sum equals the original integral. Regularized hyperlogarithm endpoint evaluation preserves the weight grading.

The first integration introduces only the \(x\)-letters \(0,-1-y,-p_0/p_1\). Their pairwise differences, together with the original \(\log y\), give the following possible \(y\)-polynomials:

\[
y,\quad 1+y,\quad y+v,\quad ay+\eta v,\quad R(y,\eta).
\]

All are linear except \(R\). Its discriminant is the quadratic conic

\[
\boxed{D(\eta)=\Delta\eta^2+2w(\epsilon+2uv)\eta+w^2.}
\]

Over the field adjoining \(\sqrt{D(\eta)}\), \(H_{m+1}\) is a pure hyperlogarithm in \(y\) with the roots of these polynomials as letters. Partial fractions of \(R^{-1}\) have residues \(\pm D^{-1/2}\). The second integration therefore gives

\[
\frac{H_{m+2}(\eta,\sqrt{D(\eta)})}{\sqrt{D(\eta)}},
\]

with pure weight \(m+2\), and still no other kinematic prefactor. The letters after endpoint evaluation are rational expressions in \(\eta,\sqrt D,u,v,w\).

Now put \(B=\epsilon+2uv\) and rationalize the conic by

\[
\tau=\frac{\sqrt{D(\eta)}-w}{\eta},\qquad
\eta=\frac{2w(B-\tau)}{\tau^2-\Delta},\qquad
\sqrt{D}=w+\eta\tau.
\]

All letters of \(H_{m+2}\) become rational functions of \(\tau\) over the kinematic field. Most importantly,

\[
\boxed{\sqrt\Delta\,\frac{d\eta}{\sqrt D}
=-\frac{2\sqrt\Delta\,d\tau}{\tau^2-\Delta}
=-d\log\frac{\tau-\sqrt\Delta}{\tau+\sqrt\Delta}.}
\]

The third integration thus adds exactly one further weight. Factoring the finite set of rational \(\tau\)-letters over an algebraic extension gives ordinary hyperlogarithms, with endpoints algebraic in the cross ratios. The resulting \(\sqrt\Delta\,[s^pt^q]\mathcal J\), for \(p+q=m\), has weight \(m+3\); its external differential lowers weight by one with algebraic dlog coefficients. This proves purity in that algebraic multiple-polylogarithm algebra, rather than merely an asymptotic weight assignment.

The argument is local at generic kinematics, where the factorizations are nonsingular. The original convergent integral gives analytic continuation across removable coincidences. The coefficient identities extend by that continuation. The construction does not require a numerical fit or an assumption that the new coefficients already belong to the hexagon basis.

## Finite Landau divisor

Write \(F=\tfrac12\alpha^TQ\alpha\). In the parameter order \(1,\ldots,6\),

\[
Q=\begin{pmatrix}
0&0&1&1&1&0\\
0&0&0&v&1&w\\
1&0&0&0&1&1\\
1&v&0&0&0&u\\
1&1&1&0&0&0\\
0&w&1&u&0&0
\end{pmatrix},\qquad \det Q=-\Delta.
\]

The possible finite Landau loci for this homogeneous quadratic denominator and its coordinate faces come from principal minors of \(Q\). The complete nonzero factor patterns, ignoring nonzero numerical constants, are

| Minor size | Factor pattern |
| --- | --- |
| 2 | \(1,u^2,v^2,w^2\) |
| 3 | \(1,uvw\) |
| 4 | \(1,u^2,v^2,w^2,(1-u)^2,(1-v)^2,(1-w)^2\) |
| 5 | \(u(1-u),v(1-v),w(1-w),uv(1-w),uw(1-v),vw(1-u)\) |
| 6 | \(\Delta\) |

The logarithmic insertions have singular divisors only at the same coordinate hyperplanes \(\alpha_i=0\). They add no parameter divisor. Therefore all fixed Mellin coefficients have finite Landau loci contained in

\[
uv w(1-u)(1-v)(1-w)\Delta=0.
\]

Identically singular coordinate faces describe fixed boundary geometry, not an additional kinematic hypersurface. Projective homogeneity and the absence of a separate first Symanzik factor are retained here; no affine-gauge denominator is promoted to a physical singularity.

This is a restriction on possible singular loci. It is not a sufficient theorem about the symbol alphabet: intermediate algebraic letters can share these loci or cancel, and the first-entry and adjacency requirements remain stronger statements.

## Leading Landau coefficient

At a generic point of \(\Delta=0\), the nullspace of \(Q\) is one-dimensional. Let \(\alpha^*\) be its projective critical point. Since the adjugate has rank one, its diagonal entries determine the squared parameter ratios. The odd diagonal cofactors are

\[
\operatorname{adj}(Q)_{11}=2uv(1-w),\quad
\operatorname{adj}(Q)_{33}=2uw(1-v),\quad
\operatorname{adj}(Q)_{55}=2vw(1-u).
\]

Consequently

\[
\left(\frac{\alpha_1^*}{\alpha_5^*}\right)^2
=\frac{u(1-w)}{w(1-u)},\qquad
\left(\frac{\alpha_3^*}{\alpha_5^*}\right)^2
=\frac{u(1-v)}{v(1-u)}.
\]

In a local vanishing-cycle calculation, the five-dimensional projective quadratic saddle with denominator power three gives the same leading \(\Delta^{-1/2}\) singularity as the scalar hexagon. An analytic numerator changes its leading coefficient only by its value at the critical point. Thus, relative to the undeformed scalar leading coefficient, the joint family gives

\[
\frac{(\alpha_1^*/\alpha_5^*)^s(\alpha_3^*/\alpha_5^*)^t}
{\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)}.
\]

On a fixed local branch this is

\[
\frac{\exp\left[\frac s2\log\frac{u(1-w)}{w(1-u)}
+\frac t2\log\frac{u(1-v)}{v(1-u)}\right]}
{\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)},
\]

up to branch phases exponential in \(s,t\). Such phases insert only weight-one multiples of \(i\pi\). Every degree-\(m\) coefficient is a homogeneous weight-\(m\) polynomial in these standard-letter logarithms and zeta values. Multiplication by \(\sqrt\Delta\) removes the scalar leading singular factor. This agrees with the full integration-weight argument and gives no leading-singularity obstruction at cubic, quartic, or higher Mellin degree.

## Remaining identification

The degree-four candidate is therefore a pure weight-seven algebraic multiple polylogarithm, and its raw scalar representative remains globally CM by the existing positive parameter argument. The subsequent [exact Horn identification](identification.md) and [homogeneous branch theorem](branch-class.md) have fixed its primitive image: all amplitude-detecting degree-seven witnesses vanish on the entire actual quartic family, whereas they are nonzero on the amplitude. The [resulting exclusion](quartic-comparison.md) remains valid after all cyclic ladders and lower-weight products are added. The parameter quotient and the leading Landau test alone would not have established this result.

Full finite-constant function identities and an all-degree nine-letter alphabet statement remain distinct from that completed primitive comparison. The same integration argument has now been extended to [the physical rung with logarithmic insertions](../physical-log-moment/purity.md), with one additional linear intermediate letter.

Naively retaining every pairwise resultant of the integration letters can introduce spurious radicals. For example, one intermediate linear factor is \(a-\eta v\); after conic rationalization its quadratic discriminant contains \(u(u+4v^2-4v)\). The original projective singularity analysis does not allow this as a new finite Landau divisor. A reduced alphabet calculation must retain the cancellations or integration compatibility that remove such artifacts. This note does not declare that spurious intermediate alphabet to be the function's actual alphabet.

[purity.py](purity.py) and [purity.json](purity.json) preserve the exact principal minors, diagonal cofactors, and conic identities. Reproduce them with

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/joint-mellin/purity.py
```

No numerical function evaluation enters these deductions.
