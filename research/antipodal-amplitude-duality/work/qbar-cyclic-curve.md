# Cyclic chart of the source curve

The three cyclic source integrals can be placed on adjacent intervals of one longitudinal projective line. The exact chart transformation has order six on the rational conic and order three on its \(\tau\) coordinate; its third power is the conic's algebraic-sheet exchange. This supplies a common coordinate for comparing cyclic source functions and their discontinuities. It is a kinematic identity, not a proved symmetry of the physical coefficient functions.

## Exact transformation

Use the conic parameter of [collinear-root.md](collinear-root.md),

\[
\tau(u,v,w;x)=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)},
\qquad u+v+w=1.
\]

Along with \((u,v,w)\mapsto(v,w,u)\), transform

\[
C(x)=\frac{v(x+u)}{w-vx}.
\tag{1}
\]

The second and third iterates, including the parameter cycle each time, are

\[
C^2(x)=\frac{vw(x+1)}{uw-vx},\qquad
C^3(x)=-\frac{uw}{vx}.
\tag{2}
\]

The last expression is the Galois involution of the conic over \(\tau\), so \(C^6=1\). Direct substitution gives

\[
\tau'=-\frac{1+\tau}{\tau},\qquad
\tau''=-\frac1{1+\tau},\qquad \tau'''=\tau.
\tag{3}
\]

Thus the cyclic action on \(\tau\) is the usual order-three anharmonic transformation permuting \(0,-1,\infty\). The conic lift also permutes the six linear punctures

\[
\infty,0,-1,-u,uw/v,w/v.
\]

With this displayed ordering, the image indices in the cyclic chart are \((2,4,3,1,5,0)\), using zero-based indices. This claim concerns the linear punctures; covariance of the full finite-source alphabet and coefficients is a separate question.

## Common contour coordinate

Each physical edge uses its own positive longitudinal interval. Pulling the three edge intervals back to the first chart gives

| Edge chart | Own positive \(\tau_i\) interval | First-chart \(\tau\) interval | First-chart \(x\) interval |
| --- | --- | --- | --- |
| \((u,v,w)\) | \((0,\infty)\) | \((0,\infty)\) | \((uw/v,w/v)\) |
| \((v,w,u)\) | \((0,\infty)\) | \((-1,0)\) | \((0,uw/v)\) |
| \((w,u,v)\) | \((0,\infty)\) | \((-\infty,-1)\) | \((-u,0)\) |

The maps preserve the orientation on these intervals. In \(\tau\), their Jacobians are \(1/\tau^2\) and \(1/(1+\tau)^2\); in \(x\),

\[
C'(x)=\frac{v(1-u)(1-v)}{(w-vx)^2}>0,
\qquad
(C^2)'(x)=\frac{vw(1-u)(1-w)}{(uw-vx)^2}>0.
\]

Let \(\mathcal K(u,v,w;\tau)\,d\tau\) be a stripped source integrand, with its coefficients and regulator convention fixed. The cyclic scalar edge integrals can therefore be written

\[
K_0=\int_0^\infty\mathcal K(u,v,w;t)\,dt,
\]

\[
K_1=\int_{-1}^0\frac{dt}{t^2}
\mathcal K\!\left(v,w,u;-\frac{1+t}{t}\right),
\]

\[
K_2=\int_{-\infty}^{-1}\frac{dt}{(1+t)^2}
\mathcal K\!\left(w,u,v;-\frac1{1+t}\right).
\tag{4}
\]

Their external one-forms are the distinct forms in [three-loop-projection.md](three-loop-projection.md), namely \(vwK_0d\log(v/w)\) and its cyclic images. Equation (4) does not equate its three integrands or omit these external factors.

The strict conic transformation alone does not specify a finite-transverse-regulator change of variables. At the already computed loop order, a finite nonzero kinematic rescaling of \(\epsilon\) changes the bulk constant coefficient only by logarithms multiplying the two integrated regulator-logarithm sectors. Their maximal symbols vanish by [qbar-single-log-complete.md](qbar-single-log-complete.md), so such a rescaling cannot alter the finite bulk maximal symbol. Endpoint matching still has to use the physical prescription.

## Use and limitation

The common chart makes it possible to formulate coefficient matching as a relation among three analytic pieces on adjacent intervals, rather than comparing three unrelated integration variables. It also exposes why the scalar target determines only their cyclically summed differential, with the common-edge gauge freedom already recorded in the projection note.

A coordinate transformation does not prove that the pieces are analytic continuations of one function. That assertion would require a dynamical relation between the independently defined source coefficients and their branch choices. In fact, an ordinary closed contour of a weight-four MPL logarithmic form has monodromy factors \(2\pi i\) and vanishing maximal length-five symbol. Merely declaring (4) to be one such closed contour would not reproduce the known nonzero scalar differential. A useful discontinuity derivation must specify the normalized cut and the matching data, rather than replacing them with the projective geometry.

The next structural test is whether the finite coefficient normal forms transform under (1) into the cut-source relation required by [differential-route.md](differential-route.md). No such identity is claimed here.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-cyclic-curve.py
```

The exact calculation verifies (1)–(3), the endpoint maps, and both Jacobians. Its data are stored in [qbar-cyclic-curve.json](qbar-cyclic-curve.json).
