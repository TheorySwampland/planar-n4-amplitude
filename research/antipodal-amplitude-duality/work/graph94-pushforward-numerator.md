# Graph-94 six-cut box numerator

Recomputing graph 94 with only six propagators cut gives exactly the previously obtained seven-cut numerator. The released propagator \(k^2=(d+p_1-c)^2\) produces no surviving contact term. More strongly, the six-cut numerator is independent of every scalar product involving the box loop momentum \(d\):

\[
\boxed{N_{94}^{(6)}=N_{94}^{(7)}
=s_{23}(q^2)^2\big[(s_{12}-s_{13})c^2-2(s_{12}+s_{13})c\cdot p_2+s_{12}q^2\big].}
\tag{1}
\]

This justifies treating the uncut \(d\) subintegration as a scalar massless box times the numerator (1), on the six-cut. It does not justify an arbitrary exchange of integration contours or establish the function class of the full four-loop observable.

## Independent recomputation

[graph94-pushforward-numerator.py](graph94-pushforward-numerator.py) parses the actual twelve signed master substitutions from the physical graph-94 integrand and evaluates them anew. It does not obtain the six-cut result by extending the seven-cut polynomial off its cut. The latter is loaded only after the new polynomial has been computed, to perform the exact comparison. All source hashes and sparse coefficient data are retained in [graph94-pushforward-numerator.json](graph94-pushforward-numerator.json).

The retained cut indices are \(1,3,7,8,12,13\), namely

\[
a^2=(a-c)^2=(c-q)^2=(c-p_1)^2=(a+b)^2=(q-a-b)^2=0.
\tag{2}
\]

The four box propagators \(6,9,10,11\) stay uncut:

\[
(d+p_1-c)^2=k^2,\qquad d^2,\qquad(d-p_2-p_3)^2,\qquad(d-p_2)^2.
\tag{3}
\]

In the dimension-independent scalar-product ring, \(k^2\) is an independent variable. In particular,

\[
c\cdot d=\frac{d^2+2d\cdot p_1-k^2}{2},
\]

which does not impose the released cut. The remaining six relations are imposed exactly, without four-dimensional Gram constraints. The twelve transformed master polynomials cancel to the 27-monomial expression (1). The final comparison is zero coefficient by coefficient, and derivatives with respect to

\[
d\cdot p_1,\ d\cdot p_2,\ d\cdot p_3,\ d^2,\ a\cdot d,\ b\cdot d,\ k^2
\]

all vanish. The numerator's independence of the box momentum is therefore established on the six-cut. It is not asserted away from those six constraints: some source master terms depend on \(d\), and their cancellation is part of the computation.

## Massless box channel

In the ordering of denominators \(d^2,(d-p_2)^2,(d-p_2-p_3)^2,(d+p_1-c)^2\), the corner momenta are

\[
p_2,\quad p_3,\quad c-q,\quad p_1-c.
\]

All four are null by (2) and the external on-shell conditions. The two box channels are

\[
S=(p_2+p_3)^2=s_{23},\qquad
T=(c-p_1-p_2)^2=s_{12}-2c\cdot p_2.
\tag{4}
\]

The exact numerator can equivalently be written

\[
N_{94}^{(6)}=s_{23}(q^2)^2
\big[(s_{12}+s_{13})T+(s_{12}-s_{13})c^2+s_{12}s_{23}\big].
\tag{5}
\]

The script verifies the four corner squares, both channel identities, and (5). This provides the physical numerator needed for a causal box integration, including the terms which would be lost by substituting a scalar numerator or by assuming that a seven-cut expression held off the released cut.

The fixed-spectator elliptic curve of the [seven-cut calculation](four-loop-graph94-elliptic.md) and the causal completion of this uncut box are different operations. Their relation must be assessed using the actual integration cycle and the remaining loop variables; an elliptic fiber at fixed spectator momentum does not by itself establish an elliptic term in the final observable.

```sh
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-numerator.py
```
