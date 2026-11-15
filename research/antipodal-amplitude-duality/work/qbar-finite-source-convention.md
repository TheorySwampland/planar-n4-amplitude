# Finite source convention

The imported two-loop coefficient tensors are the NMHV/MHV ratio, not the minimally subtracted hard function or a BDS-normalized NMHV object. No additional hard-function conversion term is missing from that input. The current rational-boundary sign choice also agrees with the source data's collinear and spurious-pole constraints. This focused check found no necessary convention correction.

The check was prompted by the difference between the exact [norm-projected match](qbar-norm-integration.md) and an initially unresolved algebraic part of the full endpoint tensor. The subsequent [full calculation](qbar-full-integration.md) removed that formal residual with exact multiplicative identities. This convention check does not independently verify the entire import, integration, or periodic equation.

## Imported object

The primary [NMHV paper](source/arxiv-2605.28955v2/main.tex), in its section on the ratio function, defines

\[
\mathcal F_{4,1}=\mathcal F_{4,0}\,\mathcal R_4.
\]

It states that its two-loop bootstrap is directly for \(\mathcal R_4^{(2)}\). The [ancillary README](source/arxiv-2605.28955v2/anc/README.md) and the data section of the [supplement](source/arxiv-2605.28955v2/supplement.tex) distinguish `NMHVFF4pt2LRatioFunction.wxf` from `NMHVFF4pt2LHardFunction.wxf`. Both store the five components in the order

\[
\{f_+,f_{\mathrm{odd},1},f_{\mathrm{odd},2},f_{\mathrm{odd},3},f_s\}.
\]

[qbar-source-inspect.wl](qbar-source-inspect.wl) imports the ratio file into `ratioTwoLoop` and exports precisely that variable to [qbar-source-symbol.json](qbar-source-symbol.json). It imports the hard file only to report its component sizes. The imported ratio tensor is not multiplied by a hard MHV coefficient before export.

The supplement separately defines \(\mathcal F_{4,k}=Z_4 H_{4,k}\) and \(H_{4,1}=H_{4,0}\mathcal R_4\). Had the hard file been used, its two-loop coefficient would instead contain

\[
H_{4,1}^{(2)}=\mathcal R_4^{(2)}
+H_{4,0}^{(1)}\mathcal R_4^{(1)}
+H_{4,0}^{(2)}\mathcal R_4^{(0)}.
\]

Those terms are not present merely because the paper also bootstraps a hard function at three loops.

## BDS conversion

The [periodic equation, equations (2.5), (2.6), and (6.1)](https://arxiv.org/html/2610.30633v1#S2.SS1), defines its helicity ratio using the full MHV form factor and separately inserts the exponential of the difference of logarithmic BDS remainders. Thus it uses the same type of ratio as the imported file.

Expanding that exponential gives the existing maximal-symbol three-loop source,

\[
\mathcal R_{4,1}^{(2)}
+(R_4^{(2)}-R_3^{(2)})\mathcal R_{4,1}^{(0)}.
\]

The cusp correction proportional to \(\zeta_2\mathcal R_{4,1}^{(1)}\) has no length-five integrated symbol. No additional product of a one-loop hard MHV coefficient and a one-loop NMHV ratio belongs in the displayed expression. The nonlinear remainder term still requires the separate regulated endpoint argument; this convention check does not drop it.

## Coefficient basis

The NMHV paper's equations labelled `eq:allloop`, `eq:cycansatz`, and `eq:genuine-odd` specify

\[
\mathcal R_4^{(L)}=\sum_{i=1}^4
\bigl[(R_i+\bar R_i)f_{+,i}^{(L)}
+(R_i-\bar R_i)f_{-,i}^{(L)}\bigr]
+\sum_{i=1}^2 S_i f_{s,i}^{(L)},
\qquad f_\pm=\frac{f\pm\bar f}{2}.
\]

The factor of one half is already in the definitions of \(f_\pm\); there is no additional half multiplying the imported even function. The three supplied odd combinations are exactly those used by the current source assembly. The leading odd symbols vanish in the fixed-longitudinal pullback. The triangle coefficient is already the function multiplying \(S_i\); its one-loop normalization must not be applied again to the two-loop WXF tensor. The separate [triangle identification](qbar-triangle.md) gives the common prefactor convention.

## Boundary sign

In the common ordered-five-bracket notation, call the ordinary representative \(O_i\) and the literal positive rationally dressed representative in the NMHV supplement \(B_i\). The [source setup](qbar-source.md) uses \(R_i=O_i\), \(\bar R_i=-B_i\). This matches the explicit box coefficient \(c_i^{1\mathrm m}=O_i-B_i\) in the [periodic paper, equations (B.2)–(B.3)](https://arxiv.org/html/2610.30633v1#A2.SS1).

There is additional evidence directly from the supplied two-loop functions. The NMHV paper imposes the spurious-pole constraint

\[
f_4-\bar f_1+f_{s,1}=0
\]

on the corresponding divisor. Where the odd coefficients vanish, it becomes \(E_4-E_1+S_1=0\). This is precisely the regional tensor identity \(E_1-E_4-S_1=0\) found from the downloaded symbols in [qbar-nmhv-endpoint.md](qbar-nmhv-endpoint.md). With the current kernels it cancels the spurious residue.

The same paper imposes the collinear constraint

\[
\bar f_2+\bar f_3+f_{s,1}=0.
\]

Its odd-vanishing limit is the exact bulk relation \(E_2+E_3+S_1=0\) already used to reduce the source to two prefactor sectors. These facts support pairing the data with the current sign convention beyond the tree kernel alone. Reversing the sign of the boundary prefactor while retaining the same even coefficient tensor is a change of the physical source, not a harmless notational change: under such a basis change the even and odd coefficient assignments would have to transform as well.

The literal supplement formula and its stated parity/odd identities still disagree when expressed in the common ordered bracket convention. This check does not establish whether that discrepancy is a typographical error or an unstated convention. It does establish that neither importing the hard function nor inserting an extra scalar normalization is justified by the primary data description, and that the current sign choice is consistent with the data's demonstrated physical limits.

## Remaining scope

The primary NMHV files inspected here do not spell out a separate coupling definition in their data documentation. The unit coefficient in the finite norm-projected differential comparison is an empirical normalization check, not an independent proof of every coupling convention. A common coupling rescaling cannot selectively remove a nonzero algebraic tensor while preserving the already matched nonzero rational projection.

No complete physical three-loop conclusion follows from this note alone. Full algebraic descent and conditional endpoint control are supplied by the separate integration and endpoint calculations; finite Ward–kink normalization remains outside this convention check.
