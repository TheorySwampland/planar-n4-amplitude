# Unsymmetrized principal remainder

Status: twelve depth-three sources of the exact normal-remainder graph reduce to two positive coefficient seeds, with explicit signed harmonic prefactors. Two upper graph leaves have negative coefficients, so positivity cannot be propagated by requiring every intermediate remainder state to be positive. This is not a counterexample to the root remainder or the amplitude. A first-tangential-strip diagnostic of the complete unsymmetrized remainder has a positive endpoint asymptotic. The new deductions await independent review.

## Definition and scope

Use

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1),\qquad
R_{\rm unsym}=F_{\rm mixed}-S_4,
$$

where $S_4$ is the principal tensor proved positive in [principal-uniform-new.md](principal-uniform-new.md). The exact source graph is [remainder-uniform.json](remainder-uniform.json), constructed from the physical radial expression. Its normal remainder states are denoted $B_{p,j}(x)$, with prefix $p$, and the root is projected to its nonconstant $x$ part to obtain the mixed remainder.

The canonical graph derivation and its positive integration operators are recorded in [remainder-uniform.md](remainder-uniform.md). This note concerns the twelve depth-three sources and two leaf states; it neither assumes nor proves positivity of the complete root $B_{\emptyset,j}$.

## Four source atoms

Write

$$
h_j=H_{j-1},\qquad b_j=H_{j-1}^{(2)},\qquad
\delta_j(x)=2\zeta_2-b_j-\operatorname{Li}_2(x).
$$

All twelve depth-three sources lie in the four-dimensional span

$$
\begin{aligned}
A_j(x)&=\frac{h_j\delta_j(x)}j,&
B_j^{\rm atom}(x)&=\frac{\delta_j(x)}{j^2},\\
C_j(x)&=\frac{H_{001}(x)+H_{011}(x)}j,&
D_j(x)&=\frac{(2\zeta_2-b_j)H_1(x)-H_{101}(x)}j.
\end{aligned}
$$

The label $B_j^{\rm atom}$ is distinct from the graph remainder $B_{p,j}$. Exact coefficient rows are:

| Prefix | $A_j$ | $B_j^{\rm atom}$ | $C_j$ | $D_j$ |
| --- | ---: | ---: | ---: | ---: |
| 011 | $-3/8$ | $0$ | $-1/4$ | $1/8$ |
| 012 | $3/8$ | $1/8$ | $1/4$ | $0$ |
| 021 | $1/4$ | $0$ | $3/8$ | $-1/8$ |
| 022 | $-1/4$ | $1/8$ | $-3/8$ | $1/4$ |
| 111 | $-5/16$ | $-1/16$ | $-1/16$ | $1/16$ |
| 112 | $5/16$ | $3/16$ | $1/16$ | $1/16$ |
| 121 | $3/16$ | $1/16$ | $1/16$ | $1/16$ |
| 122 | $-3/16$ | $-1/16$ | $-1/16$ | $-1/16$ |
| 211 | $-1/16$ | $1/16$ | $-3/16$ | $1/16$ |
| 212 | $1/16$ | $-1/16$ | $3/16$ | $-1/16$ |
| 221 | $1/16$ | $-1/16$ | $5/16$ | $-3/16$ |
| 222 | $-1/16$ | $3/16$ | $-5/16$ | $5/16$ |

[The exact reduction script](principal-remainder/source-reduction.py) checks these identities against every source term in the graph, using the finite stuffle identity

$$
H_{j-1}(1,2)+H_{j-1}(2,1)+H_{j-1}(3)
=H_{j-1}H_{j-1}^{(2)}.
$$

No normal order is sampled to infer the table.

## Two positive coefficient seeds

The source operator is

$$
V_jf(x)=x^{-j}\int_0^x\frac{t^{j-1}}{1-t}f(t)\,dt,
\qquad
[x^n]V_jf=\frac1{n+j}\sum_{m=0}^n[x^m]f.
$$

Define

$$
\Delta_{n,j}=2\zeta_2-H_{j-1}^{(2)}-H_n^{(2)}>0,
\qquad
Z_n=H_n^{(3)}+H_n(2,1)\ge0.
$$

Then the four atoms have exact images

$$
\begin{aligned}
[x^n]V_jA_j&=\frac{h_j\Delta_{n,j}}{j(n+j)},\\
[x^n]V_jB_j^{\rm atom}&=\frac{\Delta_{n,j}}{j^2(n+j)},\\
[x^n]V_jC_j&=\frac{Z_n}{j(n+j)},\\
[x^n]V_jD_j&=\frac{H_n\Delta_{n,j}+Z_n}{j(n+j)}.
\end{aligned}
$$

For the last identity, the finite stuffle relation

$$
H_n(1,2)=H_nH_n^{(2)}-H_n^{(3)}-H_n(2,1)
$$

combines the two terms before their signs are considered. Thus, for a row $(\alpha,\beta,\gamma,\eta)$ in the table,

$$
\boxed{
[x^n]V_jC_{p,j}
=\frac{(\alpha h_j+\beta/j+\eta H_n)\Delta_{n,j}
+(\gamma+\eta)Z_n}{j(n+j)}.
}
$$

This leaves only two positive seeds with explicit harmonic prefactors. It retains the tail $\Delta_{n,j}$ exactly. The source functions themselves need not have nonnegative Taylor coefficients; it is their particular $V_j$ images that admit this representation.

## Negative upper leaves

The graph states with prefixes 111 and 222 have no children. Their remainders are therefore exactly their source images, with no omitted descendants:

$$
\boxed{
[x^n]B_{111,j}
=\frac{(H_n-5H_{j-1}-1/j)\Delta_{n,j}}
{16j(n+j)},
}
$$

$$
\boxed{
[x^n]B_{222,j}
=\frac{(5H_n-H_{j-1}+3/j)\Delta_{n,j}}
{16j(n+j)}.
}
$$

These states change sign across index space. In particular,

$$
[x^0]B_{111,j}
=-\frac{(5jH_{j-1}+1)(2\zeta_2-H_{j-1}^{(2)})}{16j^3}<0
\qquad(j\ge1),
$$

and a mixed-relevant exact example is

$$
\boxed{[x^1]B_{111,2}=-\frac{3(\zeta_2-1)}{32}<0.}
$$

For the other leaf, $[x^0]B_{222,j}<0$ for $j\ge3$. At any fixed positive $n$, it is also negative once $j$ is sufficiently large, because $H_{j-1}$ grows without bound. Conversely, either leaf becomes positive at sufficiently large $n$ with $j$ fixed.

These facts exclude an induction that demands nonnegative coefficients for every node of the 42-state graph. The negative contribution from prefix 111 survives as a genuine mixed sector after the outer color-one operators. It must be compensated by other states. None of these formulas is a negative coefficient of the complete root remainder or of the amplitude.

## Complete-root strip diagnostic

A separate bounded diagnostic concerns the actual unsymmetrized root remainder, rather than an intermediate state. By symmetry of the physical face,

$$
[x]F_{\rm mixed}(x,y)=g_1(y)-g_1(0),
$$

where the established first-normal expression is $g_1(y)=C(y)/y+B(y)$. The tensor source gives $[x]S_4$ exactly by retaining the HPL words in $x$ with one final $1$ and otherwise zeros. Thus

$$
[x]R_{\rm unsym}(x,y)=\frac{C(y)}y+D(y)+\text{constant},
$$

with $D$ a finite exact HPL combination saved in [first-strip.json](principal-remainder/first-strip.json).

Let $L=-\log(1-y)$. Shuffle regularization of initial $1$ letters and the convergent endpoint MZV identities give

$$
\begin{aligned}
[x]R_{\rm unsym}(x,y)
={}&\left(\frac{17\zeta_2^2}{320}-\frac{\zeta_2}{32}
+\frac{\zeta_3}{48}\right)L^3\\
&+\left(\frac{\zeta_2^2}{160}-\frac{\zeta_2}{32}
+\frac{3\zeta_3}{16}-\frac{13\zeta_5}{32}\right)L^2+O(L).
\end{aligned}
$$

The leading coefficient is positive already from $\zeta_2>1$, $\zeta_3>1$. The difference between $C(y)/y$ and $C(y)$ is power-suppressed times a fixed logarithmic polynomial, so it cannot alter these terms. This proves positivity of the complete first-tangential strip sufficiently close to the endpoint. It does not prove coefficientwise positivity of that strip or of every normal remainder.

## Artifact and remaining scope

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/principal-remainder/source-reduction.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/principal-remainder/first-strip.py
```

The first command produces [source-reduction.json](principal-remainder/source-reduction.json), including all twelve exact rows, the two-seed formula, and the negative intermediate coefficient. The second produces the exact root-strip HPL expression and endpoint logarithmic coefficients. There is no coefficient-box scan or new normal-family enumeration.

The full root remainder has not been proved positive and no negative coefficient of it has been established here. The useful conclusion is narrower: combine the graph sources before bounding them, retain the joint harmonic tail, and allow the already-proved principal reserve to absorb signed intermediate contributions.
