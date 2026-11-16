# A kernel for every finite collinear jet

No fixed finite number of complete period-free collinear powers determines the constrained symbol at all weights. There is an explicit nonzero pure-MPL symbol of weight \(4P+4\) whose period-free expansion vanishes through power \(v^P\) on every collinear edge, for every integer \(P\ge0\). The construction obeys the alphabet, first-entry, final-entry, symmetry, integrability, and pair exclusions used in the [cluster-space analysis](cluster-route.md).

This is a mathematical obstruction to reconstruction from finite-power data under those listed conditions. It is not a counterexample to physical antipodal duality. Additional physical constraints can remove these functions, and the construction does not claim that every positive-weight-period part of a chosen function representative vanishes.

The [physical branch-cut follow-up](boundary-physical-constraint.md) does remove this family: its internal \(T\) prefixes violate recursive branch-cut regularity. Consequently this construction is not a finite-jet obstruction in the stronger published \(\mathcal C\)-space. The [physical-space rank test](boundary-physical-jet.md) must be considered separately.

## Constrained single-variable family

Use the cluster letters

\[
a=\frac{u}{vw},\quad b=\frac{v}{uw},\quad c=\frac{w}{uv},
\qquad d=\frac{1-u}{u},\quad e=\frac{1-v}{v},\quad f=\frac{1-w}{w},
\qquad u+v+w=1.
\]

The exact identities \(1+a=ef\), \(1+b=df\), \(1+c=de\) allow the logarithmic substitutions

\[
T_a=e+f,\qquad T_b=d+f,\qquad T_c=d+e.
\]

Let \(W(A,T)\) be a binary word of length \(n\) that begins with \(A\), ends with \(T\), and contains no adjacent \(TT\). Define the tensor

\[
\mathcal S_W=W(a,T_a)+W(b,T_b)+W(c,T_c).
\tag{1}
\]

Each term in (1) is integrable because both of its letters are functions of one variable. It begins in \(a,b,c\) and ends in \(d,e,f\). Every occurrence of a \(T\) is separated from the next one by an \(A\), so no two distinct \(d,e,f\) can be adjacent. A letter \(a\) neighbors only \(e,f\), and cyclically, so \(ad,be,cf\) never occur. The sum is invariant under all of \(S_3\), including the swap of the two factors in each \(T_x\).

Different binary patterns have disjoint supports: their slots containing \(a,b,c\) and \(d,e,f\) differ. Consequently any nontrivial linear combination of distinct \(\mathcal S_W\)'s is a nonzero tensor. This does not require the words to have different numbers of \(T\)'s.

The family has actual MPL representatives. In symbol order, define

\[
H_{\varnothing}(x)=1,\qquad H_{A^m}(x)=\frac{\log^m x}{m!},
\]

\[
H_{VA}(x)=\int_0^x H_V(t)\frac{dt}{t},\qquad
H_{VT}(x)=\int_0^x H_V(t)\frac{dt}{1+t}.
\tag{2}
\]

The pure initial \(A\)-powers use the standard tangential zero basepoint. Once a prefix contains a \(T\), its behavior at zero is \(O(x\log^r x)\), and subsequent integrals in (2) converge there. Thus \(H_W\) is an ordinary weight-\(n\) HPL on \(0,-1\), and

\[
\mathcal F_W(u,v)=H_W(a)+H_W(b)+H_W(c)
\]

has symbol \(\mathcal S_W\). The logarithmic identities above express it in precisely the six-letter alphabet of the constrained space.

## Period-free expansion

Here “period-free” means the formal quotient in which positive-weight constant endpoint periods multiply zero. The regularized connection between the positive-real endpoints zero and infinity for the alphabet \(0,-1\) has such constants: the change \(y=x/(1+x)\) turns it into the \(0,1\) connection. At the level used here, those constants can be discarded while retaining every rational coefficient and every kinematic logarithm.

This projection is stronger than taking only the highest iterated length of a power coefficient: all logarithmic degrees with rational coefficients are retained. It still does not determine positive-weight-period multiples of shorter functions. No analytic independence of numerical zeta values is required for the formal graded quotient.

Put \(L=\log x\). For every binary word of length \(n\), the period-free expansion at infinity has the form

\[
H_W(x)=\frac{L^n}{n!}+
\sum_{r\ge1}x^{-r}C_{W,r}(L),
\tag{3}
\]

with polynomial coefficients. The leading term is independent of the binary pattern. This follows directly from (2): both \(d\log x\) and \(d\log(1+x)\) have leading form \(dx/x\), and the omitted integration constants are positive-weight endpoint periods.

Writing \(V\) for the prefix of length \(n-1\), the exact coefficient recurrence is

\[
(\partial_L-r)C_{VA,r}=C_{V,r},
\]

\[
(\partial_L-r)C_{VT,r}
=\sum_{j=0}^r(-1)^jC_{V,r-j},
\qquad C_{V,0}=\frac{L^{n-1}}{(n-1)!}.
\tag{4}
\]

For \(r>0\), \((\partial_L-r)^{-1}\) is a finite operator on polynomials:

\[
(\partial_L-r)^{-1}
=-\sum_{j\ge0}\frac{\partial_L^j}{r^{j+1}}.
\]

Hence (4) computes every fixed inverse power exactly without a fit to numerical asymptotics.

At the other endpoint, if \(W\) contains \(s\) letters \(T\), then

\[
H_W(x)=O(x^s\log^n x),\qquad x\to0.
\tag{5}
\]

Every \(T\)-integration raises the smallest power by one; an \(A\)-integration preserves it. This proves (5) by induction.

## Complete first-power kernel

Restrict initially to words with at least two \(T\)'s. The internal \(T\)-positions form a nonempty independent set \(I\) in the path of positions \(2,\ldots,n-2\). The number of such patterns is \(F_{n-1}-1\), where \(F_0=0,F_1=1\).

The first coefficient of (3) has a simple closed form:

\[
C_{W,1}=p_n+\sum_{j\in I}p_j,\qquad
p_j=(-1)^{n-j}(1-\partial_L)^{-(n-j+1)}
\frac{L^{j-1}}{(j-1)!}.
\tag{6}
\]

The polynomials \(p_j\) have distinct degrees \(j-1\), so they are linearly independent. A linear combination of these words has zero leading and first-power large-\(x\) data exactly when both its coefficient sum and every internal-position incidence sum vanish.

For \(n\ge6\), the augmented incidence vectors \((1,\mathbf1_I)\) have rank \(n-2\). Indeed, the singleton sets affinely span the hyperplane with coordinate sum one, of dimension \(n-4\), and any nonadjacent pair lies outside it. Thus the affine hull has dimension \(n-3\). It follows that the kernel dimension within this explicit family is

\[
\boxed{F_{n-1}-n+1,\qquad n\ge6.}
\tag{7}
\]

This is a statement about the joint complete period-free leading and first-power expansion. The small-\(b\) contribution starts at \(v^2\) by (5). After the common leading term has canceled, a nonzero polynomial \(p(L)\) in the large-\(a,c\) first-power coefficient cannot disappear under their sum: its highest \(\log v\) coefficient is multiplied by \(b_0/u+u/b_0>0\), where \(b_0=1-u\). Therefore the incidence rank also gives the rank of the actual boundary data for this family.

At weight six, (7) gives zero. The three kernels of the maximal-length first jet in [boundary-injectivity.md](boundary-injectivity.md) can therefore be detected by shorter-length first-power information. At weights seven and eight, the complete period-free first-power kernel in this family has dimensions two and six, respectively. Only even weights correspond to the loop orders in the original problem.

An explicit weight-eight example is

\[
\boxed{
\mathcal F_{\mathrm{ATATAAAT}}
-\mathcal F_{\mathrm{ATAATAAT}}
-\mathcal F_{\mathrm{AAATAAAT}}
+\mathcal F_{\mathrm{AAAATAAT}}.}
\tag{8}
\]

Its incidence combination is
\(\{2,4\}-\{2,5\}-\{4\}+\{5\}=0\), with the final position eight understood in every word. Thus its complete period-free zeroth and first powers vanish. Its symbol is nonzero by the disjoint-slot-support argument.

The same recurrence detects it at the next order. The single-variable rectangle in (8) has

\[
C_{\mathrm{rect},2}(L)=\frac{L}{32}+\frac{11}{64}
\]

at infinity, and its \(x^2\) coefficient at zero is

\[
\frac{L^4}{48}-\frac{3L^3}{8}
+\frac{49L^2}{16}-\frac{209L}{16}+\frac{769}{32}.
\]

At the fixed cross ratio \(u=1/2\), its cyclic sum consequently has a nonzero period-free \(v^2\log^4v\) coefficient \(1/3\). The second power is therefore required to detect this particular witness.

## A cube at arbitrary depth

The same mechanism gives an obstruction for every prescribed finite jet depth. Fix an integer \(P\ge0\), put

\[
n=4P+4,\qquad
F=\{2,4,\ldots,2P\}\cup\{n\},\qquad
O=\{2P+2,2P+4,\ldots,4P+2\}.
\]

There are \(P+1\) fixed \(T\)'s and \(P+1\) optional positions. For each subset \(J\subseteq O\), let \(W_J\) have \(T\)'s precisely at \(F\cup J\), with \(A\)'s elsewhere. Define

\[
\boxed{\mathcal K_P=\sum_{J\subseteq O}(-1)^{|J|}
\mathcal F_{W_J}.}
\tag{9}
\]

All \(T\)'s occupy even positions and are separated by \(A\)'s, so every summand obeys the constraints. The different slot patterns have disjoint symbol support, proving \(\mathcal S(\mathcal K_P)\ne0\).

At small \(x\), every summand has at least \(P+1\) \(T\)'s, and hence is \(O(x^{P+1}\log^n x)\). At large \(x\), selecting the difference between \(T\) and \(A\) at one optional position costs at least one inverse power, because

\[
d\log(1+x)-d\log x=-\frac{dx}{x(1+x)}.
\tag{10}
\]

More formally, (4) shows that the coefficient of \(x^{-r}\) is a multiaffine polynomial of degree at most \(r\) in the optional-letter indicators. Each factor from (10) raises the inverse-power degree by at least one, while the polynomial inverse \((\partial_L-r)^{-1}\) preserves it. The alternating sum over \(P+1\) optional positions therefore annihilates every coefficient with \(r\le P\).

On the \(v\to0\) edge, \(a,c\) are large and \(b\) is small:

\[
a\sim\frac{u}{(1-u)v},\qquad
c\sim\frac{1-u}{uv},\qquad
b\sim\frac{v}{u(1-u)}.
\]

Substituting these rational expansions cannot restore a vanished lower power. Equations (5) and (10) thus prove

\[
\boxed{
\mathcal K_P=O(v^{P+1}\log^n v)
\quad\text{in the period-free quotient}.}
\tag{11}
\]

The \(S_3\) invariance gives the same result at the other two edges. The construction is at the even weight \(4P+4\), corresponding to loop order \(2P+2\), so it applies within the weight parity of the research problem.

The infinity normalization is essential to the scope: the canonical zero-basepoint MPLs can retain period-weighted boundary terms that are absent in (3). Equation (11) does not claim literal numerical vanishing of those terms. It proves an exact kernel of every finite period-free boundary jet, and hence shows that finite-power symbol data plus the listed homogeneous constraints cannot alone prove the full all-loop coefficient identity.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/boundary-full-jet-family.py

The [certificate](boundary-full-jet-family.json) records the incidence ranks at weights six through ten, the explicit weight-eight rectangle, and the cubes at depths zero, one, and two. The cube checks retain the entire polynomials in the inverse-power coefficients rather than only their highest logarithms. The unrestricted theorem follows from (4), the independent-set count, and the finite-difference argument; it is not extrapolated from these checks.
