# Six-dimensional scalar graph for the physical odd ladder

This is a complementary candidate representation discovered while the parent independently derived the physical odd-ladder recursion from arXiv:2012.13094. The scalar graph is manifestly CM, but its identification with the physical odd ladder is not proved by this note alone. The exact dlog proof in [the main route note](../physical-ladder.md) establishes complete monotonicity of the physical odd ladder by a different representation; it does not by itself identify this scalar graph with that ladder.

## Candidate graph

Let J2 be the D=6 scalar double pentagon with left external attachments {1,2,3,4}, right attachments {1,4,5,6}, all external propagators of power one, and the bridge propagator of power two. Normalize it by (x14²)² x25² x36². Each internal vertex has total propagator weight six, so the graph is dual conformal. The one-loop member is exactly Φ6.

In the conformal gauge x46²=u, x24²=v, x26²=w, all other nonzero external distances equal to one, the graph has a positive Feynman parameter representation with denominator affine in u,v,w. Thus J2 is CM on the entire positive octant.

For completeness, use left parameters a1,a2,a3,a4, right parameters b1,b4,b5,b6, and bridge parameter c (with measure c dc). Set

\[
A=\sum a_i,\quad B=\sum b_i,
\quad U=AB+c(A+B),
\]

\[
F_L=a_1a_3+a_1a_4+v a_2a_4,
\quad F_R=b_1b_4+b_1b_5+u b_4b_6,
\]

\[
F_\times=a_1(b_4+b_5)+a_2(vb_4+b_5+wb_6)
+a_3(b_1+b_5+b_6)+a_4(b_1+ub_6),
\]

\[
F=BF_L+AF_R+c(F_L+F_R+F_\times).
\]

The projective integrand is 6cU/F⁴. Integrating c explicitly yields

\[
\frac{AB}{P^2Q^2}+\frac{2(A+B)}{PQ^3},
\qquad P=BF_L+AF_R,\quad Q=F_L+F_R+F_\times.
\]

## Star-triangle reduction

Combine the adjacent massless external propagator pairs (1,2) and (3,4) on the left loop. Both acquire power two. Together with the bridge of power two, the D=6 uniqueness relation integrates that loop to a product of three inverse distances. Repeating the standard Wilson-loop representation for the remaining six-dimensional scalar hexagon gives a positive five-parameter cube integral.

After ordering the two edge positions and integrating two parameters, the result is

\[
J_2(u,v,w)=\int_0^1\!ds\,dt\,dr\,
\frac{W_v(s,t)}{(1-s+stv)(1-r+rsw)(1-t+tru)},
\]

where

\[
W_v(s,t)=\int_s^1\frac{da}{a}\int_0^t
\frac{db}{(1-b)(1-a+abv)}.
\]

In particular,

\[
\partial_s\partial_tW_v=-\frac1{s(1-t)(1-s+stv)},
\quad W_v(1,t)=W_v(s,0)=0.
\]

Every denominator is affine with nonnegative coefficients in its indicated cross ratio; the parameter domains do not depend on kinematics. This is a second direct proof of complete monotonicity of J2.

For numerical convenience, with z=sv/(1-s+sv),

\[
W_v(s,t)=\log z\log(1-t)+\zeta_2-\operatorname{Li}_2(1-t)
-\operatorname{Li}_2(z)+\operatorname{Li}_2(z(1-t)).
\]

## Evidence and remaining identity

The source-defined physical kernel H_O=−O^(2)/√Δ has H_O(1,1,1)=6ζ4≈6.49394 and H_O(.1,.1,.1)=116.72277128778554 from the already available full-function basis data.

An exploratory scrambled-Sobol evaluation of the reduced scalar graph, four seeds of 2²⁰ points each, gave approximately 6.498,6.540,6.545,6.504 at (1,1,1), and 116.960,116.740,117.696,116.546 at (.1,.1,.1). Endpoint singularities leave sizeable stochastic uncertainty. These values are consistent with the proposed identification, but they do not establish it. The code is [scalar-graph-reduced.py](scalar-graph-reduced.py); the less efficient original parameter diagnostic is [scalar-graph.py](scalar-graph.py).

An exact route to identify J2 is to prove

\[
\partial_w\mathcal D J_2=-\Phi_6,
\]

and the appropriate boundary condition, where D is the scalar odd-ladder operator in the existing characteristic note. The simple mixed derivative of W above appears suited to that integration-by-parts proof. Alternatively, identify this star-triangle iteration with the parent’s correctly normalized physical dlog recursion.

## General scalar chain

For L internal vertices, put power two on every internal bridge, attach each interior vertex to external points 1 and 4 with power one, and use the same four external attachments at each terminal vertex. Normalize by (x14²)^L x25² x36². Every vertex is again unique in D=6, and the positive affine-parameter argument proves CM for this scalar family.

Its ordered Wilson-loop representation iterates the positive operator

\[
W_{n+1}(s,t)=\int_s^1\frac{da}{a}\int_0^t
\frac{W_n(a,b)\,db}{(1-b)(1-a+abv)},\qquad W_0=1,
\]

inside the same scalar hexagon cube kernel. Identification with every physical odd ladder would require the common graph-building relation; it should not be inferred merely from the one-loop equality.
