# Finite mixed dilogarithm lift

The complete rank-14 nonclassical cobracket of the Gram-subtracted finite source now has explicit classical-dilogarithm factors and an exact mixed \(\operatorname{Li}_{2,2}\) lift. All fourteen weight-two factors reconstruct from twenty rational dilogarithm arguments. The seven paired factors give the minimum possible number of simple weight-two wedges. An alphabet-aware variant reduces the auxiliary alphabet from 89 to 21 letters and leaves an explicitly stored integrable remainder with zero \(\delta_{2,2}\).

This is a reconstruction of the finite source's nonclassical sector at maximal-symbol level. It does not integrate the weight-five collinear source, perform the physical cyclic projection, reconstruct the remaining classical function, or fix terms invisible to the maximal symbol.

## Source and factor

Write

\[
F_0=E_{1,0}+E_{4,0}-2W_4,
\qquad w=1-u-v,
\qquad
\tau=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)}.
\]

Here \(F_0\) denotes precisely the integrable Gram-free tensor in `qbar-finite-gram.json["even_sum_gram_free"]`, which has 11,967 words in the original factor basis and 4,372 in the extended \(\tau\) basis. No assertion is made that this isolated tensor is the full physical finite answer.

The [factor script](qbar-dilog-factor.py) starts with the existing rational trilogarithm argument list and adds cross ratios of the affine \(\tau\) poles

\[
0,-1,-u,-1/u,-(u+v)/u,-u/(1-v),\infty.
\]

It retains 51 distinct dilogarithm exterior directions of rank 28. Exact rational elimination expresses every one of the fourteen factors from [the full cobracket decomposition](qbar-finite-cobracket.md) as a sum of \(\delta\operatorname{Li}_2(z)=-[1-z]\wedge[z]\). The [factor artifact](qbar-dilog-factor.json) records all arguments, logarithmic substitutions, coefficients, and exact reconstructions. The [independent review](qbar-dilog-factor-review.md) provides the twenty simplified arguments and all seven explicit \(F_i,G_i\) pairs:

\[
\delta_{2,2}F_0=\sum_{i=1}^{7}\delta F_i\wedge\delta G_i.
\]

The review refactors every argument directly in \(\mathbb Q(u,v,x)\), without importing the fitting script or the stored alphabet substitution. It reconstructs the original source's 1,046 rational cobracket coefficients exactly. It also identifies the involution-odd part of one conic factor with a difference of two explicit one-loop triangle numerators, modulo products and constants.

## Mixed block

Use

\[
\mathcal L(A,B)=\frac12\left[\operatorname{Li}_{2,2}(B,A/B)-\operatorname{Li}_{2,2}(A,B/A)\right],
\qquad
\operatorname{Li}_{2,2}(x,y)=\sum_{N>j>0}\frac{x^Ny^j}{N^2j^2}.
\]

The [universal block derivation](qbar-dilog-wedge-lift.md) proves

\[
\delta_{2,2}\mathcal L(A,B)
=\delta\operatorname{Li}_2(A)\wedge\delta\operatorname{Li}_2(B)
\]

with exactly the stated sign and factor. Its 24-word symbol is integrable and uses only \(A,B,1-A,1-B,A-B\). The derivation independently obtains that symbol from the convergent radial integral

\[
\mathcal L(A,B)=\frac12\int_0^1\frac{dt}{t}
\left[\operatorname{Li}_2(tA)\operatorname{Li}_1(tB)
-\operatorname{Li}_2(tB)\operatorname{Li}_1(tA)\right].
\]

For the displayed dilogarithm representatives \(F_i=\sum_j a_{ij}\operatorname{Li}_2(z_j)\), \(G_i=\sum_k b_{ik}\operatorname{Li}_2(z_k)\), define the bilinear lift

\[
F_{\mathrm{mixed}}=\sum_{i,j,k}a_{ij}b_{ik}\mathcal L(z_j,z_k).
\]

Antisymmetry combines this expression into 110 nonzero \(\mathcal L\) terms over twenty arguments. The [baseline script](qbar-finite-mixed-lift.py) expands their complete rational symbols, checks the exact target cobracket, and subtracts them from the complete source. The [baseline artifact](qbar-finite-mixed-lift.json) contains the 22,723-word mixed symbol and 24,472-word zero-cobracket remainder. Their sum is exactly the 4,372-word source. The auxiliary differences \(z_j-z_k\) introduce 89 additional irreducible logarithmic factors.

Seven is minimal for simple wedges of general weight-two factors because the alternating rank is fourteen. It is not a minimality claim for the 110 individual \(\mathcal L\) terms or their 220 displayed \(\operatorname{Li}_{2,2}\) terms.

## Alphabet search

A bounded exact search tests every pair among the 48 fitted dilogarithm directions whose own symbols use only the source alphabet. For each of 1,128 pairs it tests the six relative anharmonic transforms

\[
z,\quad1-z,\quad1/z,\quad1/(1-z),\quad1-1/z,\quad z/(z-1)
\]

on the second argument. These exhaust the two arguments' \(S_3\) transformation orbit for this purpose: a simultaneous anharmonic transformation changes their difference only by factors already in their individual dilogarithm alphabets. Exact polynomial division checks whether the difference factors entirely in the source alphabet.

There are 371 admissible pair directions. Their cobracket matrix has rank 218; appending the target gives rank 219. Thus this finite, \(S_3\)-completed argument set cannot furnish an alphabet-preserving lift using only these \(\mathcal L\) blocks. This result does not exclude a larger rational argument set or a different mixed function block. The [search script](qbar-mixed-alphabet-fit.py) and [rank record](qbar-mixed-alphabet-fit.json) retain the complete candidate list and exact result; this search takes about nine seconds locally.

Prioritizing these admissible columns and then appending the known baseline columns yields an exact hybrid lift with 127 blocks, of which only 21 enlarge the alphabet. Its complete symbol is verified by [the hybrid script](qbar-finite-mixed-hybrid.py) and stored in [the hybrid artifact](qbar-finite-mixed-hybrid.json):

| Lift | \(\mathcal L\) block | Additional letter | Mixed symbol word | Remainder word |
|---|---:|---:|---:|---:|
| Seven-factor baseline | 110 | 89 | 22,723 | 24,472 |
| Alphabet-prioritized hybrid | 127 | 21 | 19,647 | 20,833 |

Both lifted symbols are integrable because they are finite rational pullbacks of the independently verified integrable universal block. Their remainders are differences of integrable symbols. Both satisfy

\[
\mathcal S(F_0)=\mathcal S(F_{\mathrm{mixed}})+R,
\qquad \delta_{2,2}R=0
\]

exactly, including every symbol coefficient. No claim is made that the hybrid has the smallest alphabet or fewest terms. Its 21 additional letters are explicit rational polynomials in the artifact and cancel between the lift and the remainder.

## Remaining step

The genuine mixed sector is now represented by explicit functions rather than only by a nonvanishing obstruction. The outstanding weight-four task is a classical reconstruction of the recorded zero-cobracket remainder with suitable branch and boundary data. The absence of \(\delta_{2,2}\) is recorded as a necessary structural result; it is not presented as an explicit reconstruction or a beyond-symbol equality. The weight-five integral and physical endpoint comparison remain separate tasks.

Reproduce the construction in dependency order with `uv run` on `qbar-dilog-factor.py`, `qbar-dilog-wedge-lift.py`, `qbar-dilog-factor-review.py`, `qbar-finite-mixed-lift.py`, `qbar-mixed-alphabet-fit.py`, and `qbar-finite-mixed-hybrid.py`, each under `research/antipodal-amplitude-duality/work/`.
