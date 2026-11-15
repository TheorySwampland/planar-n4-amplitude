# NMHV regional prefactor measure

Date: 2026-11-15. The exact projected rational prefactors and summed triangle traces give finite, generally nonzero NMHV measures in both the left soft region and the moving physical pole region. The coefficient symbols must be combined with these measures before deciding whether an endpoint contribution remains.

The convention is \(R_i=O_i\), \(\bar R_i=-B_i\), with the common Grassmann projection specified in [qbar-source.md](qbar-source.md). Every kernel below includes \(\epsilon^2\,d\tau/dT\). The two triangle traces are divided by \(r_2\) and \(r_1\), whose left limits are \(1-u\) and \(u+v\), and right limits are \(1-u\) and \(1-v\). Thus their nonzero leading constants suffice for the leading measures. No parity-root branch is independently reset. The third projected rational prefactor is identically zero at finite \(\epsilon\), both even and odd; this conclusion follows from the exact data rather than from a fixed-\(\tau\) limit. The exact odd identity also remains zero.

Write \(s=1-u\), \(w=1-u-v\), and let \(f_{+,i}\), \(g_i\), \(f_{s,i}\) denote respectively the even coefficients, the supplied independent odd coefficient combinations, and the triangle coefficients. In particular, \(g_1=f_{-,1}+f_{-,4}\), \(g_2=f_{-,2}-f_{-,4}\), \(g_3=f_{-,3}+f_{-,4}\), each multiplying \(R_i^-\).

## Negative left region

For \(\epsilon=-h\), \(\tau=hT\), \(h\to0^+\), set

\[
A=u+v+vT,\qquad D=1+sT.
\]

All nonzero measures start at order \(h^0\):

\[
K_1^+=K_1^-=-\frac{1+T}{DA},\qquad
K_2^+=K_2^-=K_{S_2}=k_T=-\frac1{wA},\qquad
K_4^+=K_{S_1}=-\frac1{wD}.
\]

Consequently the leading NMHV source is

\[
-\frac{1+T}{DA}(f_{+,1}+g_1)
-\frac1{wA}(f_{+,2}+g_2+f_{s,2})
-\frac1{wD}(f_{+,4}+f_{s,1}).
\]

The identity \(K_1^++K_4^+=K_2^+\) reduces this to two independent rational kernels. Every denominator is nonzero for positive \(T\) and interior simplex kinematics. This fact controls the rational part only; logarithmic coefficient growth still matters.

## Physical pole region

For \(\epsilon=h\), \(\tau=h(u+v)/v+h^2T\), the leading measures are

\[
K_1^+=K_2^+=K_1^-=K_2^-=K_{S_2}=k_T
=-\frac1{Tvw}+O(h),
\]

while

\[
K_4^+=K_{S_1}=-\frac{hv}{uw^2}+O(h^2).
\]

The unsuppressed regional source therefore contains

\[
-\frac1{Tvw}
\left(f_{+,1}+f_{+,2}+g_1+g_2+f_{s,2}\right).
\]

The coefficient functions in these formulas are their leading regional limits with regulator logarithms retained. Their fixed-longitudinal-parameter values cannot be substituted without a separate limiting calculation.

## Spurious pole region

For \(\epsilon=h\), \(\tau=h/s+h^2T\), the unsuppressed measures are

\[
K_1^+=K_1^-=-K_4^+=-K_{S_1}
=\frac{s}{w(s^2T-w)}+O(h).
\]

The remaining nonzero kernels, including the tree, start at \(hs/(uw^2)\). Hence the potential unsuppressed spurious contribution is proportional to

\[
\frac{s}{w(s^2T-w)}
\left(f_{+,1}+g_1-f_{+,4}-f_{s,1}\right).
\]

The tree cancellation alone does not remove this NMHV combination. The exact spurious pole sits at \(T=w/s^2+O(h)\) in this chart.

## Negative right region

For \(\epsilon=-h\), \(\tau=T/h\), the order-one measures are

\[
K_1^+=-K_1^-=\frac1{Tsv},\qquad
K_2^+=K_2^-=-K_{S_2}=-\frac1{Tvw},\qquad
K_4^+=-K_{S_1}=\frac1{Tsw}.
\]

Hence the leading source is

\[
\frac{f_{+,1}-g_1}{Tsv}
-\frac{f_{+,2}+g_2-f_{s,2}}{Tvw}
+\frac{f_{+,4}-f_{s,1}}{Tsw}.
\]

The prefactor calculation at \(\tau=T/h^2\) and \(\tau=T/h^3\) gives the identical order-one measures. These three charts all have a tree measure of order \(h\), which cannot be used to bound the individual NMHV contributions.

Two exact spurious prefactor denominators approach \(T=s/v\) and \(T=u/(1-v)\) in the \(\tau=T/h\) chart. Their generic leading residues cancel inside each kernel, leaving the simple expressions above. In the finer charts

\[
\tau=\frac{s}{hv}+T,\qquad
\tau=\frac{u}{h(1-v)}+T,
\]

every nonzero NMHV measure starts at order \(h\), and the tree starts at order \(h^2\). Their remaining local poles are at \(T=w/v+O(h)\) and \(T=vw/(1-v)^2+O(h)\), respectively. These are simple poles with order-\(h\) residues, so a further power-scale refinement about either pole retains this suppression when its longitudinal Jacobian is included. The full coefficients must still be at most logarithmically singular for this prefactor power counting to bound their contributions.

## Right root orientation

The five leading roots in the negative right chart, continued from the fixed-\(\tau\) convention, are

\[
(r_1,r_2,\Sigma_1,\Sigma_2,\mathrm{tr}_5)
=\left(1-v,s,w,hv\left(\frac1T-u-v\right),hvw\right)+o(1,h).
\]

Here the notation means order zero for the first three roots and order one for the last two, with each respective leading coefficient displayed. The \(\Sigma_2\) branch is seeded in the overlap \(T<1/(u+v)\) and analytically continued; its sign is not replaced by an absolute value. At \(\tau=T/h^2\), its leading value becomes \(-hv(u+v)\), while the other four leading values remain the same. The leading \(\Sigma_2\) collision at \(T=1/(u+v)\) lies strictly between the two right prefactor poles, and therefore carries no enhanced rational measure.

The nested first and second spurious charts give \(\Sigma_2=-huvw/s\) and \(\Sigma_2=hv(1+u)w/u\), respectively. These signs follow by substitution into the same analytic orientation.

[qbar-nmhv-right-alphabet.wl](qbar-nmhv-right-alphabet.wl) computes all 88 leading letters with the full exact kinematics and root series. Run its default chart and its `QBAR_NMHV_RIGHT_REGION=power2` chart in separate Wolfram processes; the local kernel wrapper does not forward trailing script arguments. The outputs [qbar-nmhv-right-alphabet.json](qbar-nmhv-right-alphabet.json) and [qbar-nmhv-right-power2-alphabet.json](qbar-nmhv-right-power2-alphabet.json) use the same `epsilon_power` and `leading_factor` schema as the left calculation, with `eps` denoting positive \(h\) and `tt` denoting \(T\).

Both right charts have 124 distinct logarithmic arguments. Their maximum leading valuations are 3 for \(\tau=T/h\) and 4 for \(\tau=T/h^2\), within the retained root order 4. The arguments are polynomial in bounded cross ratios and roots, so the omitted root terms cannot change these leading coefficients. The helper rejects a leading valuation above the retained root order, a zero or invalid leading factor, and symbols outside \(u,v,T\). Both runs pass these checks and export 88 letters.

## Reproduction

[qbar-nmhv-regional-prefactor.wl](qbar-nmhv-regional-prefactor.wl) loads the retained exact finite-regulator objects from [qbar-endpoint-exact.json](qbar-endpoint-exact.json), makes the regional substitution before taking the leading rational coefficient, and exports [qbar-nmhv-regional-prefactor.json](qbar-nmhv-regional-prefactor.json). The output also includes the generic positive left chart and each first nonzero power of \(h\), distinguishing a suppressed kernel from an identically zero kernel.

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-regional-prefactor.wl
```
