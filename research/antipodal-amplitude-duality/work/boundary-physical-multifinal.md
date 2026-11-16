# Primary final-entry constraint on the binary family

The finite-jet cubes in [boundary-full-jet-family.md](boundary-full-jet-family.md) survive all independently observed multiple-final-entry relations through eight final entries. This conclusion is an exact local contraction of the primary ancillary data, not a full-symbol-space calculation. It does not establish that the cubes are physical: the independent recursive branch-cut condition already excludes their weight-two prefix, as explained below and in the parent constraint analysis.

The displayed weight-eight rectangle behaves differently. It survives the relations through seven final entries but fails 210 of the 651 octuple-final relations. The first relation has cyclic residual \(497/4\), in the normalization of the primary ancillary file.

## Primary constraint inventory

[Dixon–McLeod–Wilhelm, arXiv:2012.12286v2, §3.1](https://arxiv.org/html/2012.12286v2#S3.SS1) defines the original function space \(\mathcal M\) using the alphabet, adjacency, integrability, and a recursive function-level branch-cut condition. Its equation (36) is

\[
F^{1-u}(1,v,w)\big|_{v,w\to0}=0,
\]

with cyclic images. The limiting polynomial must vanish for every approach angle. The text explicitly distinguishes this from a mere first-symbol-entry condition: it can remove symbols, not only period-valued integration constants. This construction precedes both the smaller empirical \(\mathcal C\) space and antipodal duality. The same paper gives empirical double- and triple-final relations in equations (64), (66)–(70), and a loop-order-dependent discontinuity bound \(\operatorname{Disc}_u^L R^{(L)}=0\) attributed to the OPE.

[Dixon–Gürdoğan–McLeod–Wilhelm, arXiv:2204.11901v2, §2–§4](https://arxiv.org/html/2204.11901v2#S2) adds the internal triple relation

\[
F^{a,a,b}+F^{a,b,b}+F^{a,c,b}=0
\tag{1}
\]

and its dihedral images at every adjacent triple. It also supplies empirical suffix relations through length eight. These were used before the discovery of antipodality; the paper explicitly separates that history from their later explanation via the duality. The all-loop applicability remains a bootstrap assumption. The additional \(\mathcal C\)-space restriction is also empirical: three weight-four symbols are removed beyond the alphabet, branch cut, integrability, pair, and triple conditions, leaving 48 rather than 51. The paper does not provide a weight-independent saturation theorem. Its equation (31) repeats the recursive branch-cut condition independently of this empirical pruning.

The recent primary cluster paper [He–Liu, arXiv:2609.04839v1, §5](https://arxiv.org/html/2609.04839v1#S5) does not supply a new all-weight three-point multiple-entry theorem. Its adjacency discussion identifies the established three-point cluster/extended-Steinmann structure; its final-entry outlook describes higher-loop extensions as work in progress. Thus it cannot presently replace the recursive physical branch-cut condition or provide an independent all-order completion of the observed suffix tower.

## Exact ancillary contraction

The primary [FFmultifinalentry.txt](https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/FFmultifinalentry.txt), in the authors' [published archive](https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/published-archive.html), contains respectively

\[
3,12,24,48,99,185,355,651
\]

relations at suffix lengths one through eight. These relations do not assume dihedral invariance of the function being tested. The file uses \(a=u/(vw)\), rather than the square-root convention adopted in some later machine-learning datasets.

For a fixed cyclic branch, substitute \((A,T)=(a,e+f)\), \((b,d+f)\), or \((c,d+e)\). A binary suffix coefficient is one precisely when each \(A\) slot contains that branch's ordinary letter and each \(T\) slot contains one of its two terminal letters. All other coefficients are zero. This contracts each primary relation to a rational functional on binary patterns, without expanding a global function.

For every branch, every relation through suffix length seven vanishes on every pattern ending in \(T\) and containing no \(TT\). At length eight, all nonzero contractions are multiples of the single functional

\[
\boxed{
c_{\mathrm{AATAATAT}}-c_{\mathrm{AATATAAT}}
-c_{\mathrm{ATAAATAT}}+c_{\mathrm{ATATAAAT}}
+c_{\mathrm{TAAATAAT}}-c_{\mathrm{TAATAAAT}}=0.
}
\tag{2}
\]

Thus the entire primary eight-entry relation set has rank one on the 21-dimensional binary suffix space. The numbers of nonzero source rows after projection are 147, 164, and 210 for the three branches; the normalized functional is the same in each case.

Equation (1) adds no restriction to this family: a single branch never contains two different letters among \(a,b,c\), so each term of that relation vanishes separately. The same statement holds in every internal position and after any linear combination of binary patterns.

## All-depth cube survival under the known suffix tower

For the depth-one cube \(\mathcal K_1\), the full eight-letter polynomial is

\[
ATA(A-T)A(A-T)AT.
\]

Only \(\mathrm{ATAAATAT}\) and \(\mathrm{ATATAAAT}\) from (2) occur. They have equal cube coefficients and opposite coefficients in (2), so their contribution cancels in each cyclic branch separately.

For every \(P\ge2\), the last eight slots of \(\mathcal K_P\) stabilize to

\[
A(A-T)A(A-T)A(A-T)AT.
\]

Earlier slots factor out of a suffix contraction. Again only the same two patterns from (2) are present, with equal signs, so the contraction vanishes for each prefix and each cyclic branch. For \(P=0\), the cube has weight four and all applicable relations already vanish identically. Together with the lower-length result, this proves that every \(\mathcal K_P\) passes all 1377 known primary suffix relations, for arbitrary depth \(P\).

In contrast, the rectangle in the family note has coefficient one for \(\mathrm{ATATAAAT}\) and no other pattern supported by (2). It therefore fails the new eight-entry condition. This is its first failure in the known suffix tower, although an independent physical condition may exclude it earlier.

## Why this does not rescue the cube as a physical ambiguity

For \(P\ge1\), the cube begins with the isolated branch prefix \(AT=a(e+f)\), and similarly under cyclic images. The recursive physical weight-two space has symbol span

\[
\{a^2,b^2,c^2,ab+ba,ac+ca,bc+cb,
(b+c)d,(c+a)e,(a+b)f\}.
\]

The functional \([ae]-[ce]\) annihilates that span but evaluates to one on \(a(e+f)\). In the original alphabet, the same obstruction is the nonzero limiting coproduct

\[
F^{1-v}=\log a\longrightarrow\log(u/w)
\quad\text{as }(u,v,w)\to(0,1,0).
\]

It depends on the approach angle and cannot be removed by a constant. This is precisely the excluded behavior in the original \(\mathcal M\) construction, not a consequence of antipodality or of the later empirical \(\mathcal C\)-space trimming. Therefore survival of the suffix relations does not strengthen the earlier finite-jet obstruction into a counterexample within the physical bootstrap space.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/boundary-physical-multifinal.py [--source <FFmultifinalentry.txt>]
```

Without a local source argument, the script retrieves the primary ancillary file. It parses the linear Maple equations into exact rational dictionaries, contracts them in each branch, and proves the rank-one reduction (2). The resulting [JSON record](boundary-physical-multifinal.json) includes the source hash, all relation counts, the stable cube suffix, and the rectangle's failure. No antipodal transformation or form-factor fit enters the test.
