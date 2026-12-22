# Symmetric weight-four bridge test

Adding the missing symmetric odd function from the complete source basis does not suffice to solve either weighted first-moment equation. The saved eighty-column ansatz together with

\[
\zeta_2S_4,\qquad S_4=F_1(u,v,w)+F_1(v,w,u)+F_1(w,u,v),
\]

gives a necessary differential system with 241 rows and 81 columns. Its coefficient rank is 80, and each right-hand side raises the rank to 81. This is a bounded extension of the [old product-space exclusion](product-fit.md), not an exclusion of the complete physical hexagon space.

## Source normalization

The [exact lower-weight bridge](full-basis-normalization.md) identifies all differences of the three source \(F_1\) orientations with the old odd weight-four functions and logarithmic products. Their symmetric sum is the one new primitive direction. Appendix B of [the retained arXiv:1308.2276v2 source](source/1308.2276v2/README.md) gives

\[
C_{1-u}S_4=C_{1-v}S_4=C_{1-w}S_4=\widetilde\Phi_6,
\qquad C_uS_4=C_vS_4=C_wS_4=0.
\]

Writing \(H_{\vec a}^u=H_{\vec a}(1-u)\), its remaining entry is

\[
\begin{aligned}
C_{y_u}S_4={}&-2(H_3^u+H_3^v+H_3^w)-2(H_{2,1}^v+H_{2,1}^w)+6\zeta_3\\
&+\log v\,(H_2^w-H_2^u-H_2^v+2\zeta_2)
+\log w\,(H_2^v-H_2^u-H_2^w+2\zeta_2),
\end{aligned}
\]

with the other two entries obtained cyclically and \(S_4(1,1,1)=0\). The full period terms are retained.

## Finite certificate

[full-basis-s4.py](full-basis-s4.py) reads the saved old matrix unchanged and constructs only the extra column. The algebraic differential coefficients are specialized at the same rational point

\[
(u,v,w)=(1/4,1/5,7/25),\qquad \sqrt\Delta=13/100;
\]

the lower-weight functions remain formal, exact coaction coordinates. No amplitude or special-function values are sampled.

The original 72-row witness acts nontrivially on the new column. Thus the new source direction removes that particular obstruction. A new 73-row rational witness \(\lambda\), preserved in [full-basis-s4.json](full-basis-s4.json), instead satisfies

\[
\lambda A_{81}=0,\qquad
\lambda(b_{10},b_{01})=(-25/18,-25/9).
\]

The script checks these contractions exactly against [full-basis-s4-matrix.json](full-basis-s4-matrix.json). The only extra lower coordinate required during normalization is the constant \(\zeta_2\zeta_3\); it cancels from the final operator output, so no additional differential row is needed. Introducing it does not impose an independence assumption between weight-five periods.

Reproduce this new-column computation with:

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-s4.py
```

This failure motivates importing the remaining complete-basis directions, including the new weight-five primitives and all 33 irreducible odd weight-six functions. It does not establish an alphabet obstruction, a purity failure, or a primitive mismatch for the actual weighted integral.
