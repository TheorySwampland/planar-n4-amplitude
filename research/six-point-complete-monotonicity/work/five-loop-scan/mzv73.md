# Certified multiple-zeta boundary value

The weight-ten boundary needs the genuine multiple zeta value

\[
\zeta(7,3)=\sum_{n>m\ge1}\frac1{n^7m^3}.
\]

[mzv73.py](mzv73.py) evaluates this definition using an accelerated outer tail with an explicit analytic remainder bound. Arb, through `python-flint`, encloses the finite arithmetic. The [JSON result](mzv73.json) records the enclosure and a 200-digit decimal value for the amplitude evaluator. The previously certified \(\zeta(5,3)\) is retained in [the four-loop record](../four-loop-scan/mzv53.md); it is not reevaluated or altered here.

The resulting enclosure has radius below \(1.63\times10^{-213}\), or 699 bits of relative accuracy. Its decimal expansion begins

\[
\zeta(7,3)=0.0084196685030963324239685797146706506369178750639580922725745166359046900479153377796273539233715875506470138862327418867453884402145810469073926335577940710543412298578895248948142191702800318902249180\ldots.
\]

## Formula

Use \(H_{n-1}^{(3)}=\zeta(3)-\zeta(3,n)\), where \(\zeta(3,n)\) is the ordinary Hurwitz function. Splitting the outer sum at \(N\) gives the finite approximation

\[
\begin{aligned}
S_{N,K}={}&\sum_{n=1}^{N-1}\frac{H_{n-1}^{(3)}}{n^7}
+\zeta(3)\zeta(7,N)-\frac12\zeta(9,N)-\frac12\zeta(10,N)\\
&-\sum_{k=1}^{K}\frac{(2k+1)B_{2k}}2\zeta(2k+9,N).
\end{aligned}
\]

The analytic error satisfies

\[
|\zeta(7,3)-S_{N,K}|
\le\frac{(2K+3)|B_{2K+2}|}{2}\zeta(2K+11,N).
\]

The implementation uses \(N=1000\), \(K=40\), and 230 decimal digits. The analytic bound is approximately \(1.6237260971068769884\times10^{-213}\); Arb's finite-arithmetic radius is below \(2.01\times10^{-230}\), and both errors enter the final enclosure. The single-index Hurwitz functions in the formula result from summing powers of \(n\); the code never interprets the multiple zeta value as the Hurwitz function at arguments \((7,3)\).

## Remainder argument

The [hyperbolic-cotangent partial-fraction identity](https://dlmf.nist.gov/4.36.E3) gives

\[
\frac{t}{1-e^{-t}}=1+\frac t2+2t^2\sum_{m\ge1}\frac1{t^2+(2\pi m)^2}
\qquad(t>0).
\]

The finite geometric expansion of each rational summand through \(t^{2K}\) bounds its remainder by the next omitted monomial. Summing and inserting into

\[
\zeta(3,n)=\frac12\int_0^\infty t e^{-nt}\frac{t}{1-e^{-t}}\,dt
\]

therefore yields

\[
\zeta(3,n)=\frac1{2n^2}+\frac1{2n^3}
+\sum_{k=1}^{K}\frac{(2k+1)B_{2k}}{2n^{2k+2}}+R_K(n),
\qquad
|R_K(n)|\le\frac{(2K+3)|B_{2K+2}|}{2n^{2K+4}}.
\]

Multiplying by \(n^{-7}\) and summing over \(n\ge N\) produces the exponent \(2K+11\) in the stated Hurwitz bound. This is a finite expansion with a proved remainder estimate; no convergence of an infinite Euler–Maclaurin series is assumed.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/five-loop-scan/mzv73.py
```

The script pins `python-flint==0.9.0`. The certificate applies to this boundary constant only. It does not enclose numerical errors in later amplitude transport or mixed-derivative calculations.
