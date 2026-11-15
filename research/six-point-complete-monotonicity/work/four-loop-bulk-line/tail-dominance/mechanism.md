# Constant-kernel route

This is an unfinished alternative to the leading-one tail certificate. No amplitude coefficients were sampled and no all-order positivity result is claimed here.

## Positive operator

For a power series with nonnegative coefficients, use

\[
I_0f(t)=\int_0^t\frac{f(s)}s\,ds,\qquad
I_1f(t)=\int_0^t\frac{f(s)}{1-s}\,ds,\qquad
I_cf(t)=\int_0^t f(s)\,ds.
\]

The first operator requires a vanishing constant term. All three preserve nonnegative coefficients. The radial differential uses exactly these kernels, so one can retain the letter \(c\) during the four-sector integration instead of expanding every ordinary integral into polynomial-times-HPL form. This can preserve cancellations currently spread across the powers \(t^0,t^1,t^2\).

The following coefficientwise inequalities hold whenever the displayed integrals are defined:

\[
I_1f\succeq I_cf,\qquad
I_1I_cf\succeq I_cI_1f,\qquad
I_cI_0f\succeq I_0I_cf,\qquad
I_1I_0f\succeq I_0I_1f.
\]

For example, writing \(f(t)=\sum f_nt^n\), the coefficient difference for the second inequality is

\[
\frac1n\sum_{j=0}^{n-2}f_j
\left(\frac1{j+1}-\frac1{n-1}\right)\ge0.
\]

For the third inequality it is \(f_{n-1}/(n^2(n-1))\) for \(n\ge2\). For the fourth, with \(f_0=0\), it is

\[
\frac1n\sum_{j=1}^{n-1}f_j\left(\frac1j-\frac1n\right)\ge0.
\]

Positive common prefixes preserve each inequality. They give elementary dominance rules for the alphabet \(\{0,1,c\}\), including the adjacent swaps \(1c\succeq c1\), \(c0\succeq0c\), and \(10\succeq01\).

If a suffix starts at degree \(d\ge1\), then \(I_0f\preceq f/d\). For an iterated word, one may take \(d\) to be the number of nonzero letters, counting both \(1\) and \(c\).

## Endpoint bound

Constant-kernel tails provide particularly simple endpoint values:

\[
I_cH_{1^m}(1)=\int_0^1\frac{[-\log(1-t)]^m}{m!}\,dt=1
\qquad(m\ge0).
\]

For any nonnegative-coefficient tail \(V\) with finite \(V(1)\), the coefficient formula for \(I_1\) gives

\[
I_1^pV\preceq V(1)H_{1^p}\qquad(p\ge1).
\]

Thus a negative word with a tail \(c1^m\) can be covered by a pure leading-one word with unit endpoint factor. A direct constant-letter representation could permit a stronger finite domination certificate, or sharpen the existing large-index bound. Such a representation and allocation have not been constructed in this branch.

## Direct differential attempt

The exact transformation

\[
Q(t)=(1-t)\bigl(tB'(t)-2B(t)\bigr)
\]

is retained in [q-expression.json](q-expression.json). Since \(B(t)/t^2\) is the generating function of \(c_{1,1,n}\),

\[
H_4(1,1,1-t)=\frac{Q(t)}{t^3(1-t)}.
\]

A nonnegative-coefficient representation of \(Q\), which vanishes through degree two, would therefore suffice. The direct polynomial-times-HPL representation has 248 exact terms and retains negative coefficients; for example, its \(t^0H_{1000001}\) coefficient is \(-3\). This obstructs only a term-by-term proof in that representation. It neither disproves positivity of \(Q\) nor supplies an alternative certificate.

The leading-one tail route is already producing an explicit eventual-positivity bound, so no further expansion or search was undertaken here.
