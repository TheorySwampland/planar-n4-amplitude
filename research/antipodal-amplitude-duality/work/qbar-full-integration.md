# Full finite source integration

## Result

The finite bulk source has now been integrated in the full algebraic logarithm space, before any Galois projection. Five additional same-field multiplicative identities reduce both rational-prefactor sectors to exactly 1123 weight-five words in the six physical letters. Their tensors agree exactly with the previously computed norm-projected tensors. Consequently the [cyclic three-loop comparison](qbar-norm-comparison.py) is now a full maximal-symbol equality for this finite bulk source. This is a statement about the prescribed finite bulk source and common moving cutoff. It does not settle the physical endpoint prescription, finite Ward matching, or the all-loop duality.

The exact data are [qbar-full-finite.json](qbar-full-finite.json) and [qbar-additional-pole-relation.json](qbar-additional-pole-relation.json). The algorithms are [qbar_full_integration.py](qbar_full_integration.py) and [qbar-additional-pole-relation.py](qbar-additional-pole-relation.py). The final assertion compares the full reduced tensors with [qbar-norm-finite.json](qbar-norm-finite.json), including every coefficient; the agreement is not inferred from their equal word counts.

## Recursion

Use the 19 punctures and actual logarithmic generators of the [pole algebra](qbar-pole-difference.md). For a complete tail symbol $F$ with last-entry decomposition

$$
\mathcal S(F)=\sum_j\mathcal S(F_j)\otimes[\ell_j(x)],\qquad
\ell_j(x)=\kappa_j\prod_{\alpha\in Z_j}(x-\alpha),
$$

let $I_c(F)=\int_a^b F(x)\,dx/(x-c)$. The endpoint symbol recursion is

$$
\begin{aligned}
\mathcal S(I_c(F))={}&\mathcal S(F(b))\otimes[b-c]
-\mathcal S(F(a))\otimes[a-c]\\
&+\sum_j\mathcal S(I_c(F_j))\otimes[\kappa_j]\\
&+\sum_j\sum_{\substack{\alpha\in Z_j\\\alpha\ne c}}
\left(\mathcal S(I_c(F_j))-\mathcal S(I_\alpha(F_j))\right)
\otimes[c-\alpha].
\end{aligned}
$$

This is the existing linear-letter integration identity applied after factoring each longitudinal polynomial. It avoids expanding the entire source into root-linear words: only each last entry is split, and the original normalized tail module is retained. The boundary tensors remain rational because each original polynomial is evaluated as a whole.

The common cutoff is $a=uw/v+\delta$, $b=w/v-\delta$. At each step the leading endpoint logarithm is taken. A difference with an endpoint puncture contributes $[\delta]$; a distinct puncture contributes its finite difference logarithm. This retains all leading cutoff logarithms and finite maximal-symbol terms.

The pole presentation has half-integral coefficients. At input weight $n$, the implementation stores $2^{n+1}\mathcal S(I_c(F))$ as integer coefficients. A tensor word is one integer with seven bits per slot. Clearing only cached high-weight integral tensors between components bounds the working set while preserving reusable lower-weight tails. The complete five-component run took about five seconds on this workspace.

The full implementation's benchmark reproduces all 1599 words of the earlier independently computed first-even single-logarithm endpoint tensor exactly. The benchmark concerns the new implementation; the earlier physical regulator cancellation was not recomputed.

## Descent

The two sectors are $A=J_1-I_2+J_T$ and $B=J_4+I_3+J_T$, using the complete even and triangle integrals defined in the [single-logarithm source decomposition](qbar-single-log-complete.md). Their finite coefficients give the seed $K_0=A/[(1-u)v]+B/[(1-u)w]$. The independent target must be compared after the [full cyclic dotted projection](three-loop-projection.md), which accounts for its single-edge gauge freedom.

Before additional relations, the full presentation gives 19,885 words in sector $A$ and 19,817 in sector $B$. No Gram-field logarithm survives in either. The remaining formal algebraic support comprises $A_i,B_i$ for $i=13,\ldots,18$, $C_i$ for $i=15,\ldots,18$, and $Z_{13,16},Z_{14,15},Z_{15,18},Z_{16,17}$.

Write $\langle L\rangle$ for the normalized Galois mean of a logarithmic class. The five required identities say that each of the following combinations is equal to its mean:

$$
\begin{aligned}
R_1&=-\tfrac16A_{17}-\tfrac12A_{18}+\tfrac13B_{17}+B_{18},\\
R_2&=-2A_{15}+2B_{15}+C_{15},\\
R_3&=-\tfrac12A_{16}+\tfrac12B_{16}+C_{16},\\
R_4&=-\tfrac23A_{17}+\tfrac13B_{17}+C_{17},\\
R_5&=\tfrac12A_{17}-\tfrac12A_{18}-B_{17}+C_{18}.
\end{aligned}
$$

The rational means are already explicit in the pole algebra, so these identities eliminate $B_{18},C_{15},C_{16},C_{17},C_{18}$. Two direct polynomial identities are

$$
\frac{(a_{15}+1)^2(a_{15}+u)}{a_{15}^2}
=\frac{(u-1)^3(u+v)}{v^2(u+v-1)},
$$

and

$$
\frac{(a_{16}+1)(a_{16}+u)^2}{a_{16}}
=\frac{u(u-1)^3(v-1)}{v(u+v-1)^2}.
$$

Their exact zero-remainder proofs are in the supplementary relation script. The three remaining identities concern only the common field of fibers 17 and 18. With $Q=[q]$, $P_i=[p_i(-1)]$, and $R_i^{\rm ev}=[p_i(-u)]$, they read

$$
6R_1=-2Q+P_{17}+3P_{18},\qquad
6R_4=-2Q+P_{17}+3R_{17}^{\rm ev},\qquad
2R_5=R_{18}^{\rm ev}-P_{17}.
$$

The script [qbar-shared-fiber-relation.py](qbar-shared-fiber-relation.py) proves these identities by polynomial reduction in $\mathbb Q(u,v)[t]/(t^2-S_{17}t-q)$, substituting the established affine expression for $a_{18}$ in terms of $t=a_{17}$. It verifies the cleared multiplicative identities exactly, including their constant signs $(-,+,-)$; constant logarithms do not affect maximal symbols. The exact rational products and zero-remainder certificates are stored in [qbar-shared-fiber-relation.json](qbar-shared-fiber-relation.json). The supplementary reduction script requires those three proof records before applying all five relations.

After substitution, every algebraic generator cancels. Both sectors have support exactly $u,v,u-1,v-1,u+v,u+v-1$ and no $\delta$. This is a sound zero certificate because only identities of actual logarithmic arguments have been used; multiplicative independence or completeness of the enlarged presentation is unnecessary.

## Discovery record

The formal nonzero remainder was not treated as a physical obstruction. The [character evaluation](qbar-character-evaluation.py) applies a logarithmic derivative in a separate multiquadratic algebra in each tensor slot, at five independently chosen rational kinematic points. These exact finite evaluations annihilated every nontrivial-character component of both sectors. That vanishing alone is not a proof, but it exposed five candidate same-field relations through a rank-15 matrix on the 20 active algebraic logarithms.

The [cyclic field calculation](qbar-cyclic-pole-field.md) remains a useful side result. Across the three edge charts the splitting-field square-class rank is 13. In particular the divisor $uv-4u-v$ flips the original fiber-13 roots while fixing all other original and cyclic roots. It would support a sound obstruction test if a genuine fiber-13 component remained. Here the additional exact logarithmic relations remove the formal remainder instead.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar_full_integration.py --benchmark
uv run research/antipodal-amplitude-duality/work/qbar_full_integration.py
uv run research/antipodal-amplitude-duality/work/qbar-shared-fiber-relation.py
uv run research/antipodal-amplitude-duality/work/qbar-additional-pole-relation.py
```
