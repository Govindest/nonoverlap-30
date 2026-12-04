# Penultimate levels and the number of optimal binary codes

Let \(C(n)\) and \(N(n)\) be the maximum size and the number of distinct
attaining codes on a fixed labelled binary alphabet. In the published
split representation write \(S_i=\sum_{j=1}^{i-1}l_jr_{i-j}\) and
\(l_i+r_i=S_i\), with \(l_1=r_1=1\). A profile through depth \(n-2\)
extends optimally if its fixed contribution to \(S_n\) plus \(S_{n-1}\)
equals \(C(n)\). Indeed, the coefficient of each of \(l_{n-1},r_{n-1}\)
in the last objective is one. Thus any of the \(2^{S_{n-1}}\)
partitions of this penultimate word set can be used. Let \(M_n(s)\)
be the sum over those early count profiles with \(S_{n-1}=s\) of
\(\prod_{i=2}^{n-2}\binom{S_i}{l_i}\). This counts earlier word partitions
for one fixed first-letter orientation.

When the split representation is injective on the maximizers,
the exact count is
\[
  N(n)=2\sum_{s\le C(n-1)} M_n(s)2^s.
\]
This is a regrouping of the published counting theorem. Truncation
before the penultimate split gives a valid length-\(n-1\) split
construction, hence the bound on \(s\). For odd \(n\) injectivity is
automatic. At even length it follows, for example, if the admissible
midpoint set has size other than one in every optimal profile.
[Stanovnik–Moškon–Mraz, Propositions 9 and 11](https://doi.org/10.1007/s10623-023-01344-z)

Consequently the exact criterion is
\(\sum_s M_n(s)2^s=2^{C(n-1)+1}\), subject to injectivity.
A usable special case is one asymmetric swap orbit of optimal early
count profiles with all early splits one-sided. There are then just
two early word partitions for one first-letter orientation. If their
common penultimate size is \(s\), the count is \(2^{s+2}\), and the
proposed formula holds exactly when truncation reaches \(C(n-1)\).
This gives the result at 30–32. More generally, whenever an asymmetric
orbit contributes a full previous maximum and another orbit contributes
anything, the proposed formula is a strict underestimate.

The previously conjectured relation fails without these conditions.
At \(n=7\) the exhaustive split calculation gives \(M_7(2)=M_7(3)=2\)
and \(N(7)=48>2^{C(6)+2}=32\). At \(n=10\) it gives one one-sided
swap orbit with penultimate size 13 and \(N(10)=2^{15}<2^{C(9)+2}=2^{16}\).
The midpoint size is one at \(n=10\), but the two optimal profiles
already differ at level two. The census uses the no-collision test in
Proposition 11 at even lengths. A paired midpoint split on one
available word can invalidate the uncorrected sum, as detected at four.
[Exact controls](enumeration-controls.log) · [Reproduction script](enumeration.py)

## A second objective in the tail

Fix a prefix through \(m=\lfloor n/2\rfloor\). Products of two free
lengths do not contribute at degrees at most \(n\). One can therefore
optimize \((S_n,\pm S_{n-1})\) lexicographically by the same descending
elimination as for \(S_n\) alone, with a pair of coefficients instead
of a scalar. At each free length the lexicographically greater pair
receives the whole available set. The argument works for a signed
secondary objective because multiplication by \(S_i\ge0\) preserves
lexicographic order. This exactly finds the smallest and largest
penultimate sizes among maximum continuations of the given prefix.
It certifies whether a given optimal prefix can truncate to an
independently known previous global maximum. Tests against exhaustive
tail enumeration confirmed 96 comparisons.

For the run-four prefix at lengths 53 and 54, the unique improving
direction before the penultimate split is to move the entire available
level at deficit 26 to the opposite side. Earlier deficits have
strictly positive differences apart from the penultimate tie.
The optimum conditional sizes are 27,348,340,665,972 and
52,715,621,560,128 respectively. At 55 through 57 the same rule
chooses multiple switches. Run-five prefixes still give larger
constructions in this interval. These computations use fixed
midpoint prefixes and give no unrestricted upper bound there.
[Continuation diagnostics](marker-alternatives.log)
