# Graph-94 causal pushforward

The elliptic fixed-spectator fiber of graph 94 does not give an elliptic obstruction on the causally completed six-cut studied here. After restoring the inner massless box with its Feynman prescription, the remaining positive-energy phase integrals are coefficientwise hyperlogarithmic in dimensional regularization. An explicit outer angular change of variables reduces every required letter to a finite alphabet on a punctured projective line over an algebraic extension of the external field.

This concerns the completed graph-94 six-cut, not the original isolated seven-cut residue or the complete four-loop form factor. The seventh cut was nonseparating and supplied no ordinary physical discontinuity cycle by itself. The result resolves a concrete candidate mechanism: the nontrivial elliptic fiber differential need not survive the physically organized pushforward. No all-loop MPL or antipodal theorem follows.

## Cycle and numerator

Use \(A=s_{12}\), \(B=s_{23}\), \(C=s_{13}\), and \(Q=q^2=A+B+C>0\). In the routing \(h=a+b\), \(y=c-p_1\), \(k=d+p_1-c\), retain the six positive-energy cuts

\[
h^2=(q-h)^2=0,\quad y^2=(p_2+p_3-y)^2=0,
\quad a^2=(c-a)^2=0,\qquad c=p_1+y.
\tag{1}
\]

The [cut-cycle calculation](graph94-pushforward-cycle.md) reconstructs their acyclic energy flow from the actual graph. The additional \(k^2\) cut is a self-loop in the contracted cut graph. It cannot be added to (1) as an ordinary separating Cutkosky cut. Restoring the uncut \(k\) box gives a causal completion; loop-tree duality requires the sum over its four single cuts with dual prescriptions, rather than the isolated \(k^2\) cut with an assumed phase-space contour.

The complete cut-state sum on (1) contains a minimal tree form factor, a five-point tree amplitude, a four-point tree amplitude, and a one-loop four-point amplitude. Its Grassmann degree forces all four blocks to be MHV. Thus the inner one-loop block is independently a massless box. The calculation below establishes the remaining pushforward for the graph-94 contribution; it does not replace the complete color-weighted tree sewing by that graph.

Restoring \(k^2\) could have restored numerator contact terms. The [six-cut numerator calculation](graph94-pushforward-numerator.md) recomputes all twelve actual master substitutions with \(k^2\) independent. No such term survives:

\[
N_{94}^{(6)}=BQ^2\left[(A-C)M+B\{A-(A+C)\eta\}\right],
\quad M=c^2,\quad \eta=\frac{2p_2\cdot y}{B}.
\tag{2}
\]

It is independent of \(a,h,k\). The uncut \(k\) box has four massless corners and channels \(B,-B\eta\). For \(0<\eta<1\), its Feynman branch has one positive and one negative channel. Its Laurent coefficients are MPLs with letters \(\eta,1-\eta\), powers of \(B\), and constant phases, as follows from its all-order Gauss-hypergeometric representation. The controlled all-order branch structure is described in [Haug–Wunder, arXiv:2211.14110v2](https://arxiv.org/html/2211.14110v2).

## Inner physical pushforward

For fixed \(c,h\), set \(s_h=(c-(q-h))^2\), \(t_h=(c-h)^2\), and \(\rho=M/Q\). Both invariants are negative inside the positive phase cycle, and \(s_h+t_h=M-Q\). The [inner box derivation](graph94-pushforward-box.md) evaluates the positive \(a,c-a\) phase exactly in \(D=4-2\epsilon\), retaining the uncut Feynman denominators. Its hypergeometric argument is determined by

\[
\xi=\frac{s_ht_h}{(M-s_h)(M-t_h)},\qquad
1-\xi=\frac{MQ}{(M-s_h)(M-t_h)}.
\]

The remaining \(h,q-h\) phase depends only on its polar coordinate \(x\in(0,1)\), with \(s_h=-(Q-M)x\), \(t_h=-(Q-M)(1-x)\). At each Laurent order its kernels have poles only at

\[
x=0,1,-\frac{\rho}{1-\rho},\frac1{1-\rho}.
\]

Boundary values and pole differences give an MPL function of \(\rho\), with conservative alphabet \(\rho,1-\rho,1+\rho\). The common regulator is retained. In the raw positive-delta phase-space convention, the explicit result through the finite bracket is

\[
J_{a,h}(M,Q;\epsilon)=
\frac{\pi^{2-2\epsilon}(Q-M)^{-2-2\epsilon}}{2\Gamma(1-2\epsilon)}
\left[\epsilon^{-2}-3\zeta_2-\log^2\rho+O(\epsilon)\right].
\tag{3}
\]

Closure of the higher coefficients follows from the exact hypergeometric expansion and four-puncture integration, not from this finite truncation. The separate note supplies the derivation and a subtracted numerical check. The remaining graph contribution is, up to common cut normalization and color,

\[
\int d\Phi_2(p_2+p_3;y,p_2+p_3-y)\,
\frac{N_{94}^{(6)}(M,\eta)}{M}
I_4^{0m}(B,-B\eta;\epsilon)J_{a,h}(M,Q;\epsilon).
\tag{4}
\]

All uncut denominators and the actual numerator remain present.

## Outer angular geometry

In the rest frame of \(p_2+p_3\), define

\[
\sigma=\frac{A+C}{Q}=1-v,\quad \lambda=\frac A{A+C},
\quad \chi=\frac M{A+C},\qquad 0<\sigma,\lambda,\chi<1.
\]

Let \(\phi\in(0,\pi)\) be the azimuth relative to the plane of \(p_1,p_2\). Since their angular separation has cosine \((C-A)/(A+C)\),

\[
\eta=\lambda+(1-2\lambda)\chi
-2\sqrt{\lambda(1-\lambda)\chi(1-\chi)}\cos\phi,
\qquad \rho=\sigma\chi.
\tag{5}
\]

In particular \(M\le A+C<Q\), so \(\rho=1\) lies outside the physical domain. Rationalize both angles by

\[
\alpha=\sqrt{\frac\lambda{1-\lambda}}=\sqrt{u/w},\quad
r=\sqrt{\frac\chi{1-\chi}},\quad z=\tan\frac\phi2.
\]

The positive cycle is \(r,z\in(0,\infty)\), and

\[
\begin{aligned}
\rho&=\frac{\sigma r^2}{1+r^2},\\
\eta&=\frac{(\alpha-r)^2+(\alpha+r)^2z^2}
{(1+\alpha^2)(1+r^2)(1+z^2)},\\
1-\eta&=\frac{(1+\alpha r)^2+(1-\alpha r)^2z^2}
{(1+\alpha^2)(1+r^2)(1+z^2)}.
\end{aligned}
\tag{6}
\]

Apart from Gamma constants and the overall invariant scale, the dimensional angular measure is proportional to

\[
r^{1-2\epsilon}(1+r^2)^{2\epsilon-2}
z^{-2\epsilon}(1+z^2)^{2\epsilon-1}\,dr\,dz.
\tag{7}
\]

Its expansion adds only logarithms of \(r,z,1+r^2,1+z^2\). No four-dimensional Gram restriction was used for the numerator: its six-cut identity was proved in scalar products before this dimensionally continued angular parametrization. The numerator simplifies to

\[
\frac{N_{94}^{(6)}}{BQ^2M}
=Q\frac{\alpha^2-1}{\alpha^2+1}
+\frac{2B\alpha}{(1+\alpha^2)r}\frac{1-z^2}{1+z^2}.
\tag{8}
\]

Thus its apparent \(1/M\) singularity is softened to \(1/r\); the \(r\,dr\) measure makes that endpoint locally integrable without a cancellation from other graphs.

## Alphabet certificate

For fixed \(r\), all letters and rational poles of the \(z\) integrand lie at

\[
0,\quad\pm i,\quad
\pm i\frac{\alpha-r}{\alpha+r},\quad
\pm i\frac{1+\alpha r}{1-\alpha r}.
\tag{9}
\]

Every pair difference and leading coefficient factors over

\[
\mathcal A_z=\{r,1+r^2,\alpha-r,\alpha+r,1-\alpha r,1+\alpha r\}.
\tag{10}
\]

[graph94-pushforward.py](graph94-pushforward.py) checks all 21 pair differences. The \(z=0,\infty\) input boundary values have the same factorization. The \(h\)-pushforward letters \(\rho,1\pm\rho\) add only

\[
1+(1-\sigma)r^2,\qquad1+(1+\sigma)r^2.
\tag{11}
\]

All factors in (10)–(11) are linear over the finite external extension

\[
\mathbb Q(u,v)\left(i,\sqrt{u/w},\sqrt v,\sqrt{2-v}\right),\qquad w=1-u-v.
\]

This gives a coefficientwise MPL construction of (4). At any finite Laurent order, express the rational pullbacks of the inner MPLs as hyperlogarithms in \(z\), integrate using (9), then integrate in \(r\) using (10)–(11). Shuffle products handle products; integration by parts handles higher rational poles. Boundary constants are MPL values at algebraic punctures and Gamma-expansion constants. This is a finite constructive closure argument, not an inference from rational coordinates alone. The alphabet is conservative; no minimal-alphabet or physical six-letter descent is claimed.

## Collinear endpoint

The remaining genuine collinear corner is

\[
r=\alpha,\quad z=0,\quad\eta=0,\quad y=p_2,\quad\rho=u.
\tag{12}
\]

It lies on the angular boundary. The potential \(\eta=1\) corner is \(r=1/\alpha,z=\infty\); the zero-mass box is regular there, although a conservative hyperlog representation can display a coalescing letter.

The cut is defined with a common dimensional regulator before extracting Laurent coefficients. For \(\operatorname{Re}\epsilon<0\) sufficiently close to zero, collinear phase singularities are softened and the ordinary box remains ultraviolet convergent. Endpoint subtraction or sector decomposition supplies meromorphic continuation. The corner factors in (6) split into linear complex factors; blowing up \((r-\alpha,z)=(0,0)\) retains rational moving punctures. It adds logarithms and Gamma constants, not an elliptic boundary period. Setting \(\epsilon=0\) and assigning a separate principal value at the corner would be a different operation.

An explicit four-dimensional angular identity illustrates the same geometry away from that corner:

\[
[\lambda+(1-2\lambda)\chi]^2
-4\lambda(1-\lambda)\chi(1-\chi)=(\chi-\lambda)^2.
\]

The normalized azimuth average of the leading rational numerator/box factor is consequently

\[
\left\langle\frac{N_{94}^{(6)}}{BQ^2M\eta}\right\rangle_\phi
=\begin{cases}
\dfrac{Q-2C}{\lambda-\chi},&\chi<\lambda,\\[6pt]
\dfrac{Q-2C}{\chi-\lambda}-\dfrac{2B}{\chi},&\chi>\lambda.
\end{cases}
\tag{13}
\]

The remaining pole is linear, with its absolute-value branch fixed by the positive angular cycle. Equation (13) does not replace the regulated integral at \(\chi=\lambda\).

## Source boundary and scope

At (12), the physical polar coordinate of the \(h\) phase realizes the reduced periodic-source coordinate and rational kernels. The [source bridge](graph94-source-bridge.md) records the map and measure. This is the collinear boundary of the restored one-loop box, so extracting a finite source density requires a common regulator and the appropriate fermionic and subtraction factors. It is not a harmless substitution into the integrated box.

The completed graph-94 six-cut has therefore been reduced to MPL pushforwards on its specified positive-energy cycle. The original elliptic seven-cut fiber still has its nontrivial abstract periods; those periods are not the cycle selected by this causal completion. Other discontinuities, graphs, and the uncut finite form factor remain outside the result. In particular, it proves neither all-loop MPL closure nor the amplitude/form-factor antipodal map.

```sh
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-numerator.py
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-box.py
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-cycle.py
uv run research/antipodal-amplitude-duality/work/graph94-pushforward.py
```

The new outer identities and complete finite alphabet are retained in [graph94-pushforward.json](graph94-pushforward.json). No finite coefficient of the full four-loop observable is reconstructed from this one cut.
