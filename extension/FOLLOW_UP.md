# Binary lengths 31 and 32 and one-step-earlier exact continuation

## Length 31

The unrestricted maximum size is **14,564,533**, attained by exactly
**\(2^{7,555,937}\)** codes on the labelled binary alphabet. This is a
computer-assisted result. Two separate traversals establish the same
upper bound and exhaust the optimal midpoint split profiles.

The lower bound is an instance of the published run-marker construction.
Take words \(00001w\), where \(w\) has length 26, ends in 1 and contains
no run of four zeros. The first four zeros occur only at the start.
A suffix of length at least four cannot start with four zeros, and a
suffix of length at most three ends in 1 whereas a prefix ends in 0.
Cutting \(w\) at successive 1s identifies the choices with compositions
of 26 into parts \(1,2,3,4\); their count is 14,564,533.
[Published construction](https://doi.org/10.1007/s10623-023-01344-z#Sec2)

Both traversals use the published exact split representation. Start with
\(l_1=r_1=1\), define \(S_i=\sum_{j=1}^{i-1}l_j r_{i-j}\), and allow all
integer choices \(0\le l_i\le S_i,\;r_i=S_i-l_i\). This represents the
unrestricted optimization because all maximal codes arise from such
partitions, and any integer split sizes satisfying these recurrences
can be realized by choosing subsets of the disjoint available unions.
The goal is to maximize \(S_n\).
[Stanovnik–Moškon–Mraz, Theorems 3 and 6 and Proposition 10](https://doi.org/10.1007/s10623-023-01344-z)

The algorithms keep only the lexicographically larger of the vectors
\(l,r\), because exchanging the two count vectors preserves all \(S_i\).
At the first unequal split, this retains the side with \(l_i>r_i\).
The direct replay recomputes the fixed-fixed residual at each node,
uses increasing split order and descends to depth 15. The independent
incremental replay maintains fixed-fixed residuals through push/pop,
uses endpoint-first order after the symmetry break, and closes a
depth-14 prefix by the quadratics below. Both prune only *strictly below*
the incumbent, which retains every tied canonical midpoint profile.

| Replay | Visited prefixes | Wall time |
| --- | ---: | ---: |
| [Direct midpoint](exact31.log) | 64,958,164 | 23.68 s |
| [Quadratic midpoint](quadratic31.log) | 58,564,027 | 20.99 s |

The sole canonical maximizing midpoint profile has
\((l_1,\dots,l_{15})=(1,1,1,1,0,\dots,0)\).
The opposite choice after swapping the two lists is distinct.
All splits through the midpoint are one-sided and their available size
at degree 15 is 401. The exact linear continuation has no tied
coefficient except at degree 30. At that degree there are 7,555,935
available words, each freely assignable to either side. Thus each
canonical profile and first-letter orientation has
\(2^{7,555,935}\) partitions, and the two first-letter orientations
and two swaps give the stated factor of four. The published
uniqueness theorem for odd lengths identifies these partitions
with distinct codes. [Counting replay](count31.log) ·
[Published Propositions 9 and 11](https://doi.org/10.1007/s10623-023-01344-z)

### Exact pruning and reproducibility

For a fixed prefix through \(d\), define
\(B_i=\sum_{a+b=i,\ a,b\le d}l_a r_b\).
Majorize the unknown \(S_i\) in ascending order, up to degree
\(n-d-1\). Mixed pairs \(j\le d<k\) contribute at most
\(\max(l_j,r_j)U_k\); unequal free pairs \(d<j<k\) contribute
at most \(U_jU_k\); free diagonals contribute at most
\(\lfloor U_j^2/4\rfloor\). Put these free-free bounds into the fixed
residual \(D_i=B_i+\text{free-free bounds}\), leaving the mixed
terms as \(r_j l_k+l_j r_k\). Then
\(S_i\le D_i+\sum_{j+k=i,j\le d<k}(r_jl_k+l_jr_k)\).
Descending elimination of a free \(i\) replaces its linear expression
\(c_Ll_i+c_Rr_i\) by \(g_i S_i\) with \(g_i=\max(c_L,c_R)\).
With \(g_n=1\) the resulting ceiling is
\(\sum_{i>d}g_iD_i\).
At depth \(\lfloor n/2\rfloor\) there are no free-free terms, so this
is exact: ascending construction always assigns each \(S_i\) entirely
to the side selected by the descending linear elimination.
The one-sided continuation is already known.
[Stanovnik–Moškon–Mraz, Theorem 15 and Appendix A](https://doi.org/10.1007/s10623-023-01344-z)

Both executables check their bound arithmetic for overflow. The
recorded replays ran on Darwin arm64 using Apple clang 21.0.0. Run
the following in this directory using Clang or a compatible C++17
compiler with 128-bit integer support; the executables return exit 2
if a cap prevents exhausting the tree.

~~~sh
clang++ -O3 -Wall -Wextra -Werror -std=c++17 extension_scan.cpp -o /tmp/no-direct31
clang++ -O3 -Wall -Wextra -Werror -std=c++17 quadratic_scan.cpp -o /tmp/no-quadratic31
/tmp/no-direct31 130000000 65 > direct-local.log
/tmp/no-quadratic31 130000000 65 > quadratic-local.log
python3 count_extension.py 31 14564533 direct-local.log quadratic-local.log
python3 midpoint.py
~~~

The scan prints each record/tie during computation, so definitive
counting applies only to records at the final optimum and only after
both search executables return success. The counting script checks
consistency of the textual receipts and reconstructs the continuation
from their reported profiles. A fabricated receipt can pass this
consistency check. To rerun both searches instead of consuming existing
logs, use `python3 replay.py 31 /path/to/new-output` or substitute `32`.
[Source-level audit](CERTIFICATE_AUDIT.md)

### Priority and limitations

The November 2026 primary account by Blackburn identifies the
known exact binary range as extending through length 29.
The published 2024 table's length-30 line was incomplete and its
restricted-search result merely reaches an existing lower bound.
The mathematical construction and its count therefore do not
constitute novelty at 31. Searches for the numeric value and for
“length 31” with “non-overlapping,” “cross-bifix-free,” and
“Stanovnik” located no published unrestricted upper bound or
enumeration at this length. General Levenshtein gives
\(25,903,294\) after taking the integer floor, and Blackburn’s
fixed-alphabet asymptotic statement does not give this sharp
finite threshold. Recent large-alphabet Blackburn-conjecture results
have a different quantifier and do not cover this instance.
This is negative evidence from the checked public sources, with
priority still provisional. [Blackburn, November 2026](https://arxiv.org/html/2611.21913v2) ·
[Stanovnik dissertation](https://hdl.handle.net/20.500.12556/RUL-175231) ·
[Large-alphabet theorem](https://arxiv.org/abs/2611.28776)

## Length 32

Two exact scans give the unrestricted binary maximum **28,074,040**.
The same published run-four construction counts compositions of 27
into parts of size at most four and attains the bound. The direct
midpoint scan exhausted 309,592,049 nodes in 185.59 seconds. The
incremental quadratic scan exhausted 308,811,243 nodes in 119.14 seconds.
The earlier capped pilot is superseded by these complete runs.
[Direct replay](exact32.log) · [Quadratic replay](quadratic32-extended.log)

Both scans retain the same unique swap-normalized midpoint profile,
with four initial ones followed by zeros. Every split before degree 31
is forced once the first-letter orientation and one of the two swapped
profiles are fixed. At degree 31 the two multipliers tie, so each of
14,564,533 available words may be assigned independently. The midpoint
has 773 words, which excludes the only exceptional duplicate
representation in Proposition 9. There are therefore exactly
**\(2^{14,564,535}\)** distinct attaining codes on the labelled alphabet.
[Counting replay](count32.log) · [Representation criterion](https://doi.org/10.1007/s10623-023-01344-z)

~~~sh
clang++ -O3 -Wall -Wextra -Werror -std=c++17 -DCODE_LENGTH=32 extension_scan.cpp -o /tmp/no-direct32
clang++ -O3 -Wall -Wextra -Werror -std=c++17 -DCODE_LENGTH=32 quadratic_scan.cpp -o /tmp/no-quadratic32
/tmp/no-direct32 800000000 300 > direct32-local.log
/tmp/no-quadratic32 600000000 210 > quadratic32-local.log
python3 count_extension.py 32 28074040 direct32-local.log quadratic32-local.log
~~~

Public-source searches for the exact value and for the length-32 binary
parameter located no prior unrestricted certification. The general
Levenshtein bound at length 32 is 50,161,794, and Blackburn's newer bound
is asymptotic. Publication priority remains provisional.
[2024 computational table](https://doi.org/10.1007/s10623-023-01344-z) ·
[Blackburn, November 2026](https://arxiv.org/html/2611.21913v2)

## One split earlier, exact conditional optimum for every alphabet size

Let \(n=2m\) or \(2m+1\) and fix the prefix through \(d=m-1\);
\(m\ge2\). Write \(x=l_m\), \(S=B_m\), and \(r_m=S-x\).
All pairs with both lengths exceeding \(d\) and sum at most \(n\)
are \((m,m)\), and, when \(n\) is odd, the two orders of
\((m,m+1)\). Eliminate lengths above the special ones
(\(m\) when even, \(m+1\) when odd) in descending order;
each of those free lengths appears only linearly with a fixed-part
coefficient. This uses the same exact descending elimination as in
the known one-sided tail, with each contribution from a retained
special split left in the polynomial. Let \(K\) be the resulting
constant, and \(L_i,R_i\) the coefficients of the linear terms for
special split \(i\).

If \(n=2m\), the resulting exact objective is
\[
 K+L_mx+R_m(S-x)+x(S-x).
\]
Its integer maximum lies at a nearest integer to its clipped vertex.
In particular at most two midpoint sizes can attain the optimum.

If \(n=2m+1\), the free diagonal occurs at length \(2m\) with
multiplier \(g_{2m}=\max(l_1,r_1)\), since \(2m\) lies one step below
the objective at degree \(n\). The mixed pair \((m,m+1)\) occurs in
the objective itself. Meanwhile the available size at degree \(m+1\)
is
\[
 T(x)=B_{m+1}+l_1(S-x)+r_1x .
\]
The objective after also eliminating the split at \(m+1\) is
\[
 K+L_mx+R_m(S-x)+g_{2m}\,x(S-x)
     + T(x)\max\{L_{m+1}+S-x,\ R_{m+1}+x\}.
\]
Since \(T(x)\ge0\), this is exactly the maximum of two quadratic
polynomials. Their quadratic coefficients are
\(-g_{2m}\pm(r_1-l_1)\), both bounded above by
\(-\min(l_1,r_1)<0\). It therefore suffices to check the one or two
nearest integers for each clipped vertex, at most four candidates
in total. Equality is attainable by the maximizing side for each
eliminated split in increasing degree, with ties free. This reduces
the search and counting burden without assuming a one-sided midpoint.
It is a theorem about a *fixed* prefix rather than a closed formula
for the global optimum.

The [independent scalar implementation](midpoint.py) matched complete
midpoint enumeration in 644 cases including alphabet sizes 2, 3 and 4
and both parities. The midpoint theorem and length-31 computation are separate from
the length-30 release. Priority of this one-step extension
has not been exhaustively audited. [Earlier tail theorem](https://doi.org/10.1007/s10623-023-01344-z#Sec13)

## Structure of the arbitrary penultimate split

Here is a sign criterion for a larger class of binary problems. Let
\(h=\lfloor n/2\rfloor\), fix a marker run \(r\ge2\) with \(h\ge r+1\),
and fix the prefix through \(h\) to
\[
 r_1=\cdots=r_r=1,\qquad r_{r+1}=\cdots=r_h=0 ,
\]
with \(l_1=1\) and all other left counts given by feasibility. Write
\(F_j\) for the number of compositions of \(j\) into parts \(1,\ldots,r\)
and put \(F_0=1\). The all-left choice through level \(n-1\)
has size \(F_{n-r-1}\). For \(1\le t\le n-h-1\) define
\[
 \Delta_t=F_t-F_{t-1}
   -\sum_{j=0}^{t-r-1} F_j F_{t-r-1-j},
\]
taking an empty sum to be zero. The all-left continuation is
conditionally optimal exactly when every \(\Delta_t\ge0\) in this
range. When only \(\Delta_1=0\), the unique continuation up to the
penultimate split is all-left, and it yields exactly
\(2^{F_{n-r-2}}\) distinct codes for that fixed marker profile and
binary first-letter orientation.

To see this, run the descending continuation with the *prescribed*
all-left choices. At length \(i=n-t\) the chosen coefficient is
\(\sum_{j=1}^{\min(t,r)}F_{t-j}=F_t\), by induction from the objective.
The alternative right coefficient is
\(F_{t-1}+\sum_{j=0}^{t-r-1}F_j F_{t-r-1-j}\):
the \(j=1\) fixed left entry contributes \(F_{t-1}\), the other
nonzero fixed left entries are \(l_j=F_{j-r-1}\) for \(j>r\).
Consequently the linear optimal continuation agrees with all-left
if these differences are all nonnegative. Conversely a negative
difference permits a strict improvement by sending the entire
available set at that length to the right, retaining the prescribed
choices at all other free lengths. The change in the objective is
\(-\Delta_t\) multiplied by the positive size then available.
The coefficient loss identity gives uniqueness when differences
are strict. The size of the penultimate set under the prescribed
layout is \(F_{n-r-2}\). Every available word there gives the two
choices \(w1\) or \(0w\); the leading zero run distinguishes those
types, and the fixed shorter-split words overlap neither type
because they begin in \(0^r1\) and end in \(01\).
This explains the exponential power in the length-30 and
length-31 enumerations independently of their numerical traversals.

In particular for \(r=4\), \(\Delta_t>0\) at \(2\le t\le25\)
and \(\Delta_{26}=-205148\). This conditional theorem includes
both \(n=30,31\); at \(n=53\), the first permitted negative index
exhibits an improving continuation of the *fixed run-four*
prefix. That is not a comparison with the best marker length
or the global optimum. [Exact sign and continuation controls](marker-tail-controls.log)

The sign criterion also gives an explicit eventual failure statement
for every fixed run length \(r\). Let \(\lambda>1\) be determined by
\(\sum_{j=1}^r\lambda^{-j}=1\); put
\[
 c=\min_{0\le j<r}F_j/\lambda^j,\qquad
 C=\max_{0\le j<r}F_j/\lambda^j.
\]
The recurrence for \(F_t/\lambda^t\) expresses each subsequent value
as a convex combination of the previous \(r\). Hence all values lie
in \([c,C]\). For \(t>r\) this bounds the convolution below by
\((t-r)c^2\lambda^{t-r-1}\) while \(F_t\le C\lambda^t\).
Thus \(\Delta_t<0\) whenever \(t-r>C\lambda^{r+1}/c^2\).
As soon as such a deficit lies within \(1\le t\le n-h-1\), the
prescribed all-left completion is improvable by changing just one
level. This holds for every fixed \(r\), without further searches.

## Bounded length-32 pilot

The first quadratic pass used a 130,000,000-prefix limit and a
65-second elapsed limit. It hit the prefix cap in 47.46 wall seconds
without establishing an unrestricted upper bound. The incumbent
\(28,074,040\) is the run-marker lower bound. A separate longer capped
replay can be recorded independently. [Pilot log](quadratic32.log)
