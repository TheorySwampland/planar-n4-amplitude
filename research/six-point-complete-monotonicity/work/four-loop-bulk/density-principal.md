# Mixed-logarithm density principal

The complete mixed-logarithm part of the four-loop double-scaling cut density has been extracted exactly. There are nine nonzero coefficient functions up to interchange of the two small cross ratios, or fifteen ordered functions. Their highest nonzero total logarithmic degree is six, and its entire coefficient has a positive two-kernel representation for every \(0<r<1\). This is a statement about the supplied leading-power model, not a proof of the full densities \(\mathcal W_{ij}\).

## Source and cut convention

The retained author file [eTilde_u_HPL_expressions.dat](../higher-loop/1611.08325v2/eTilde_u_HPL_expressions.dat) gives the ordinary BDS-like amplitude in the task coupling. Rotate its arguments as

\[
(u_{\rm source},v_{\rm source},w_{\rm source})=(w,u,v),
\qquad t_u=\log(1/u),\quad t_v=\log(1/v).
\]

At four loops the source sign \((-1)^L\) is positive, so

\[
\mathcal E^{(4)}(u,v,w)\big|_{\rm LP}
=\sum_{p,q\ge0}\widetilde e^{(4)}_{p,q}(w)t_u^pt_v^q.
\]

This is the leading-power expansion as \(u,v\to0\) at fixed \(w\). Its coefficients are binary HPLs of \(t=1-w\). For the cut point \(w=1-1/r<0\), upper-minus-lower discontinuity in \(w\) reverses the discontinuity in \(t\). Hence the density convention is

\[
\mathscr W=-\frac{\operatorname{Disc}_w\mathcal E^{(4)}}{2\pi i}
=+\frac{\operatorname{Disc}_t\mathcal E^{(4)}}{2\pi i}.
\]

Consequently its mixed leading-power part is

\[
\mathscr W_{\rm LP}^{\rm mixed}(u,v;r)
=\sum_{p,q\ge1}D_{pq}(r)t_u^pt_v^q,
\qquad
D_{pq}(r)=\sum_\omega e^{(4)}_{pq,\omega}\,\mu_\omega(r).
\tag{1}
\]

Here \(\mu_\omega\) is the [already fixed exact HPL cut transform](density/transform.md). There is no additional factor of \(r^{p+q}\): \(p,q\) in (1) are **logarithmic degrees**, not the normal Taylor indices of \(\mathcal W_{ij}\).

## Complete finite extraction

[density-principal.py](density-principal.py) reads the existing author parser and the saved cut matrix. It does not perform a transport, a new HPL continuation, or a generic word expansion. The full result in [density-principal.json](density-principal.json) covers all 28 ordered pairs with \(p,q\ge1\), \(p+q\le8\), including every vanishing coefficient. Each surviving function is an explicit rational-period linear combination of real \(H_\omega(r)\), with empty and trailing-zero words retained.

| Unordered pair \((p,q)\), \(p\ge q\) | Nonzero HPL/constant slots in \(D_{pq}\) |
| --- | --- |
| \((1,1)\) | 39 |
| \((2,1)\) | 19 |
| \((3,1)\) | 8 |
| \((4,1)\) | 4 |
| \((5,1)\) | 1 |
| \((2,2)\) | 10 |
| \((3,2)\) | 4 |
| \((4,2)\) | 1 |
| \((3,3)\) | 1 |

Every other mixed coefficient vanishes after the cut. In particular, all mixed degree-seven and degree-eight terms have zero discontinuity. The lower coefficient functions are retained exactly, but their signs are not inferred from the highest-degree result.

## Highest logarithmic degree

Set

\[
A=-\log r=-H_0(r)>0,\qquad B=-\log(1-r)=H_1(r)>0.
\]

The only degree-six coefficients, up to interchange, are

\[
D_{51}=\frac A{128},\qquad
D_{42}=\frac B{256},\qquad
D_{33}=\frac A{64}.
\]

Thus their complete grouped contribution is

\[
\boxed{\mathscr W^{[6]}_{
\rm LP}
=\frac A{128}\,t_ut_v(t_u^2+t_v^2)^2
+\frac B{256}\,t_u^2t_v^2(t_u^2+t_v^2).}
\tag{2}
\]

Both terms are strictly positive for \(t_u,t_v>0\) and \(0<r<1\). The \(r\to0\) limit has \(A\to\infty\), \(B\to0\), and its first term agrees with the corresponding degree-seven mixed corner logarithm from the separate direct source extraction. No endpoint approximation was used to establish (2) for finite \(r\).

## Harmonic coefficient structure

For \(x=1-u\), \(y=1-v\), define

\[
e_m^{(i)}=e_m(1,1/2,\ldots,1/(i-1)),\qquad h_i=e_1^{(i)}=H_{i-1}.
\]

The exact power-series identity

\[
[x^i](-\log(1-x))^p=\frac{p!}{i}e_{p-1}^{(i)}
\qquad(i,p\ge1)
\]

maps the whole finite principal model (1) to

\[
[x^iy^j]\mathscr W_{\rm LP}^{\rm mixed}
=\frac1{ij}\sum_{p,q\ge1}p!q!D_{pq}(r)
e_{p-1}^{(i)}e_{q-1}^{(j)}.
\tag{3}
\]

The degree-six sector alone gives the manifestly nonnegative exact coefficient

\[
\frac{A\left[120(e_4^{(i)}+e_4^{(j)})+72e_2^{(i)}e_2^{(j)}\right]
+24B\left[e_3^{(i)}h_j+h_ie_3^{(j)}\right]}{128ij}.
\tag{4}
\]

It is strictly positive whenever \(i+j\ge6\). Its highest harmonic-degree part is

\[
\boxed{\frac{A(5h_i^4+18h_i^2h_j^2+5h_j^4)
+4B h_ih_j(h_i^2+h_j^2)}{128ij}.}
\tag{5}
\]

Since \(h_ih_j(h_i^2+h_j^2)\le h_i^4+h_j^4\) and \(A+B\ge\log4\), (5) is at least

\[
\frac{\log4}{32ij}\,h_ih_j(h_i^2+h_j^2).
\]

This is a uniform-in-\(r\) positive leading harmonic bound, with the explicit degeneration when one harmonic number vanishes. The [principal cone note](density-principal-cone.md) also records the elementary positive Mellin moments \(\int_0^1r^{k-1}A\,dr=1/k^2\) and \(\int_0^1r^{k-1}B\,dr=H_k/k\).

## Remaining bound

Equations (3)–(5) are exact statements about the logarithmic principal model. The lower logarithmic coefficients in the same model remain explicit HPL functions, and the amplitude has additional terms suppressed by powers of \(u\) or \(v\). Their coefficient contributions have not been bounded uniformly in \(i,j,r\). In particular, neither positivity of (2) nor the leading harmonic bound proves the full \(\mathcal W_{ij}\ge0\), controls every small-index slab, or justifies an exchange of endpoint and large-index limits. These are the precise missing steps for using this extraction in a uniform bulk theorem.

## Reproduction

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density-principal.py
```

The JSON binds the author data, parser, and saved exact cut map by their hashes. No new fixed normal pair is evaluated.
