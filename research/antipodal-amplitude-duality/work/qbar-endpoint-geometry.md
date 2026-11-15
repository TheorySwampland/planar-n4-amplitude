# Endpoint geometry of the regulated insertion

The finite twistor path has two relevant left-endpoint features: the physical adjacent-channel zero is shifted to \(\tau_* = \epsilon(u+v)/v\), and an additional projected-prefactor pole lies near \(\epsilon/(1-u)\). The exact normalized tree measure remains of order one in these left regions. At the right endpoint, the tree combination is suppressed by one power of \(\epsilon\), although individual NMHV prefactors are not. These statements concern the exact rational insertion geometry; they do not establish uniform asymptotics of the source coefficient functions.

## Exact kinematics

Put \(w=1-u-v>0\), \(s=1-u\), and \(D=1-\epsilon+\epsilon^2\). The [finite-regulator path](qbar-collinear-kinematic-result.wl) gives

\[
u_1=\frac{u-\epsilon(u+v)}D,\quad
u_2=\frac{\tau v-\epsilon(u+v)}{1-\epsilon+\tau},\quad
u_3=\frac{\epsilon^2w}D,\quad
u_4=\frac{w}{1-\epsilon+\tau},
\]

\[
v_2=\frac{v+\epsilon^2}D,\quad v_3=w,\quad
v_4=\frac{1+\tau u}{1-\epsilon+\tau},\quad
v_1=1+u_1-u_3-v_4.
\]

Two useful exact distances from the soft boundaries are

\[
1-v_4=\frac{s\tau-\epsilon}{1-\epsilon+\tau},
\]

\[
1-v_1=\frac{s+\epsilon u}{1-\epsilon+\tau}
+\frac{\epsilon v+\epsilon^2(1-v)}D.
\]

Thus simply identifying \(u_2,u_3\) or \(u_3,u_4\) with a common small scale does not identify the scale of the full soft momentum.

## Moving left channel

The exact zero of \(u_2\) is

\[
\tau_* = \frac{\epsilon(u+v)}v.
\]

For \(\tau=\epsilon T\),

\[
u_2=\epsilon(vT-u-v)+O(\epsilon^2),\qquad
u_3=\epsilon^2w+O(\epsilon^3),
\qquad 1-v_4=\epsilon(sT-1)+O(\epsilon^2).
\]

The narrower region

\[
\tau=\tau_*+\epsilon^2T
\]

balances the adjacent channels: \(u_2=\epsilon^2vT+O(\epsilon^3)\) and \(u_3=\epsilon^2w+O(\epsilon^3)\). Nevertheless,

\[
1-v_4=\epsilon\frac{uw}{v}+O(\epsilon^2).
\]

It is therefore a directional soft/collinear region, not a generic soft momentum of order \(\epsilon^2\). With the matrix convention \(p_i=x_{i+1}-x_i\), where \(x_i\) is reconstructed from \(Z_{i-1},Z_i\), the actual leading soft momentum is

\[
p_3=\epsilon w
\begin{pmatrix}
(u+v)/v&-(u+v)/v\\1&-1
\end{pmatrix}+O(\epsilon^2).
\]

The surviving three-particle configuration \((p_1,p_2,p_4)\) has limiting ratios \((u,v,w)\). This identifies the lower observable approached by the kinematics; it does not fix the rate or uniformity of the remainder limit.

## Additional prefactor pole

The four-bracket \(\langle2,3,4,0\rangle\) is

\[
-\epsilon\left[\epsilon-s\tau+\epsilon w\tau
+\epsilon^2(u+v)\tau-\epsilon v\tau^2\right].
\]

Its positive root has the expansion

\[
\tau_s=\frac\epsilon s+\frac{\epsilon^2w}{s^2}+O(\epsilon^3),
\qquad \tau_s<\tau_*.
\]

The other root is \(-s/(\epsilon v)+O(1)\). This factor occurs in individual projected prefactors and cancels from their exact tree sum. The positive root is described here only as an additional moving prefactor pole. It is distinct from the supplement's \(\langle3,4,1^+,3^+\rangle\), which evaluates to \(-\epsilon(s+\epsilon u)\) on this path. No claim that these two poles are the same is needed.

For small positive real \(\epsilon\), both moving positive roots lie on the naive positive \(\tau\) contour. Their treatment therefore depends on the analytic contour/prescription of the regulated equation. Expanding first on a fixed real interval removes this information.

## Right endpoint

At \(\tau=T/\epsilon\), \(u_4=\epsilon w/T+O(\epsilon^2)\), while \(u_3=\epsilon^2w+O(\epsilon^3)\). At \(\tau=T/\epsilon^2\), the adjacent invariants balance:

\[
u_4=\epsilon^2w/T+O(\epsilon^4),\qquad
u_3=\epsilon^2w+O(\epsilon^3).
\]

The full soft momentum is still of order \(\epsilon\), because

\[
1-v_1=\epsilon v+O(\epsilon^2),\qquad
p_4=\epsilon\begin{pmatrix}0&-w\\0&v\end{pmatrix}+O(\epsilon^2).
\]

The limiting hard configuration \((p_1,p_2,p_3)\) again has ratios \((u,v,w)\). Both endpoints thus approach the same lower three-point kinematics through nonuniform directional paths.

## Exact tree measure

Define

\[
H_T(\epsilon,\tau)=\frac{\epsilon^2}{2}\sum_{i=1}^4(O_i-B_i),
\]

using the projected ordinary and boundary five-brackets and the convention of [qbar-source.md](qbar-source.md). The \(\epsilon^2\) strips the generic transverse pole before multiplying by \(d\tau\). Computing the sum before any endpoint expansion gives:

| Region | Leading \(H_T\,d\tau\) |
| --- | --- |
| \(\tau=\epsilon T\) | \(dT/[w(u+v-vT)]\) |
| \(\tau=\tau_*+\epsilon^2T\) | \(-dT/(vwT)\) |
| \(\tau=T/\epsilon\) | \(\epsilon[T(uv+u+v^2)-(u^2+uv+v)]dT/(T^2uvw)\) |
| \(\tau=T/\epsilon^2\) | \(\epsilon(uv+u+v^2)dT/(Tuvw)\) |

The right-endpoint suppression belongs to the tree combination, not its individual terms. For example, all five relevant NMHV prefactor measures are generically of order one at \(\tau=T/\epsilon\) and \(T/\epsilon^2\). In the JSON, `triangle1_trace` and `triangle2_trace` are traces before the inverse root. To obtain their physical kernels, divide by the limiting roots: \(s\) for triangle 1; \(u+v\) on the left and \(1-v\) on the right for triangle 2. These roots are nonzero in the open simplex and do not change the power counting.

Consequently, if \(R_4^{(2)}-R_3^{(2)}\) is bounded by a polynomial in \(\log\epsilon\) on a compact scaled right-endpoint interval, that interval's nonlinear BDS contribution is \(O(\epsilon\log^k\epsilon)\) and vanishes. This conditional estimate does not control overlap limits \(T\to0,\infty\), nor prove the needed bound uniformly. On the left there is no analogous tree-measure suppression; one needs the actual coefficient asymptotics and contour prescription there. Geometry alone supplies no power bound for the remainder difference.

## Newton balance and reproduction

The lower Newton envelopes of the exact rational kinematics and projected prefactors examined here have transition exponents \(a=-1,0,1\) for \(\tau=\epsilon^aT\). The \(a=-2\) right region and shifted \(\epsilon^2\) left region arise from balancing adjacent invariants, not as new vertices of those prefactor envelopes. This is not a completeness claim for asymptotic regions of the full MPL source alphabet.

```sh
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-endpoint-geometry.wl
uv run --with sympy==1.14.0 python research/antipodal-amplitude-duality/work/qbar-endpoint-geometry.py
```

The first script exports exact finite-regulator expressions to [qbar-endpoint-exact.json](qbar-endpoint-exact.json). The second computes leading powers and coefficients, momentum components, and Newton balances in [qbar-endpoint-geometry.json](qbar-endpoint-geometry.json). The calculations do not use an assumed all-loop amplitude/form-factor identity.
