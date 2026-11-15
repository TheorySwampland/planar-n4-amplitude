# Certified multiple-zeta boundary value

The weight-eight boundary uses the genuine multiple zeta value

\[
\zeta(5,3)=\sum_{n>m\ge1}\frac1{n^5m^3}.
\]

[mzv53.py](mzv53.py) evaluates this definition by an accelerated tail and encloses finite arithmetic with Arb through `python-flint`. The [saved result](mzv53.json) has enclosure radius below \(1.66\times10^{-207}\), more than sufficient for the four-loop evaluator's 160-digit boundary constants. Its first digits are

\[
\zeta(5,3)=0.037707672984847544011304782293659914822601319415277524012645077803910938755507219891383602981907708643822811460556681148580988465906252605021072339028926052762128680721404408001623939060479081742333862\ldots.
\]

This is not the Hurwitz zeta function evaluated at the pair \((5,3)\). The single-index Hurwitz functions below arise only after a mathematically justified summation of the accelerated tail.

## Formula

Put \(H_{n-1}^{(3)}=\sum_{m=1}^{n-1}m^{-3}=\zeta(3)-\zeta(3,n)\), where the second expression uses the Hurwitz function. Splitting the outer sum at \(N\), and expanding only its Hurwitz tail, gives

\[
\begin{aligned}
S_{N,K}={}&\sum_{n=1}^{N-1}\frac{H_{n-1}^{(3)}}{n^5}
+\zeta(3)\zeta(5,N)-\frac12\zeta(7,N)-\frac12\zeta(8,N)\\
&-\sum_{k=1}^{K}\frac{(2k+1)B_{2k}}2\zeta(2k+7,N).
\end{aligned}
\]

The analytic remainder satisfies

\[
|\zeta(5,3)-S_{N,K}|
\le \frac{(2K+3)|B_{2K+2}|}{2}\zeta(2K+9,N).
\]

The default computation takes \(N=1000\), \(K=40\), and 230 decimal digits. The bound is approximately \(1.6589935166769972149\times10^{-207}\). Arb's finite-arithmetic radius is below \(8.04\times10^{-230}\), so it is negligible relative to the displayed analytic bound but is included in the final enclosure.

## Remainder argument

The [partial-fraction identity for the hyperbolic cotangent, DLMF 4.36.3](https://dlmf.nist.gov/4.36.E3), gives, for real \(t>0\),

\[
\frac{t}{1-e^{-t}}=1+\frac t2+2t^2\sum_{m\ge1}\frac1{t^2+(2\pi m)^2}.
\]

Expand each rational summand through \(t^{2K}\) using the finite geometric identity. Its remainder has sign \((-1)^K\), and summing its absolute value yields

\[
\left|\frac{t}{1-e^{-t}}-1-\frac t2-
\sum_{k=1}^{K}\frac{B_{2k}}{(2k)!}t^{2k}\right|
\le\frac{|B_{2K+2}|}{(2K+2)!}t^{2K+2}.
\]

Insert this inequality into the positive integral

\[
\zeta(3,n)=\frac12\int_0^\infty t e^{-nt}\frac{t}{1-e^{-t}}\,dt.
\]

Integrating term by term gives

\[
\zeta(3,n)=\frac1{2n^2}+\frac1{2n^3}
+\sum_{k=1}^{K}\frac{(2k+1)B_{2k}}{2n^{2k+2}}+R_K(n),
\quad
|R_K(n)|\le\frac{(2K+3)|B_{2K+2}|}{2n^{2K+4}}.
\]

Multiplication by \(n^{-5}\) and summation over \(n\ge N\) establishes the asserted bound. This is a finite expansion with an explicit remainder; no convergence of the infinite Euler–Maclaurin series is assumed.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-scan/mzv53.py
```

The script pins `python-flint==0.9.0`. The JSON retains the full enclosure, a 200-digit decimal value for consumers, all numerical parameters, and the analytic remainder bound. This certificate applies only to the multiple-zeta boundary constant; it does not certify later floating-point amplitude transport or derivative scans.
