# Physical branch-cut constraint on boundary ambiguity

The explicit finite-jet cubes in [boundary-full-jet-family.md](boundary-full-jet-family.md) are **not admissible physical bootstrap ambiguities**. They violate a recursive branch-cut condition already imposed in the original three-point form-factor function space, before the discovery of antipodal duality. The violation occurs in a weight-two coproduct prefix and cannot be repaired by adding positive-weight periods.

The earlier family remains a valid mathematical kernel under its explicitly listed alphabet, integrability, first-letter, final-letter, symmetry, and pair restrictions. It does not establish a finite-jet obstruction in the physical function space. The stronger physical condition restores boundary injectivity on that particular binary family. Injectivity in the full physical space remains a separate question.

## Primary condition

[Dixon–McLeod–Wilhelm, arXiv:2012.12286v2, §3.1, equation (36)](https://arxiv.org/html/2012.12286v2#S3.SS1) imposes

\[
F^{1-u}(1,v,w)\big|_{v,w\to0}=0,
\tag{1}
\]

with cyclic images. The limit must vanish “from any angle”: independent logarithmic dependence on the two small variables is forbidden. The paper explicitly observes that this condition removes functions even at symbol level. The same requirement is repeated in [arXiv:2204.11901v2, §3.1, equation (31)](https://arxiv.org/html/2204.11901v2#S3.SS1).

Condition (1) is used recursively: each first coproduct factor belongs to the lower-weight physical function space. It is therefore stronger than imposing only that the first tensor slot lies in the span of \(a,b,c\). A first-letter condition by itself does not guarantee a lift with the required branch-cut boundary behavior. This is a property of the original \(\mathcal M\) construction, not the later empirical reduction from 51 to 48 symbols in \(\mathcal C_4\), and it does not use antipodality.

The any-angle qualification matters. Setting the vanishing variables to one special ratio before taking the limit would discard precisely the logarithmic ratio that detects the witnesses below.

## Weight-two separator

At weight two, (1) can be solved directly. A coproduct ending in \(1-u\) has a weight-one coefficient \(\alpha\log u+\beta\log v+\gamma\log w\). The any-angle limit forces \(\beta=\gamma=0\). Together with integrability and the cyclic conditions, this leaves six symmetric products of physical logarithms and three one-variable dilogarithms.

In the cluster-letter basis, the complete nine-dimensional symbol space is

\[
\boxed{
\begin{gathered}
aa,\ bb,\ cc,\ ab+ba,\ ac+ca,\ bc+cb,\\
(b+c)d,\ (c+a)e,\ (a+b)f.
\end{gathered}}
\tag{2}
\]

The primary [Cfns.txt coproduct table](https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/Cfns.txt) gives exactly (2), with no independent weight-two period. Hence the linear functional

\[
\boxed{\lambda(T)=[a\otimes e]T-[c\otimes e]T}
\tag{3}
\]

annihilates every physical weight-two prefix. Any admissible higher-weight symbol must consequently obey

\[
(\lambda\otimes\operatorname{id})\Delta_{2,n-2}\mathcal S(F)=0.
\tag{4}
\]

By contrast, the binary-family prefix in the \(a\)-channel is

\[
AT_a=a(e+f),\qquad \lambda(AT_a)=1.
\]

Its canonical weight-two lift has the \(1-v\) coproduct \(\log a\). On the path \(v\to1\), \(u,w\to0\), \(u/w=r>0\), this tends to \(\log r\), which does not vanish for arbitrary \(r\). A weight-one constant cannot cancel a variable \(\log r\). The violation is thus visible directly in (1), independently of the ancillary basis.

## Every cube fails

For the depth-\(P\) cube, write \(\tau_{a,J}\) and \(\tau_{c,J}\) for the symbol tails obtained after removing the first two slots in their respective cyclic channels. For \(P\ge1\), every binary word begins with \(AT\). The \(b\)-channel contributes zero to (3), while the \(a\)- and \(c\)-channels contribute with opposite signs. Therefore

\[
\boxed{
(\lambda\otimes\operatorname{id})\mathcal S(\mathcal K_P)
=\sum_{J\subseteq O}(-1)^{|J|}
(\tau_{a,J}-\tau_{c,J})\ne0.
}
\tag{5}
\]

Every \(a\)-channel tail starts with \(a\), and every \(c\)-channel tail starts with \(c\), so the two channels cannot cancel. Within either channel, different optional-letter patterns occupy different tensor slots and have disjoint support. This proves nonvanishing for every \(P\ge1\), without extrapolating from small depths.

For \(P=0\), the cube is the cyclic sum of \(AAAT-ATAT\). Its \(AA\) prefix is killed by \(\lambda\), while its \(AT\) prefix gives

\[
(\lambda\otimes\operatorname{id})\mathcal S(\mathcal K_0)
=-a(e+f)+c(d+e)\ne0.
\]

Thus all finite-jet cubes fail the same primary condition. The displayed weight-eight rectangle also has a nonzero separator.

## Binary-family injectivity

The obstruction is not confined to cubes with an early \(T\). Consider any nonzero linear combination of the single-variable binary symbols at fixed weight, with first letter \(A\), final letter \(T\), and no \(TT\). Suppose some summand has an internal \(T\), and choose the earliest internal position \(j\) among all nonzero summands.

At the coproduct cut after position \(j\), the relevant \(a\)-channel prefix is \(A^{j-1}T_a\). Its \(1-v\) derivative has highest-length coefficient

\[
\frac{\log^{j-1}a}{(j-1)!}
\longrightarrow\frac{\log^{j-1}r}{(j-1)!},
\tag{6}
\]

which violates (1). Prefixes whose first \(T\) comes later are pure powers of \(a\), with zero \(1-v\) derivative, and cannot cancel (6). The tail after an internal \(T\) starts with \(a\), because \(TT\) is forbidden. This separates it from the other cyclic channels. Different remaining binary patterns have disjoint support, so their coefficients cannot cancel unless all summands with this earliest \(T\) vanish. That contradicts the choice of \(j\).

Consequently no nonzero admissible linear combination can contain an internal \(T\). Only the single pattern \(A^{n-1}T\) remains. At even weight its cyclic branch-cut logarithms cancel pairwise, but its leading collinear data are nonzero. Therefore the leading boundary map, and hence every fuller boundary jet, is injective on the physically admissible part of this explicit binary family.

This is a narrow injectivity theorem for the family, not a proof for the full \(\mathcal C\) space. It removes the previous constructed obstruction and identifies the missing physical input needed in a global reconstruction attempt.

## Other primary constraint

The exact source survey distinguishes the following additions to the pair-only setup.

* **Internal triple relation.** [arXiv:2204.11901v2, equation (30)](https://arxiv.org/html/2204.11901v2#S3.SS1) imposes \(F^{a,a,b}+F^{a,b,b}+F^{a,c,b}=0\), with dihedral images, at every adjacent position. Every binary-family channel contains only one of \(a,b,c\), so it satisfies this relation term by term.
* **Multiple-final-entry relation.** The independent empirical relations in [arXiv:2012.12286v2, equations (64), (66)–(70)](https://arxiv.org/html/2012.12286v2#S4.SS2) and [arXiv:2204.11901v2, equations (45)–(54) and the ancillary tower](https://arxiv.org/html/2204.11901v2#S4.SS2) are stronger than pair restrictions. The [exact ancillary test](boundary-physical-multifinal.md) shows that every cube survives every published relation through eight final entries. The rectangle fails the octuple conditions. Thus long suffix tests alone would have missed the decisive prefix failure.
* **Repeated discontinuity.** [arXiv:2012.12286v2, §4, item 5](https://arxiv.org/html/2012.12286v2#S4) derives \(\operatorname{Disc}_u^LR^{(L)}=0\) from the OPE. At the first loop where an additive ambiguity is introduced, its change in the BDS-like ratio equals its change in the remainder. This condition kills the rectangle and \(\mathcal K_0\), but every \(\mathcal K_P\), \(P\ge1\), survives: the fixed early \(T\) kills the \(a\)-channel contraction, while the optional \(T-A\) at position \(L=2P+2\) kills the \(b,c\) contractions.
* **Empirical coaction reduction.** [arXiv:2204.11901v2, §4.1](https://arxiv.org/html/2204.11901v2#S4.SS1) removes three further weight-four symbols and propagates the smaller prefix space. This is additional to (1). Its observed stabilization through eight loops is useful input, but the paper supplies no all-weight stabilization theorem.

The eight-loop paper states that its bootstrap constraints were identified before antipodal duality was discovered. Its subsequent explanations using duality are not used here as premises. The recent [cluster-alphabet paper](../input/arxiv-2609.04839v1/source/manuscript.tex) establishes alphabet and kinematic geometry; it does not provide a new all-weight three-point coefficient-selection or final-entry theorem that would settle boundary injectivity.

Amplitude constraints also require care when restricting to the discriminant surface. Integrability of the restricted rational alphabet does not by itself supply a physical hexagon-function lift, with its branch-cut conditions and parity-odd transverse coproduct data. Importing a form-factor constraint solely by assuming antipodal duality would be circular. The exclusion (1)–(5) uses the independent form-factor construction and avoids that issue.

## Reconstruction route

The meaningful next finite computation is to apply the complete first-power map to the published physical prefix bases, after the required final-entry and symmetry conditions, rather than to rebuild the weaker pair-only space. The primary \(\mathcal C\) table is available through weight eight. The parser below exposes those tables directly; its initial exact extraction yields \(3,9,21,48\) nonzero symbols at weights one through four.

An all-weight induction would need a weight-independent definition of the allowed prefix and suffix spaces and a proof that a zero complete boundary jet has zero compatible coproduct. Neither finite empirical saturation nor the absence of a surviving witness establishes that induction. At present there is no demonstrated physical-space kernel from this family, and no claimed all-weight physical-space injectivity theorem.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/boundary-physical-constraint.py --source <Cfns.txt> [--basis-weight <n>]
```

[boundary-physical-constraint.py](boundary-physical-constraint.py) parses the primary coproduct table, verifies (2)–(4), checks the cube separators at depths zero through three, and records the repeated-discontinuity distinction. Its reusable `load_C_symbols` function returns exact sparse symbol bases without solving a generic integrability problem. [boundary-physical-constraint.json](boundary-physical-constraint.json) includes source provenance, the exact prefix basis, the separators, and the parsed low-weight symbols. The all-depth exclusion is the disjoint-support proof (5), and the all-family statement is the earliest-internal-letter argument (6).
