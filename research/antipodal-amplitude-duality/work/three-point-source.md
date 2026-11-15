# Two-loop three-point remainder source

The three-loop periodic differential equation requires the term \(-R_3^{(2)}\mathcal R_{4,1}^{(0)}\) in its weight-four source. The needed maximal symbol of \(R_3^{(2)}\) can be constructed from the published one- and two-loop BDS-like form factors without using antipodal duality. The result is stored in [three-point-source.json](three-point-source.json).

## Construction

In the \((a,b,c,d,e,f)\) alphabet, use

\[
E_1=-\operatorname{Orb}_{D_3}(a\otimes e),
\qquad
E_2=2\operatorname{Orb}_{D_3}(a^{\otimes3}\otimes e)
+4\operatorname{Orb}_{D_3}(a\otimes e^{\otimes3}).
\]

The first input is [arXiv:2204.11901v2, equation (57)](https://arxiv.org/html/2204.11901v2#S5.E57); the second is the form-factor equation labelled `eq:ff_two_loop` in the [supplied original letter](../input/arxiv-2112.06243v2/source/letter.tex). The orbit sum uses six simultaneous permutations of \((a,b,c)\) and \((d,e,f)\).

The logarithmic relation and the vanishing of positive-weight constants in the maximal symbol give

\[
\mathcal S_4(R_3^{(2)})=E_2-\tfrac12 E_1\shuffle E_1.
\]

The exact rational calculation gives 102 nonzero words in the six-letter \(a,\ldots,f\) basis, or 84 after multiplicative expansion into \(u,v,w,1-u,1-v,1-w\). These counts refer to these fixed bases. The JSON stores both forms as records with a letter list and a rational coefficient string. It contains no function-level zeta completion.

## Regulated collinear check

Set \(v=\epsilon\), \(w=1-u-\epsilon\) and retain the leading logarithmic normal-cone letters. The substitution is

\[
(u,v,w,1-u,1-v,1-w)
\longmapsto (u,\epsilon,1-u,1-u,1,u).
\]

In symbol notation the letter \(1\) maps to zero. The explicit \(\epsilon\) letter retains logarithms of the regulator. Applying this substitution to the constructed remainder gives the zero tensor, as required for its leading collinear limit. This is a check on the nonlinear source conversion; it does not perform the Grassmann projection or longitudinal integration required for the full periodic source.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/three-point-source.py
```

The dependency-free script writes the adjacent JSON and reports the two word counts and the zero collinear remainder. The source integral must combine this term with the independent four-point remainder and NMHV ratio using the same regulator and leading-singularity convention.
