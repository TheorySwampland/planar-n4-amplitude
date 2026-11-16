# Boundary-map kernel

Complete maximal-length first-power collinear data does not determine a global symbol under the alphabet, symmetry, entry, integrability, and pair-adjacency constraints used in the [saved finite-space calculation](cluster-route.md). The map is injective at weights two and four, but has a three-dimensional kernel at weight six. An explicit family of actual MPL symbols proves that this ambiguity persists at every even weight \(n\ge6\), with dimension at least \(F_{n-1}-2\), where \(F_m\) is the Fibonacci sequence.

This is a limitation of reconstruction from the specified boundary data and structural constraints. It is not a counterexample to the physical duality. The functions in the kernel can have shorter-length first-power terms, so the result does **not** rule out reconstruction from complete first-power functions or from stronger physical constraints.

The [later physical-constraint test](boundary-physical-constraint.md) finds that recursive branch-cut regularity excludes every member of the binary ambiguity family used here. The weak-space ranks remain exact, but these witnesses are not admissible ambiguities in the stronger published \(\mathcal C\)-space. Its separate [jet calculation](boundary-physical-jet.md) restores injectivity at the computed low weights under that space-membership hypothesis.

## Boundary operation

Use the letters

\[
a=\frac{u}{vw},\quad b=\frac{v}{wu},\quad c=\frac{w}{uv},
\qquad d=\frac{1-u}{u},\quad e=\frac{1-v}{v},\quad f=\frac{1-w}{w},
\qquad w=1-u-v.
\]

At \(v\to0\), with \(u\) fixed, write \(U=[u]\), \(B=[1-u]\), \(L=[v]\). The leading letter map is

\[
\begin{array}{c|rrrrrr}
 &a&b&c&d&e&f\\ \hline
N &U-B-L&-U-B+L&-U+B-L&B-U&-L&U-B .
\end{array}
\tag{1}
\]

All logarithmic powers of \(v\) are retained. For a weight-\(n\) symbol with only \(d,e,f\) final entries, set

\[
D=N(F^d),\qquad E=N(F^e),\qquad F=N(F^f).
\]

The [regular last-entry jet formula](physical-collinear-symbol-jet.py) becomes

\[
\boxed{J=-E+\frac{F}{u(1-u)},}
\tag{2}
\]

where \(J\) is the maximal length-\((n-1)\) symbol of the ordinary first-\(v\) coefficient. Indeed \(d\log d\) has no normal derivative, \(d\log e\) has regular coefficient \(-1\), and \(d\log f\) has regular coefficient \(1/[u(1-u)]\). Singular normal derivatives contribute only shorter iterated length to the positive-power coefficient.

The leading weight-\(n\) symbol is

\[
\boxed{N(F)=(D-F)\otimes(B-U)-E\otimes L.}
\tag{3}
\]

The coefficients of the boundary tensors \(D,E,F\) are rational constants. Since \(u(1-u)\) is nonconstant, \(J=0\) is equivalent to \(E=F=0\): after multiplying (2) by \(u(1-u)\), equate each coefficient of \(1,u,u^2\), for every tensor word. No sampling in \(u\) is used.

For an \(S_3\)-invariant symbol, exchanging \(u,w\) exchanges the \(d,f\) tails and acts on the boundary alphabet by \(U\leftrightarrow B\), \(L\mapsto L\). Hence \(D=\iota(F)\), where \(\iota\) is that letter exchange. Therefore

\[
\ker J=\ker(D,E,F)\subseteq\ker N
\tag{4}
\]

at every weight in the stated space. Adding leading-power data cannot remove an ambiguity already invisible to the maximal first-power map.

## Exact finite-space result

The input is the previously computed \(S_3\)-orbit basis in [cluster-dimension.json](cluster-dimension.json). No old integrability system was recomputed. Its constraints are:

* Integrability in both independent simplex variables.
* First entry in \(a,b,c\), and final entry in \(d,e,f\).
* Full \(S_3\) invariance.
* No adjacent distinct \(d,e,f\) letters.
* No adjacent \(ad,be,cf\), in either order.

The new calculation expands the finite group orbits, applies (1) to the final-entry tails, and computes ranks over \(\mathbb Q\). Every boundary tensor and every rational-prefactor coefficient is retained.

| Weight | Source dimension | Leading rank | First-jet rank | Joint rank | First-jet kernel dimension |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2\) | \(1\) | \(1\) | \(1\) | \(1\) | \(0\) |
| \(4\) | \(8\) | \(7\) | \(8\) | \(8\) | \(0\) |
| \(6\) | \(51\) | \(31\) | \(48\) | \(48\) | \(3\) |

On the subspace whose leading symbol vanishes, the dimensions are \(0,1,20\); the first-jet ranks there are \(0,1,17\). This homogeneous subspace is relevant to an ambiguity between candidate symbols whose leading collinear data already agree. It does not assert that every individually normalized physical observable has zero leading boundary value.

Let \(\mathcal O(w)\) mean the sum over distinct \(S_3\) images of the word \(w\), extended linearly. A primitive integral basis of the weight-six kernel is

\[
\begin{aligned}
K_1={}&\mathcal O(aaaeae+aaaeaf-aaeaae-aaeaaf),\\
K_2={}&\mathcal O(aaaeae+aaaeaf-aeaaae-aeaaaf),\\
K_3={}&\mathcal O(aaaeae+aaaeaf-aeaeae-aeaeaf-aeafae-aeafaf).
\end{aligned}
\tag{5}
\]

Each vector has zero normal \(d,e,f\) tails separately. The [exact record](boundary-injectivity.json) retains their coordinates in the saved basis and these shorter orbit expressions.

## All-weight family

There is an elementary explanation of (5). The exact multiplicative identities

\[
1+a=ef,\qquad 1+b=df,\qquad 1+c=de
\tag{6}
\]

give logarithmic letters \(T_a=e+f\), \(T_b=d+f\), \(T_c=d+e\). Choose a binary word \(W(A,T)\) of length \(n\) with the following properties: it begins with \(A\), ends with \(T\), has no adjacent \(T\)'s, and contains at least two \(T\)'s. Define

\[
S_W=W(a,T_a)+W(b,T_b)+W(c,T_c),
\tag{7}
\]

expanding each \(T_i\) linearly in the physical letters.

Every summand is a symbol in the single variable \(a_i\), with letters \(a_i,1+a_i\), and is therefore integrable. The sum is \(S_3\)-invariant. Its first entry is in \(a,b,c\), and its final entry is in \(d,e,f\). There are no adjacent \(d,e,f\) entries because there is no \(TT\), and \(a_i\) is adjacent only to the two allowed final letters distinct from its paired \(d_i\). Thus all the stated constraints hold at every weight.

Let

\[
\alpha=U-B-L,\qquad \gamma=-U+B-L.
\]

The boundary map gives

\[
N(a)=N(T_a)=\alpha,\qquad N(c)=N(T_c)=\gamma,\qquad N(T_b)=0.
\]

The \(b\)-summand contributes zero to every leading final-entry tail because, after removing its final \(T_b\), at least one internal \(T_b\) remains. In the other two summands all prefix letters map to the same letter. Consequently, independently of the placement or number of internal \(T\)'s,

\[
\boxed{
N(S_W^d)=\gamma^{\otimes(n-1)},\quad
N(S_W^e)=\alpha^{\otimes(n-1)}+\gamma^{\otimes(n-1)},\quad
N(S_W^f)=\alpha^{\otimes(n-1)}.
}
\tag{8}
\]

Every difference \(S_W-S_{W'}\) therefore lies in \(\ker J\) and \(\ker N\).

The number of binary words beginning with \(A\), ending with \(T\), and containing no \(TT\) is \(F_{n-1}\), with \(F_0=0,F_1=1\). Exactly one has only one \(T\), namely \(A^{n-1}T\). The allowed collection in (7) has \(F_{n-1}-1\) members. Distinct binary patterns have disjoint support according to whether each slot is in \(abc\) or \(def\); no \(S_3\) permutation changes that pattern. Hence the \(S_W\)'s are linearly independent, and their differences with one fixed member have dimension \(F_{n-1}-2\). In particular,

\[
\boxed{\dim\ker J\ge F_{n-1}-2,\qquad n\ge5.}
\tag{9}
\]

At weights \(6,8,10,12\), this lower bound is \(3,11,32,87\). Only at weight six has the entire constrained kernel been computed here; equality at later weights is not asserted. At weight six the four patterns are

\[
AAATAT,\qquad AATAAT,\qquad ATAAAT,\qquad ATATAT,
\]

and their three differences reproduce exactly (5).

## MPL realization and scope

The family has an explicit pure MPL lift. Define \(H_\varnothing=1\), \(H_{A^m}(x)=\log^m x/m!\), and use the last-letter recursion

\[
dH_{VA}(x)=H_V(x)\frac{dx}{x},\qquad
dH_{VT}(x)=H_V(x)\frac{dx}{1+x}.
\tag{10}
\]

The basepoint is tangential at zero. Once a \(T\) has appeared, the integral is \(O(x\log^p x)\), so subsequent integrations at zero converge in the ordinary sense. These are weight-\(n\) HPLs on \(0,-1\). The function

\[
\mathscr F_W(u,v,w)=H_W(a)+H_W(b)+H_W(c)
\]

has exactly the symbol (7), and its differences realize the kernel by actual MPL functions on the positive simplex.

Vanishing of (2) means absence of the **maximal length \(n-1\)** part of the first-power coefficient. It does not imply \(\mathscr F_W-\mathscr F_{W'}=O(v^2)\) as a function. This distinction can be exhibited explicitly. Modulo positive-weight periods, write the large-\(x\) expansion

\[
H_W(x)=\frac{\log^n x}{n!}+\frac{P_W(\log x)}x+O(x^{-2}\log^n x).
\]

With \(\ell_x=\log x\), the unique polynomial \(P_W\) obeys

\[
(\partial_{\ell_x}-1)P_{VA}=P_V,\qquad
(\partial_{\ell_x}-1)P_{VT}
=P_V-\frac{\ell_x^{|V|}}{|V|!},\qquad P_\varnothing=0.
\tag{11}
\]

For the three differences in (5), the resulting polynomials are

\[
\frac{\ell_x^3}{6}+2\ell_x^2+10\ell_x+20,\qquad
\frac{\ell_x^3}{6}+\frac32\ell_x^2+5\ell_x+5,\qquad
-\ell_x-5.
\tag{12}
\]

Their first-\(v\) coefficients, modulo periods, include

\[
\frac{1-u}{u}P(-\log v+\log u-\log(1-u))
+\frac{u}{1-u}P(-\log v-\log u+\log(1-u)).
\tag{13}
\]

The small-\(b\) summand starts at \(v^2\) because the pattern has at least two \(T\)'s. The polynomials in (12) are independent, and their degree is below five, explaining both their invisibility to the computed maximal jet and their visibility to shorter-length first-power data.

The conclusion is therefore precise: the established leading-log/NLL symbol identities, even if extended to every logarithmic degree at **maximal first-power length**, cannot by themselves determine the global symbol under only the listed structural conditions. Stronger physical constraints, shorter-length first-power information, higher powers, or a direct global identity can still resolve these ambiguities. No all-loop completeness of the chosen six-letter symbol space is assumed.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/boundary-injectivity.py

The script reads the saved orbit bases, performs only the new boundary-map ranks, and checks the explicit all-weight-family construction through weight eight. Its last calculation verifies the shorter-length polynomials in (12). The all-weight result follows from (6)–(9), not from extrapolating those finite checks. The input hash, exact ranks, kernel vectors, and family certificate are retained in [boundary-injectivity.json](boundary-injectivity.json).
