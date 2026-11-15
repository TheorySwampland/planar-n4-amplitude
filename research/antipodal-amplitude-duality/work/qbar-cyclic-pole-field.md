# Cyclic quadratic-pole field

The three cyclic longitudinal-pole alphabets do not close inside the degree-64 splitting field of one edge. Their joint discriminant square-class rank is 13, so the generic joint splitting field has degree 8192 over the algebraic constant closure of $\mathbb Q(u,v)$. This is a statement about the auxiliary pole algebra, not an obstruction to the physical alphabet or an amplitude counterexample.

The exact calculation is [qbar-cyclic-pole-field.py](qbar-cyclic-pole-field.py), with the valuation matrix and dependencies in [qbar-cyclic-pole-field.json](qbar-cyclic-pole-field.json). It uses the polynomial metadata of [qbar-pole-difference.md](qbar-pole-difference.md). No new amplitude input is used.

## Square class

Label a discriminant by $(a,i)$, where $a=0,1,2$ means the external arguments $(u,v,w)$, $(v,w,u)$, or $(w,u,v)$, and $i=12,\ldots,18$ is the old quadratic source-letter index. The complete nontrivial equal-class groups are

$$
\begin{gathered}
(0,12)=(1,12)=(2,12),\\
(0,15)=(1,16),\qquad
(0,16)=(2,15),\qquad
(1,15)=(2,16),\\
(a,17)=(a,18),\qquad a=0,1,2.
\end{gathered}
$$

All other classes are independent representatives once one representative of each displayed group is retained. The script factors each discriminant in $\mathbb Q[u,v]$, takes the parity of every irreducible valuation, and performs exact binary elimination. There are 18 irreducible factors in the joint valuation matrix and 13 pivots. This also rules out less obvious identifications with products of original discriminants: every cyclic class outside the displayed matches lies outside the entire 64-element square-class span of edge zero.

The intersection of the three 64-element square-class spans consists precisely of the trivial class and the Gram class. Thus the intersection of their three generic multiquadratic splitting fields is the common Gram quadratic field. In particular, adjoining cyclic copies to reduce a remaining edge-zero fiber logarithm cannot manufacture an identity identifying its field with an already unrelated cyclic fiber field.

## Character witness

The irreducible divisor

$$
h_{13}=uv-4u-v
$$

has odd valuation in $\Delta_{0,13}=(u-1)h_{13}/v$ and even valuation in every other discriminant among the 21 entries. Its valuation-parity row therefore defines a Galois involution of the joint splitting field which exchanges the two original fiber-13 roots and fixes every other original or cyclic quadratic root. In particular, the original fiber-13 quadratic character is absent even from the **joint compositum** of cyclic edges one and two. A tensor component detected by that character in an edge-zero slot cannot be supplied by either other edge.

This is stronger than checking each cyclic field separately. The exact valuation witness is recorded as `fiber13_character_witness` in the JSON. It can be used to test a putative full-symbol cancellation without requiring a complete multiplicative basis for every pole difference.

## Shared map

The common conic chart of [qbar-cyclic-curve.md](qbar-cyclic-curve.md) gives the shared fiber map explicitly:

$$
C(x)=\frac{v(x+u)}{w-vx}.
$$

For the monic pole polynomials,

$$
p_{16}(v,w;C(x))=
-\frac{v^3(1-v)^2}{uw(w-vx)^2}\,p_{15}(u,v;x).
$$

Consequently, the two roots of fiber 15 at edge zero map to the two roots of fiber 16 at edge one. Root labels can be chosen compatibly; their interchange remains a Galois action. Cyclic versions give the other two shared-fiber matches.

Writing $r^2=-uw/v$, the same chart satisfies

$$
C(r)=\frac{v}{w}r,
\qquad
\left(\frac{v}{w}r\right)^2=-\frac{uv}{w}.
$$

This is the shared Gram-root identification. No analogous root permutation inside the original edge alphabet exists for the remaining cyclic fiber classes.

## Scope

This calculation narrows the possible cancellation mechanism of an unprojected finite source. It does not declare the retained 37 logarithmic generators multiplicatively independent, and it does not prove that a nonzero formal tensor is a nonzero physical symbol. Additional same-edge logarithmic relations must still be applied before interpreting a residual algebraic tensor. The slotwise norm comparison and the full tensor computation have different logical strengths; the former can agree while correlated algebraic slots remain untested.

Reproduce with:

```sh
uv run research/antipodal-amplitude-duality/work/qbar-cyclic-pole-field.py
```
