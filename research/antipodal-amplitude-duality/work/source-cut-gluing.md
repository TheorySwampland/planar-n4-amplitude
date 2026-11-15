# Source-to-cut gluing obstruction

A direct auxiliary-leg unfolding of the periodic collinear source does not produce the antipodal hexagon along the physical positive longitudinal contour. This is a kinematic obstruction to a specific integrand mechanism, not to the duality. It leaves complex contour transport, singular auxiliary limits, and dual-period transformations available. A separate helicity and loop-count constraint explains why an ordinary unitarity cut cannot be identified with the unprojected NMHV source without an additional operation.

These observations narrow the integrand-lift problem beyond the abstract coefficient criterion in [differential-route.md](differential-route.md). The [full three-loop bulk equality](qbar-full-integration.md) does not require the naive gluing mechanism rejected here.

## Auxiliary momentum test

Let the three-point form-factor momenta be $P_1,P_2,P$, with

$$
P_1^2=P_2^2=P^2=0,\qquad q=P_1+P_2+P,\qquad u=\frac{(P_1+P_2)^2}{q^2}.
$$

The fixed-longitudinal collinear source has four physical momenta

$$
(P_1,P_2,zP,(1-z)P),\qquad z=\frac{\tau}{1+\tau}\in(0,1).
$$

Representing the operator momentum by two auxiliary null momenta $A+B=-q$ is a standard ingredient of form-factor on-shell constructions. The precise Grassmannian gluing includes an additional rational factor; it is not a plain identification with an amplitude. See [Frassek et al., arXiv:1506.08192v2, §3.2](https://arxiv.org/html/1506.08192v2#S3.SS2).

Suppose first that the two auxiliary legs occupy a gap outside the collinear pair. Then the pair remains adjacent in the six-point ordering. Its two-particle invariant vanishes, so at least one hexagon cross ratio is zero if the other auxiliary invariants remain finite and generic. This is the ordinary amplitude collinear boundary, whereas every component of $\phi(u,v,w)$ is strictly positive in the interior of the simplex.

The only generic placement that avoids this immediate collapse inserts the auxiliary pair between the two collinear pieces. Up to cyclic order and reversal, the hexagon is

$$
(k_1,k_2,k_3,k_4,k_5,k_6)
=(P_1,P_2,zP,A,B,(1-z)P).
$$

One of its conformal cross ratios is independent of how $q$ is split:

$$
U=\frac{s_{12}s_{45}}{s_{123}s_{345}}
=\frac{u}{[u+z(1-u)][1-z(1-u)]}
=\frac{u}{u+(1-u)^2z(1-z)}.
\tag{1}
$$

Indeed, $s_{12}=uq^2$, $s_{45}=q^2$, $s_{123}=q^2[u+z(1-u)]$, and $s_{345}=q^2[1-z(1-u)]$. These follow from momentum conservation and nullness alone, without a real-momentum or metric-signature assumption.

For $0<u<1$ and real $0<z<1$, equation (1) obeys

$$
\frac{4u}{(1+u)^2}\le U<1.
\tag{2}
$$

At the symmetric form-factor point $u=v=w=1/3$, this gives $U\ge3/4$. The antipodal map instead gives

$$
\phi(1/3,1/3,1/3)=(1/4,1/4,1/4).
$$

No relabelling of the hexagon cross ratios removes this disagreement. Equation (1) can equal $1/4$ at this point only for

$$
z=\frac12\pm i\sqrt2,
$$

which lies off the physical longitudinal contour. The strict inequality between the target and the lower bound persists in an open neighborhood of the symmetric point. Thus a finite generic auxiliary-leg unfolding cannot identify the positive periodic source curve with an ordinary cut configuration of the target hexagon merely by choosing the two auxiliary null momenta.

This conclusion assumes the four source momenta are retained, the two auxiliary legs remain adjacent, and the amplitude ordering inherits the physical cyclic order. It does not cover a singular auxiliary scaling with compensating vanishing denominators, a nonlocal change of variables involving loop momenta, or a map that acts on dual forms rather than on these momenta.

## Helicity and loop test

The four-point NMHV source is naturally associated with a $G(3,6)$ amplitude on-shell cell, not a six-point MHV cell. The explicit tree construction uses the six-point NMHV cyclic-minor denominator multiplied by

$$
R(Y)=\frac{Y}{1-Y},\qquad
Y=\frac{(345)(612)}{(346)(512)},
\tag{3}
$$

and a sum of suitable top-cell contours. This is the concrete input of [Frassek et al., equations (66)–(68)](https://arxiv.org/html/1506.08192v2#S3.SS2); it is not an established formula for all-loop finite ratios.

There is also a simple counting test for an ordinary two-component unitarity cut of an $L$-loop MHV amplitude. If $r$ on-shell lines are sewn, the supersymmetric state sum has Grassmann degree

$$
(8+4k_{\rm L})+(8+4k_{\rm R})-4r=8,
$$

and sewing two connected components with $r$ lines adds $r-1$ loops. Therefore

$$
k_{\rm L}+k_{\rm R}=r-2,
\qquad
L_{\rm L}+L_{\rm R}=L-r+1.
\tag{4}
$$

For a physical two-particle channel with at least two external legs on each side, a two-particle cut has only MHV factors and $L-1$ loops in total. A three-particle cut first admits an NMHV factor, but its factors have only $L-2$ loops in total. Consequently the $(L-1)$-loop NMHV block appearing in the periodic source cannot simply be relabelled as one of these ordinary cut blocks before applying an extra helicity-changing or localization operation.

The periodic Grassmann projection does supply a nontrivial operation: three inserted fermionic integrations, followed by extracting the remaining external fermion, remove the four extra Grassmann degrees. The counting argument does not exclude a relation after that operation. It requires a proposed mechanism to explain how this anomaly projection is represented on the amplitude cut, and how its bosonic localization and lower-loop subtraction terms work. Declaring the two on-shell blocks equal omits precisely this step.

## Local orientation datum

The gluing factor has the exact identity

$$
R(Y)+R(Y^{-1})=-1.
\tag{5}
$$

Exchanging the two auxiliary columns sends $Y$ to $Y^{-1}$. This makes the $Y=1$ gluing divisor a concrete place to seek an orientation-sensitive cut transformation. However, the cyclic-minor denominator and the integration form also transform under that exchange. Equation (5) by itself is neither a relation between full form factors and amplitudes nor a word-reversal operation. Any candidate based on it must carry the full measure, the Grassmann projection, and the relevant contours.

The most targeted next integrand test is therefore to construct the cut-side image of the periodic anomaly projection, including the gluing divisor, before comparing integrated coefficients. The kinematic test (1) rules out obtaining that image from a finite auxiliary split on the same positive contour. A complex continuation would need to specify all crossed divisors and their residues; a dual-form construction would instead need the physical pairing and scalar-vector exchange discussed in [connection-route.md](connection-route.md). Neither has been constructed here.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/source-cut-gluing.py
```

The script checks equation (1), the minimum in (2), the symmetric complex roots, and equation (5), and stores the exact witness in [source-cut-gluing.json](source-cut-gluing.json). Equation (4) follows from the displayed degree and graph-counting argument. No already completed bulk integration or published loop result is rechecked.
