# Graph-94 elliptic fiber

The actual leading-color four-loop form-factor graph 94 has a genuine elliptic seven-propagator cut **when two loop momenta are held as spectator parameters**. Its supplied numerator survives on this fiber. More strongly, the resulting meromorphic differential has a nontorsion residue divisor, so it cannot be written as an algebraic exact differential plus a finite linear combination of algebraic logarithmic differentials, even after a finite algebraic cover.

This is not a counterexample to the all-loop MPL proposition. The full cut has a different rational parametrization, and an exact loop rerouting separates its integrand into cut one-loop box factors over another base. The remaining spectator pushforward, relative cycle, and full graph sum have not been identified with an elliptic subquotient of the observable. The calculation gives a concrete nontrivial fiber and explains precisely why its existence alone is insufficient.

The geometry and divisor certificates are [four-loop-graph94-elliptic.py](four-loop-graph94-elliptic.py) and [four-loop-graph94-elliptic.json](four-loop-graph94-elliptic.json). The actual numerator reduction is [four-loop-graph94-numerator.md](four-loop-graph94-numerator.md). No scalar numerator is substituted.

## Physical cut selection

The [bounded subcut search](physical-subcut-search.md) found this case among the actual color-filtered graphs. In the source routing, take \(a=\ell_a,c=\ell_c\) as active loops and \(b=\ell_b,d=\ell_d\) as spectators. The seven cut equations are

\[
a^2=(a+b)^2=(q-a-b)^2=0,
\]
\[
(d+p_1-c)^2=(c-q)^2=(c-p_1)^2=0,
\qquad (a-c)^2=0.
\tag{1}
\]

These are source propagators \(1,12,13,6,7,8,3\). Two uncut propagators still depend on the active loops,

\[
c^2,\qquad(q-b-c)^2,
\tag{2}
\]

and the four spectator denominators are \(b^2,d^2,(d-p_2-p_3)^2,(d-p_2)^2\). All six are retained in the differential. Exact matching in the supplied routing finds only graph 94 and graph 164 with this seven-propagator support; graph 164 has identically zero color. This is not a proof of uniqueness after arbitrary reroutings or contact/composite-cut identifications.

Unlike selecting a curve inside a higher-dimensional maximal cut by unrelated equations, (1) defines an actual iterated integration fiber of the original graph. Nevertheless, fixing spectator variables is an additional projection choice; its behavior under subsequent integration is part of the outstanding question.

## Smooth elliptic curve

Use two-by-two momentum matrices with \(p^2=\det p\), and choose

\[
p_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
p_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
p_3=\begin{pmatrix}2&3\\2&3\end{pmatrix},
\]

\[
b=\begin{pmatrix}1&2\\3&5\end{pmatrix},\qquad
d=\begin{pmatrix}2&1\\4&5\end{pmatrix}.
\tag{3}
\]

The external ratios are \((u,v,w)=(1/6,1/3,1/2)\), in the open simplex. The spectator propagators are \(-1,6,4,4\), so this point does not impose another propagator cut.

Parametrize the two triple-cut conics by

\[
a=-\frac1{J_z}
\begin{pmatrix}3z-2&3z-4\\z(3z-2)&z(3z-4)\end{pmatrix},
\quad J_z=3z^2-6z-2,
\]

\[
c=\begin{pmatrix}
1+2(2t-1)/J_t&(8t-7)/J_t\\
2t(2t-1)/J_t&t(8t-7)/J_t
\end{pmatrix},\quad J_t=2t^2-4t+3.
\tag{4}
\]

Each conic parametrization follows by writing a null matrix as \((1,z)^T(X,Y)\) and solving the two remaining affine-linear mass-shell equations for \(X,Y\). The mixed propagator is

\[
(a-c)^2=\frac{F_0(z,t)}{J_zJ_t},
\]

\[
F_0=(30t^2-45t+24)z^2+(-44t^2+43t-18)z-16t^2+20t.
\tag{5}
\]

It has bidegree \((2,2)\). Setting \(Y=\partial_zF_0\) on \(F_0=0\) gives the quartic model

\[
Y^2=D(t)=3856t^4-9064t^3+8569t^2-3468t+324.
\tag{6}
\]

Its discriminant is

\[
\operatorname{disc}D=-2^{18}3^7\cdot31\cdot73\cdot56707459\ne0.
\]

Hence the projective normalization is a smooth genus-one curve. This is not inferred from numerical fitting.

The curve is not isotrivial in the physical external variables. Keep the spectators (3) and \(s_{13}=3\) fixed, but replace \(p_3\) by \((B,3;B,3)\). This varies the external simplex along \((u,v,w)=(1,B,3)/(B+4)\). The script derives the exact \((2,2)\) equation and its rational \(j(B)\). In particular,

\[
j(2)=\frac{203501563792740458063}{287391210128464896},\qquad
j(4)=-\frac{4456294226781738531026689}{10394881644267417600},
\]

which are distinct and both correspond to smooth fibers. The full rational formula is stored in the JSON.

## Actual differential

The twelve prescribed master-numerator substitutions for graph 94 reduce on the seven cut equations to

\[
N_{94}=s_{23}(q^2)^2
\left[(s_{12}-s_{13})c^2-2(s_{12}+s_{13})c\cdot p_2+s_{12}q^2\right].
\tag{7}
\]

Thus the numerator is independent of \(a,b,d\) on this cut, but is not constant on the elliptic fiber. At (3),

\[
N_{94}=-\frac{144(6t^2+5t-7)}{J_t},
\quad c^2=\frac{t(8t-7)}{J_t},
\quad(q-b-c)^2=-\frac{(t+1)(4t-5)}{J_t}.
\]

Define

\[
R(t)=\frac{N_{94}}{c^2(q-b-c)^2}
=\frac{144J_t(6t^2+5t-7)}{t(8t-7)(t+1)(4t-5)}.
\tag{8}
\]

The triple-cut Jacobians are \(J_z\) and \(-2J_t\). Their product cancels the denominators of the mixed equation, leaving the residue of \(N_{94}\,dz\wedge dt/[-2F_0]\). Using the source's leading-color coefficient \(-2\), symmetry factor \(2\), and spectator denominator product \(-96\), the oriented fiber differential is

\[
\omega_{94}=\frac1{192}\,R(t)\frac{dt}{Y},
\tag{9}
\]

up to the common loop-volume and residue convention. The constant does not affect the divisor-class test below. Neither active uncut denominator cancels against (7).

## Residue-divisor certificate

An algebraic exact differential has zero residues, while the residue divisor of \(d\log f\) is the principal divisor of \(f\). Thus a rational-residue differential whose cleared residue divisor is nontorsion in \(\operatorname{Pic}^0\) cannot be an exact algebraic differential plus a finite linear combination of algebraic logarithmic differentials. This tests the third-kind component directly, without an arbitrary choice of holomorphic/third-kind splitting.

For \(R(t)dt/Y\), the positive-sheet rational pole points and residues are

| \(t\) | \(Y\) | Residue |
| --- | --- | --- |
| \(0\) | \(18\) | \(-24/5\) |
| \(7/8\) | \(99/16\) | \(-12/5\) |
| \(-1\) | \(159\) | \(96/265\) |
| \(5/4\) | \(33\) | \(69/55\) |

The opposite-sheet residues have opposite signs. Multiplication by \(2915/3\) gives the primitive integral degree-zero divisor

\[
\mathcal D=-4664(P_0^+-P_0^-)-2332(P_1^+-P_1^-)
+352(P_2^+-P_2^-)+1219(P_3^+-P_3^-).
\tag{10}
\]

The exact arithmetic certificate is small. The smooth quartic has

\[
\#E(\mathbb F_7)=9,\qquad \#E(\mathbb F_{11})=10.
\]

Prime-to-characteristic rational torsion injects under good reduction; see [Snowden's elliptic-curve lecture, reduction of torsion points](https://websites.umich.edu/asnowden/teaching/2013/679/L08.html#reduction-of-torsion-points). These two counts force the rational torsion group to be trivial: primes other than 7 and 11 would have to divide both 9 and 10, while the 7- and 11-primary parts are excluded by the other reduction.

Modulo 7, \(t=1\) is a simple quartic root. The substitution \(X=1/(t-1)\), followed by the standard scaling of the cubic coefficient, gives

\[
E_7:\quad y^2=x^3+5x^2+6x+3.
\]

The four positive-sheet points map to \((2,6),(2,6),(1,1),(6,1)\). The class (10) is the sum of twice their integer weights, because the quartic sheet involution becomes elliptic negation with this branch-point origin. The sum is \((2,1)\), a nonzero point of order three. Consequently \(\mathcal D\) is nonzero over \(\mathbb Q\), and the torsion bound proves that it is nontorsion.

The script performs exact point counting and finite-field group arithmetic, checks every transformed point and group addition, and records additional good-prime reductions. As an orientation/normalization check, the all-unit-weight divisor vanishes, agreeing with the exact principal-divisor identity

\[
D(t)-(68t^2-73t+18)^2
=-24t(8t-7)(t+1)(4t-5).
\]

Thus the physical weighted divisor differs substantively from the natural logarithmic norm divisor. The obstruction also persists under finite algebraic covers: taking the norm of a putative principal multiple of the pulled-back divisor would make a nonzero integer multiple of \(\mathcal D\) principal downstairs. Equivalently, trace sends an exact-plus-logarithmic primitive on the cover to one on the base.

This proves a genuine elliptic third-kind feature of the chosen physical graph fiber. It does not by itself identify a non-unipotent period of the summed, spectator-integrated form factor.

## Alternative rational projection

The same full seven-cut variety has a different rational organization. Make the invertible loop routing

\[
h=a+b,\qquad y=c-p_1,\qquad k=d+p_1-c,
\quad b=h-a,\quad c=p_1+y,\quad d=k+y.
\tag{11}
\]

Its constant loop Jacobian is one. Equation (1) becomes

\[
a^2=(a-c)^2=0,\quad h^2=(q-h)^2=0,
\quad y^2=(y-p_2-p_3)^2=0,\quad k^2=0.
\tag{12}
\]

Each single- or double-cut quadric in (12) is rational in a spinor chart. For example, after writing a null momentum as \((1,z)^T(X,Y)\), the second cut is one affine-linear equation in \(X,Y\), leaving two rational parameters. The momenta \(h,y,k,a\) therefore give a rational parametrization of an open part of the full nine-dimensional cut. The elliptic curve arises from fixing the original \(b,d\), not from an intrinsic claim that this total cut is a genus-one variety.

The six remaining propagators factor exactly as

\[
c^2\,[(a-h)^2(a+q-h-c)^2]
\,[(k+y)^2(k+y-p_2)^2(k+y-p_2-p_3)^2].
\tag{13}
\]

Since (7) depends only on \(c\), the cut integrand separates over \((h,c)\) into an \(a\)-box and a \(k\)-box. The \(a\) box has denominator centers \(0,c,c+h-q,h\); its corner squares are \(c^2,0,0,0\) on (12), so it is a one-mass box with two propagators already cut. The \(k\) box has centers \(0,-y,p_2-y,p_2+p_3-y\); all four corner squares vanish, so it is a zero-mass box with one propagator cut.

This is an algebraic factorization of the actual cut integrand. No exchange of a singular regulated integral or cycle has been assumed. To turn it into an integrated result one must transport the relative cycle and endpoint prescription through (11), and then perform the remaining \((h,c)\) pushforward. It explains concretely why an elliptic fixed-spectator fiber need not survive as a non-MPL scalar observable. It also supplies a controlled alternative integration order for investigating that survival rather than inferring it from curve geometry alone.

## Remaining physical question

The task's MPL conclusion concerns the complete finite observable as a function of external kinematics. This calculation establishes neither the required physical cycle on the elliptic fiber nor the survival of its elliptic component after spectator integration, BDS-like subtraction, and the sum over all cut-compatible graph representations. Exact-routing support is narrower than full cut equivalence under loop rerouting.

The next useful calculation is the cycle-respecting pushforward in (11), or a full physical cut-state sum that determines its relative cohomology class. Repeating the genus or numerator-survival checks would not answer that question. No counterexample to the original proposition has been obtained.

```sh
uv run research/antipodal-amplitude-duality/work/physical-subcut-search.py
uv run research/antipodal-amplitude-duality/work/four-loop-graph94-numerator.py
uv run research/antipodal-amplitude-duality/work/four-loop-graph94-elliptic.py
```
