# Collinear source setup

Status: 2026-11-15. Independent two-loop inputs have been imported and all five surviving coefficient symbols combined with their projected kernels; see [qbar-source-assembly.md](qbar-source-assembly.md). Their regulator logarithms cancel only after integration. The [full finite bulk calculation](qbar-full-integration.md) now matches the independent three-loop remainder differential exactly, and the [uniform endpoint estimate](qbar-nmhv-uniform.md) supplies provisional common-cutoff control under its stated finite-order assumptions. This source test does not establish the all-loop periodic equation or antipodal duality.

## Data

The [two-loop NMHV ratio symbol](https://arxiv.org/abs/2605.28955v2) is supplied as five sparse rank-four tensors in the order \(f_+,f_{\mathrm{odd},1},f_{\mathrm{odd},2},f_{\mathrm{odd},3},f_s\). The independent odd combinations eliminate the fourth odd prefactor. The [MHV remainder](https://arxiv.org/abs/2411.01571v3) supplies the other four-point input to the BDS conversion. These results were not derived from the periodic equation being investigated here.

The retained files, sizes, and hashes are listed in [source/manifest.json](source/manifest.json). Running

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-source-inspect.wl
```

imports both two-loop NMHV tensors and the MHV alphabet. The ratio's component nonzero counts are \(9794,8346,7034,8374,3516\). Each tensor has dimensions \(88^4\); it is kept sparse. Its data index \(i\) maps to the original \(a\)-alphabet index by deleting \(43,44,73,76,87\) from \(1,\ldots,93\). Actual nonzero tensor entries use 78 letters, additionally omitting \(a_{27},\ldots,a_{34},a_{55},a_{56}\). These facts were extracted from the files and recorded in [qbar-source-data.json](qbar-source-data.json).

## Regulated kinematic path

Set \(w=1-u-v\), \(s=1-u=v+w\). Use periodic twistors

\[
Z_1=(1,0,0,0),\quad Z_2=(0,1,0,0),\quad
Z_3=(1,1,u+v,v),\quad
Z_4=Z_3-\epsilon Z_2+\epsilon\tau PZ_1+\epsilon^2PZ_2,
\]

where \(P(\lambda,\mu)=(\lambda,\mu+\lambda)\), and the inserted four-point period is \(Z_{i+4}=PZ_i\). The exact invariants are obtained from four-brackets in [qbar-collinear-kinematic.wl](qbar-collinear-kinematic.wl), with results in [qbar-collinear-kinematic-result.wl](qbar-collinear-kinematic-result.wl). In particular,

\[
u_3=\frac{\epsilon^2w}{1-\epsilon+\epsilon^2},
\qquad
\mathrm{tr}_5^2=
\frac{\epsilon^2w^2(u-\tau v)^2}
{(1-\epsilon+\epsilon^2)^2(1-\epsilon+\tau)^2}.
\]

The strict limit is \(z=\tau/(1+\tau)\),

\[
(u_1,u_2,u_3,u_4)=(u,zv,0,(1-z)w),\quad
(v_1,v_2,v_3,v_4)=(u+sz,v,w,1-sz).
\]

The exact path is retained before any expansion: setting \(u_3=0\) and \(\mathrm{tr}_5=0\) directly would lose regulator powers and several finite letter limits.

## Rational prefactor calculation

Take \(\chi_1=\chi_2=0\), \(\chi_3=\alpha\), and keep \(\chi_4=\beta\) independent during the three fermionic integrations. For a five-bracket with Grassmann numerator \(\prod_A(A\alpha^A+B\beta^A)\), the projected coefficient is \(B^3(A+B)\) after setting the remaining \(\beta^1=\alpha^1\). Multiplying by \(\epsilon^2\) extracts the transverse residue after stripping the common dotted insertion vector.

[qbar-collinear-prefactor.wl](qbar-collinear-prefactor.wl) applies this construction to the ordinary five-bracket \(O_i\) and the rationally dressed boundary five-bracket \(B_i\). A convention issue appears: with the common cyclic ordering used by the script, the NMHV supplement's displayed \(+B_i\) boundary representative does not satisfy its stated odd-prefactor identity. Pairing the physical boundary representative with \(-B_i\) restores

\[
(O_1+B_1)-(O_2+B_2)+(O_3+B_3)-(O_4+B_4)=0
\]

at the projected level. It also gives exactly the periodic paper's bare tree kernel. This is a sign mismatch under a common bracket ordering; it has not been established to be a typo rather than a differing convention. The supplied multi-loop coefficient functions must be paired with this convention explicitly before a physical source comparison is claimed.

With \(R_i=O_i\) and \(\bar R_i=-B_i\), the computed even and odd projected kernels are

\[
K_i^+=\left(
\frac{\tau-u}{\tau s v(\tau+u)},\
-\frac1{\tau vw},\
0,\
\frac{\tau u-1}{\tau s w(1+\tau u)}
\right),
\]

\[
K_i^-=\left(-\frac1{\tau sv},-\frac1{\tau vw},0,\frac1{\tau sw}\right).
\]

The tree combination is

\[
\frac12\sum_iK_i^+=
-\frac1{vw\tau}+\frac1{vs(\tau+u)}+\frac1{ws(\tau+u^{-1})}=k_T(\tau).
\]

Its endpoint residues are \(\lim_{\tau\to0}\tau k_T=-1/(vw)\) and \(\lim_{\tau\to\infty}\tau k_T=0\). The rational part of the three-loop source is therefore explicitly reduced to

\[
K_1^+f_{+,1}^{(2)}+K_2^+f_{+,2}^{(2)}+K_4^+f_{+,4}^{(2)}
+K_1^-f_{\mathrm{odd},1}^{(2)}+K_2^-f_{\mathrm{odd},2}^{(2)}
+k_T(R_4^{(2)}-R_3^{(2)}),
\]

evaluated along the regulated path. The two algebraic-leading-singularity terms, subsequently calculated in [qbar-triangle.md](qbar-triangle.md), are added in the complete fixed-parameter assembly. For example, the rational part's coefficient of \(d\tau/\tau\) at infinity is

\[
\frac{f_{+,1}^{(2)}-f_{\mathrm{odd},1}^{(2)}}{sv}
-\frac{f_{+,2}^{(2)}+f_{\mathrm{odd},2}^{(2)}}{vw}
+\frac{f_{+,4}^{(2)}}{sw},
\]

interpreted coefficient by coefficient in the endpoint logarithmic expansion. The complete regulated source must cancel any nonintegrable endpoint terms after adding triangle and subtraction contributions.

Although \(R_4-R_3\) tends to zero pointwise at fixed \(0<\tau<\infty\) in an ordinary collinear limit, this does not justify dropping its term before the regulated integral: uniform endpoint control has not been shown. This is particularly relevant because the periodic equation places the transverse residue outside the longitudinal integral.

## Normal-cone alphabet

[qbar-collinear-alphabet.wl](qbar-collinear-alphabet.wl) computes all 88 letters in the form

\[
a_i=\epsilon^{p_i}c_i(u,v,\tau,r)+o(\epsilon^{p_i}),
\qquad r=(1+\tau)\sqrt{\lambda(zv,(1-z)w,1)}.
\]

The selected roots have positive limits \(\sqrt{\Delta_{1b}}=s\), \(\sqrt{\Delta_{2a}}=zw\), and \(\sqrt{\Delta_{2b}}=(1-z)v\). The oriented parity root is \(\mathrm{tr}_5=\epsilon w(u-\tau v)/[(1-\epsilon+\epsilon^2)(1-\epsilon+\tau)]\), initially matching the positive root for \(\epsilon>0\), \(\tau<u/v\), then continued analytically.

The only nonzero regulator exponents are

\[
a_3\sim\epsilon^2w,\qquad
a_{57}\sim\epsilon^{-2}\frac{s^2}{w},\qquad
a_{65}\sim\epsilon^2\frac{(\tau+u)(v-1)}{\tau},\qquad
a_{72}\sim-\epsilon^2\frac{(1+\tau u)w(u+v)}{v}.
\]

The complete list is [qbar-collinear-alphabet.json](qbar-collinear-alphabet.json). A bounded numerical check of all 88 letters against the unexpanded definitions at \((u,v,\tau)=(1/5,1/3,1/4)\) gives maximum relative errors \(8.6660\times10^{-4}\) and \(8.6666\times10^{-5}\) at \(\epsilon=10^{-4}\) and \(10^{-5}\), respectively, consistent with the retained leading approximation. The check is reproducible with [qbar-collinear-alphabet-check.wl](qbar-collinear-alphabet-check.wl).

The subsequent conic rationalization and integer letter matrix are recorded separately in [collinear-root.md](collinear-root.md) and `qbar-longitudinal-alphabet.json`. They allow each sparse tensor to be pulled back while retaining \([a_i]\mapsto p_i[\epsilon]+[c_i]\). Algebraic-letter limits such as \(a_{85}\to u/(\tau v)\) show why blindly setting the parity root to zero would lose valid symbol data.

## Remaining calculation

Triangle projection, cyclic coefficient conversion, and source integration are complete at maximal-symbol level. Both regulator-logarithm sectors cancel, as recorded in [qbar-single-log-complete.md](qbar-single-log-complete.md), and the full finite weight-five source agrees with the independent three-loop remainder after the cyclic dotted projection. The [BDS endpoint argument](qbar-endpoint-global.md) and [NMHV uniform estimate](qbar-nmhv-uniform.md) control the displayed source within their common-cutoff and finite-order MPL assumptions; these analytic arguments remain provisional. The [focused convention check](qbar-finite-source-convention.md) supports the current WXF pairing while retaining the literal bracket-sign qualification. The next dynamical comparison is with the reversed amplitude first-entry tails described in [differential-route.md](differential-route.md), because matching a form-factor derivative does not establish the antipodal source-to-cut identity.
