# Homogeneous branch class

Research date: 2026-11-15. This note identifies the homogeneous freedom in the joint Horn equations within the normal-crossing power-log class. It shows why exact pure-basis PDE solutions determine the joint moments' primitive coproduct classes even before every boundary constant is matched. It does not discard those constants in a full amplitude identity. The new argument awaits independent review.

## Homogeneous solution space

Let $\theta_i=u_i\partial_{u_i}$, with $(u_1,u_2,u_3)=(u,v,w)$, and define

\[
L_i=\theta_i^2-u_i(\theta_i+\theta_j+1)(\theta_i+\theta_k+1),
\qquad \{i,j,k\}=\{1,2,3\}.
\]

These are the zero-parameter operators in [the joint Horn system](differential.md). The scalar hexagon $\Phi_6$ solves all three equations. Near the three-variable origin, consider solutions with a convergent expansion

\[
f(u,v,w)=\sum_{\boldsymbol n\in\mathbb Z_{\ge0}^3}
u^{n_1}v^{n_2}w^{n_3}
p_{\boldsymbol n}(\log u,\log v,\log w),
\]

where the $p_{\boldsymbol n}$ are polynomials of bounded logarithmic degree. This class contains the joint Mellin coefficients by [the Mellin–Barnes expansion](mellin-barnes.md). It also contains the retained pure hexagon functions divided by $\sqrt\Delta$: at the origin $\Delta=1+O(u+v+w)$ and the alphabet consists of $u,v,w$ times analytic units, with a nilpotent logarithmic connection.

For a homogeneous solution $L_if=0$, the leading polynomial obeys

\[
\partial_{\log u_i}^2p_{\boldsymbol0}=0\qquad(i=1,2,3).
\]

Thus $p_{\boldsymbol0}$ is multiaffine in the three logarithms and has dimension at most eight. It determines the whole solution. Indeed, if the leading polynomial vanishes, choose a nonzero power of least total degree. Some $n_i>0$, and the $i$th equation gives

\[
(n_i+\partial_{\log u_i})^2p_{\boldsymbol n}=0,
\]

because its right side uses a lower total power. This operator is invertible on finite-degree polynomials: factor out $n_i^2$ and invert the remaining nilpotent derivative by a finite series. Hence $p_{\boldsymbol n}=0$, and induction proves that every power coefficient vanishes.

## Eight explicit solutions

Let $\mathsf M_i$ denote local monodromy about $u_i=0$, and write

\[
\mathfrak d_i=\frac{\mathsf M_i-1}{2\pi i},
\qquad h_S=\prod_{i\in S}\mathfrak d_i\Phi_6,
\qquad S\subseteq\{1,2,3\}.
\]

The local monodromies commute in the punctured origin polydisk and commute with the single-valued rational differential operators $L_i$. Thus all eight $h_S$ solve the homogeneous equations. The scalar leading polynomial is

\[
\Phi_6\big|_{\rm LP}=-L_1L_2L_3-\zeta_2(L_1+L_2+L_3),
\qquad L_i=\log u_i.
\]

Consequently their leading polynomials are

\[
\begin{array}{c|c}
S & h_S|_{\rm LP}\\ \hline
\varnothing & -L_1L_2L_3-\zeta_2(L_1+L_2+L_3)\\
\{i\} & -L_jL_k-\zeta_2\\
\{i,j\} & -L_k\\
\{1,2,3\} & -1.
\end{array}
\]

They form a triangular basis of the multiaffine polynomials. By the preceding uniqueness argument,

\[
\boxed{\ker(L_1,L_2,L_3)
=\operatorname{span}_{\rm constants}\{h_S:S\subseteq\{1,2,3\}\}}
\]

within the stated power-log class. This is an exact local classification, with analytic continuation on any common chosen branch.

The algebraic factor $r=\sqrt\Delta$ is single valued near this origin. Therefore $r h_S$ is a normalized monodromy of the pure weight-three function $r\Phi_6$. It has kinematic transcendental weight at most $3-|S|$. Period factors arising in finite monodromies do not change that bound on the kinematically varying factor. Some of these homogeneous solutions have unphysical face singularities; no assertion that each belongs separately to the physical first-entry space is needed.

## Cubic comparison

Suppose an exact pure-basis candidate $\widetilde J_{pq}$ satisfies the Mellin-degree Horn recursion through total degree three, with the lower coefficients equal to the actual integral coefficients. Then

\[
J_{pq}-\widetilde J_{pq}=\sum_S c_{pq,S}h_S,
\qquad p+q=3,
\]

with kinematic constants $c_{pq,S}$. The exact Mellin–Barnes leading polynomial fixes these constants if a full normalized identity is needed.

For primitive comparison their explicit values are unnecessary. Both the candidate and the integral's leading polynomial have total weight six: this is manifest for the candidate and follows for the integral by expanding the log-gamma residue formula. The constants multiplying $h_S$ therefore have weight $3+|S|$, while $r h_S$ has weight at most three. Thus the difference, after multiplication by $r$, consists of period constants times proper lower-weight functions, or a kinematic constant.

Every length-six commutator of the coproduct derivations annihilates that difference. Each derivation kills constants, and six successive weight-lowering operations kill a function of weight at most three. Consequently

\[
\boxed{\Lambda_6(rJ_{pq})=\Lambda_6(r\widetilde J_{pq})
\qquad(p+q=3).}
\]

This promotes an exact primitive image of a solved PDE candidate to the actual joint Mellin integral. It does not promote the candidate's entire rational basis vector to a fully normalized function identity.

## Quartic propagation

At degree four, lower-order homogeneous corrections also enter the inhomogeneous source. They must be propagated rather than discarded. The construction is explicit.

Apply the same local monodromies to the full analytic parameter family $\mathcal J_{s,t}$. Monodromy commutes with the parameter-dependent Horn system, so each $\mathfrak d_S\mathcal J_{s,t}$ is again a solution family, with zero-parameter coefficient $h_S$. Let

\[
C_S^{(3)}(s,t)=\sum_{p+q=3}c_{pq,S}s^pt^q.
\]

Subtract $\sum_SC_S^{(3)}\mathfrak d_S\mathcal J_{s,t}$ from the difference between the actual family and the candidate family. This cancels the complete degree-three difference while preserving the differential equations through degree four. The remaining degree-four difference is homogeneous, hence a constant combination of the $h_S$.

The propagated degree-four part uses only $\mathfrak d_SJ_{10}$ and $\mathfrak d_SJ_{01}$, whose kinematic weights are at most four. Multiplication by the degree-three period constants leaves a lower-weight product. The new homogeneous part has the already controlled weight-at-most-three varying factor. Therefore

\[
\boxed{\Lambda_7(rJ_{pq})=\Lambda_7(r\widetilde J_{pq})
\qquad(p+q=4),}
\]

for every length-seven primitive coproduct commutator, provided the candidate equations through degree four are verified exactly.

If a lower coefficient is known only as a pure PDE candidate rather than as a fully normalized identity, the same argument can be started at the first differing positive Mellin degree. Cancel that degree with its homogeneous monodromy family, then proceed inductively. At total degree $n$, every propagated correction has a positive-weight period constant multiplying a kinematic function of weight strictly below $n+3$. The zero-degree coefficient must be the actual $\Phi_6$. This gives the same primitive conclusion without silently assuming unknown lower boundary constants vanish.

## Scope

The argument requires exact differential identities, the normal-crossing solution class, and the pure grading of the candidate functions. A numerical fit does not supply these hypotheses. In the present calculation the Mellin–Barnes integral gives the actual branch and its graded leading data, while the retained coproduct system supplies the candidate's pure functions and exact derivatives.

The conclusion is primitive identification modulo period products, including proof that the actual coefficient can be expressed in the pure hexagon algebra up to those terms. A complete amplitude decomposition still requires matching the constants and lower products, the cyclic orientations, and the relevant differential operators. No positivity of an arbitrary pure or primitive representative is inferred from this classification.
