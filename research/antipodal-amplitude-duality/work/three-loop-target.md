# Independent three-loop target

The three-loop three-point form-factor target is now available as an explicit sparse symbol, obtained from a publication predating antipodal duality. Its logarithmic remainder and weight-five differential tails can be compared with the integrated periodic source without defining either side through the duality.

## Source and normalization

The version-locked input is [Dixon, McLeod and Wilhelm, arXiv:2012.12286v2](https://arxiv.org/html/2012.12286v2), dated 2021-04-12. Its ancillary file [cEandRsymbols.txt](source/arxiv-2012.12286v2/anc/cEandRsymbols.txt) gives the coefficients `cE1symb`, `cE2symb`, `cE3symb` and a separate `R3symb` directly. The published construction uses form-factor bootstrap constraints and FFOPE data; it does not use the later antipodal relation or periodic differential equation. This task imports that finite-order result rather than rederiving its bootstrap.

The paper's equations (42)–(43) specify

\[
\mathcal E=\exp\!\left[\frac{\Gamma_{\rm cusp}}4\mathcal E^{(1)}+R_3\right],
\qquad
\mathcal E^{(1)}=2\sum_{u,v,w}\operatorname{Li}_2(1-1/u).
\]

This is the BDS-like normalization required by the problem at maximal-symbol level. In particular, it differs from the paper's earlier minimally subtracted function \(E\). The data name `cE` selects \(\mathcal E\), so no additional kinematic renormalization is made. Higher cusp coefficients and cosmic constants do not contribute at maximal length six.

The original 4,512,646-byte file is retained unchanged, with SHA-256

```text
34099198db05c27a8d13f9f5bbc5e1d7e2e604f5f9598fde15a1c0a13e4135c9
```

Its URL, version, retrieval time and hash are recorded in [provenance.json](source/arxiv-2012.12286v2/provenance.json) and the shared [source manifest](source/manifest.json). The small original file contains additional higher-loop coproduct data, which are not used here.

## Logarithmic conversion

Write \(E_L=\mathcal S_{2L}(\mathcal E^{(L)})\). The requested weight-six remainder target is

\[
R^{\rm symb}_{3,3}
=E_3-E_1\shuffle E_2+
\frac13E_1\shuffle E_1\shuffle E_1.
\tag{1}
\]

[three-loop-target.py](three-loop-target.py) parses the ancillary assignments as data, without executing them, and performs (1) over exact rational coefficients. The result agrees exactly with the separately supplied `R3symb`. This comparison checks the normalization conversion and data extraction; it is not an antipodal-duality check.

The source notation is \(x=1-u\), \(y=1-v\), \(z=1-w\). All stored word indices are zero based. The primitive alphabet is ordered as \((u,v,w,1-u,1-v,1-w)\). The alternate alphabet is

\[
(a,b,c)=\left(\frac{u}{vw},\frac{v}{wu},\frac{w}{uv}\right),
\qquad
(d,e,f)=\left(\frac{1-u}{u},\frac{1-v}{v},\frac{1-w}{w}\right).
\]

Its inverse logarithmic map is, for example, \([u]=-([b]+[c])/2\) and \([1-u]=[d]-([b]+[c])/2\), with cyclic images.

| Symbol | Primitive word count | \(a,b,c,d,e,f\) word count |
| --- | ---: | ---: |
| \(E_1\) | 6 | 6 |
| \(E_2\) | 96 | 12 |
| \(E_3\) | 4152 | 636 |
| \(R^{\rm symb}_{3,3}\) | 4770 | 2886 |

[three-loop-target.json](three-loop-target.json) stores the three-loop BDS-like symbol in the alternate alphabet and the remainder in both alphabets, together with all primitive final-entry tails.

## Differential target

Let \(G_d,G_e,G_f\) be the weight-five symbols obtained by clipping the last entries \(1-u,1-v,1-w\), respectively, from \(R^{\rm symb}_{3,3}\). Each has 795 nonzero primitive words. The exact source data satisfy

\[
R^{u}=-R^{1-u},\qquad
R^{v}=-R^{1-v},\qquad
R^{w}=-R^{1-w}.
\]

Consequently the target differential is

\[
dR_3^{(3)}\ \widehat{=}\ G_d\,d\log d+G_e\,d\log e+G_f\,d\log f.
\]

On \(w=1-u-v\), the two ordinary derivative components are

\[
\partial_uR_3^{(3)}\ \widehat{=}\
-\frac{G_d}{u(1-u)}+\frac{G_f}{w(1-w)},
\qquad
\partial_vR_3^{(3)}\ \widehat{=}\
-\frac{G_e}{v(1-v)}+\frac{G_f}{w(1-w)}.
\tag{2}
\]

The hat means equality of the maximal-symbol coefficient data. The JSON field `d_e_f_tail_primitive` stores \(G_d,G_e,G_f\). The field `final_tail_primitive` uses the source names `u,v,w,x,y,z`; its words still refer to the same six-letter primitive alphabet.

The [insertion projection](three-loop-projection.md) converts (2) to the two dotted components used by the periodic equation. A complete physical differential must be compared with the cyclic sum of edge contributions. A single stripped edge coefficient has a common-shift ambiguity and is not uniquely fixed by the scalar differential alone.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/three-loop-target.py
```

No external Python dependency is required. The script reports an exact match with the published remainder and the word counts above. It contains no amplitude symbol, antipode operation, all-loop ansatz, or beyond-symbol completion.
