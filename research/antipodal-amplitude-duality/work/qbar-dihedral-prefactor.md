# Dihedral action on the source coefficient

The physical reflection reversing the four-point cyclic ordering as \((1,2,3,4)\mapsto(2,1,4,3)\) exchanges the first and fourth even coefficients and preserves the independent odd coefficient \(O_1=f_{-,1}+f_{-,4}\). It also preserves the first triangle coefficient on the transported discriminant branch. Consequently it maps the reduced tail's lower-endpoint combination to minus its upper-endpoint combination, including a nonzero odd sector:

\[
\mathscr D(E_1-E_4+O_1-T_1)
=-(E_1-E_4-O_1+T_1).
\tag{1}
\]

This is a coefficient transport identity, conditional only on physical dihedral covariance and the stated prefactor decomposition. It is not yet a theorem interchanging a finite-regulator reflection with an endpoint limit. The finite reflected insertion path and its corner limit must be treated separately.

## Periodic reflection

Use the source convention \(X_{i+4}=X_i+I\), \(\Theta_{i+4}=\Theta_i+\Gamma\). Let

\[
M=\operatorname{diag}(1,1,-1,-1),\qquad
Z_i'=MZ_{3-i},\qquad \chi_i'=-\chi_{3-i}.
\tag{2}
\]

The reflected region and Grassmann coordinates are

\[
X_i'=-X_{4-i},\qquad \Theta_i'=-\Theta_{4-i},
\]

up to irrelevant common translations. Hence \(p_i'=p_{3-i}\), while both periods remain \((I,\Gamma)\). In particular (2) reverses the ordering without changing the sign of the physical operator momentum. The determinant of \(M\) is one, and the overall minus on every fermionic variable drops out of the degree-four numerator.

The [primary prefactor definitions](source/arxiv-2605.28955v2/supplement.tex) use an ordinary five-bracket \(\mathcal O_i\) and a rationally dressed boundary representative \(\mathcal B_i\). In the source convention, \(R_i=\mathcal O_i\) and \(\bar R_i=-\mathcal B_i\). Direct substitution in those definitions gives

\[
\mathscr D\mathcal O_i=\mathcal O_{5-i},\qquad
\mathscr D\mathcal B_i=\mathcal B_{5-i},\qquad i=1,2,3,4.
\tag{3}
\]

The ordinary identity follows by permuting the five-bracket labels and shifting all labels by a common period. The boundary representatives are less transparent because their reflected five-brackets use different image labels. Their full rational prefactors and fermionic numerators are essential; comparing only the five labels would give the wrong conclusion.

[qbar-dihedral-prefactor.py](qbar-dihedral-prefactor.py) verifies all eight identities in the generic five-parameter frame

\[
Z_1=(1,0,0,0),\quad Z_2=(0,1,0,0),\quad
Z_3=(1,1,u+v,v),
\]

\[
Z_4=Z_3-\epsilon Z_2+\epsilon\tau PZ_1+
\epsilon^2\rho PZ_2.
\tag{4}
\]

The extra parameter \(\rho\) is arbitrary. Thus the test does not impose the special \(\rho=1\) transverse path before reflecting. It compares the four independent coefficients of each fermionic linear numerator, then checks the fourth power of its proportionality factor against the complete bosonic factor. Every residual is zero in \(\mathbb Q(u,v,\epsilon,\tau,\rho)\); no numerical sample is used.

The computation takes periodic fermions, \(\Gamma=0\). This is sufficient for the bare five-bracket identity: the shift \(\chi_i\mapsto\chi_i+\xi\cdot Z_i\) leaves its numerator invariant by the five-term Schouten relation. With invertible \(q\), the two dotted components of \(\xi\) can set \(\Gamma\) to zero. Thus this fermionic frame does not discard a possible term in (3). The common overall sign choice for \(\mathcal B_i\) also does not affect its reflection identity.

## First triangle

The first triangle is associated with the partition \(12\mid34\), which the reflection preserves. Its two-root construction in [qbar-triangle.md](qbar-triangle.md) is particularly simple under (2). The bosonic cut separation satisfies

\[
X_5'-X_3'=X_1-X_{-1}=X_5-X_3.
\tag{5}
\]

The relevant fermionic difference likewise satisfies

\[
\Theta_3'-\Theta_5'=\Theta_{-1}-\Theta_1
=\Theta_3-\Theta_5.
\tag{6}
\]

Both equalities use the periods before simplification. Therefore the quadratic cut equation, its roots, and the cut-spinor Grassmann numerator are unchanged. The four denominator spinors are permuted from \((2,3,4,5)\) to \((1,0,-1,-2)\), the same periodic multiset. The angle numerator changes as

\[
\langle45\rangle\langle23\rangle
\longmapsto\langle{-1},{-2}\rangle\langle1,0\rangle
=\langle32\rangle\langle14\rangle
=\langle45\rangle\langle23\rangle.
\]

Thus the rational trace over the two cut solutions is invariant. The normalization root obeys \(r_2^2=\lambda(u_1,u_3,1)\), and \(u_1,u_3\) are both fixed by this momentum reflection. Transporting the same root, \(r_2'=r_2\), proves

\[
\mathscr D S_1=S_1.
\tag{7}
\]

On the positive Euclidean branch this root identification is immediate; analytic continuation must preserve it on the common cover. Resetting a square-root sign independently would instead alter the coefficient convention. The script verifies the region/fermion differences and angle factors exactly in (4), without using any two-loop coefficient symbol.

## Coefficient action

The normalized physical ratio has the same ordering-reflection factor as its MHV denominator, so it is dihedrally invariant. Within the prefactor decomposition, (3) and (7) consequently give

\[
\mathscr D E_1=E_4,\qquad
\mathscr D E_4=E_1,\qquad
\mathscr D T_1=T_1.
\]

The odd prefactors have the single alternating relation recorded in the primary source. Individual \(f_{-,i}\) can therefore shift by an alternating common function. Their sum \(O_1=f_{-,1}+f_{-,4}\) is invariant under that coefficient ambiguity. The reflection interchanges its two terms, so

\[
\mathscr D O_1=O_1,
\tag{8}
\]

which proves (1). There is no odd-function sign flip in this reflection; the sign in (1) comes from exchanging the two even channels and the orientation of the endpoint combination. This explains why merely moving to the other root of one fixed spurious divisor, as in [cut-relative-lift.md](cut-relative-lift.md), does not implement the required transport.

The all-loop completeness of the prefactor basis remains conjectural in the source paper. Even if that basis and dihedral symmetry are granted, an upper-endpoint vanishing theorem still requires a reflected path whose lower boundary lies in a controlled spurious/soft limit. Equation (1) must not be combined with an unproved exchange of transverse and longitudinal limits.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-dihedral-prefactor.py
```

The exact output is [qbar-dihedral-prefactor.json](qbar-dihedral-prefactor.json). It records the full prefactor identities, triangle invariance, and the induced lower-to-upper coefficient map. No completed bulk integration or endpoint coefficient computation is repeated.
