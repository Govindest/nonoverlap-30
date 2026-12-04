# Adversarial priority and significance audit

December 3, 2026. The unrestricted binary length-30 upper bound and the count of attaining codes survived the public-source checks below. The strongest defensible claim is a reproducible exact computation extending the published finite table by one documented open entry. The construction, split model, midpoint optimization, and representation-counting theorem already appear in the literature.

## Apparent defeats of the priority claim

| Candidate prior result | What the source actually certifies |
|---|---|
| Chee–Kiah–Purkayastha–Wang, Table I, prints 7,555,935 at length 30. | The column is the size of the marker construction optimized over its parameter. The text restricts the unrestricted computational check to lengths at most 16. [Paper, Table I and adjacent prose](https://ymchee66.github.io/home/PDF/crossbifixjournal.pdf#page=4) |
| Bajić–Lončar-Turukalo, Table 2, puts 7,555,935 under a column labelled “Optimal”. | The running text describes a comparison of constructions, and labels that column as data from Chee et al. The separate universal upper-bound column gives 18,199,013 at length 30, the floor of the waiting-time variance bound. [Publisher record](https://doi.org/10.1007/s12095-013-0088-8) · [Author's copy, §4 and Table 2](https://www.academia.edu/55951471/A_simple_suboptimal_construction_of_cross_bifix_free_codes) |
| Stanovnik–Moškon–Mraz, §6 opening paragraph, says the binary SQN was solved through length 30. | The specific Table 2 row states that the length-30 exact value was undetermined. The end of §6 explains the restriction of the search to profiles motivated by Conjecture 1. It reached the known construction size, providing no unrestricted upper bound. The thesis repeats the explicit undetermined status. [SMM, §6 and Table 2](https://doi.org/10.1007/s10623-023-01344-z) · [Stanovnik, Table 5.2 and conclusion](https://hdl.handle.net/20.500.12556/RUL-175231) |
| Existing executable and supplemental optimal-solution tables might silently contain the result. | The author repository names the published exact search `compute_sqn.c` and keeps the restricted computation in `sqn_lowerbound.c`. The supplement's binary `SQN(2,n)` table ends at 29, on PDF page 10, before its ternary table. The other two supplemental PDFs cover melting temperatures and restricted Dyck paths. The full public branch history contains no source or text table entry with 7,555,935. The older removed `optimal_solutions.c` literal binary table ends at length 24 in its last revision. A program able to search an instance does not certify that it ran to completion on that instance. [Pinned author repository](https://github.com/magdevska/nono-codes/tree/d71b2a10c764bdd86b3a2754bf819c20927a3d18) · [Removed table's final revision](https://github.com/magdevska/nono-codes/blob/c2e6f54/optimal_solutions.c) |
| Earlier reports or unpublished tables could have circulated. | The university lists Stanovnik's 2022 talk on computing maxima. The public program supplies its title and no numeric result. The recognized 2025 follow-up explicitly marks the instance unresolved. Its supplemental tables and the author's repository were examined. Private tables and unindexed records cannot be ruled out. [2022 program](https://fri.uni-lj.si/upload/Novice/PICACSA22_agenda.pdf#page=1) · [2025 dissertation](https://hdl.handle.net/20.500.12556/RUL-175231) |
| Recent upper-bound or large-alphabet theorems might imply the value. | Blackburn §1 says unrestricted computations extend through 29. The leading asymptotic term has a remainder, and the explicit finite inequalities evaluated below leave a substantial gap. Chee's large-alphabet proof requires either a skewed first split or sufficiently large alphabet. The only binary first split is balanced, and its moderate-code bound is an uncomputed constant. Wu–Peng's threshold theorem concerns large alphabets, with exact small-length results at lengths 5 and 6. The special cases (n\mid q), (n=2,3,4), restricted balance, restricted overlaps, and sparse-ruler lower constructions do not establish the unrestricted binary length-30 upper bound. [Blackburn, §§1 and 3](https://arxiv.org/html/2611.21913v2) · [Chee, §III](https://arxiv.org/html/2611.28776v2) · [Wu–Peng, Theorems 1 and 2](https://hexagonmath.org/pdf/2611.01321v1) · [Sparse-ruler construction](https://doi.org/10.37236/13806) |

The audit searched the exact count with and without punctuation, the parameters $q=2,n=30$, and the names non-overlapping, cross-bifix-free, mutually uncorrelated, and strong comma-free. Searches focused on author records, supplemental files, public repository history, and the prior audit's forward citations. Exact-number hits from generalized Fibonacci sequences confirm construction counts. Wu–Peng's counterexamples disprove SMM Conjecture 1 in general and supply no verdict for its binary length-30 instance. [Prior source table and forward-citation record](NOVELTY_AUDIT.md) · [Wu–Peng](https://hexagonmath.org/pdf/2611.01321v1)

## Finite test of the strongest applicable analytical route

Let $p=|C|/2^{30}$. In the notation of Blackburn's Lemmas 7 and 8,
$2p\le \lambda_{d+1}+[z^{30}]P_d$, where
$\lambda_m=(m-1)^{m-1}/m^m$. To upper-bound the coefficient, pair
the two terms with indices $i<j$ and $i+j=30$:
$a_i b_j+a_j b_i\le(a_i+b_i)(a_j+b_j)$. The diagonal
satisfies $a_{15}b_{15}\le(a_{15}+b_{15})^2/4$.
By SMM Theorem 3, the two parts at level $i\ge2$ together form a
non-overlapping code, so $a_i+b_i\le S(2,i)/2^i$.
At level one the normalized sum is one.

All 29 choices of $d$ are checked by rational arithmetic in
[`prior_bounds.py`](prior_bounds.py). Using Blackburn's `lambda` size
controls gives the integer bound **11,518,390** at $d=21$. Using the
existing exact short maxima instead gives **9,413,216** at $d=26$.
The classical Levenshtein upper bound is **13,390,727**. This is a test
of these explicit consequences of published results. Finer
specializations of their generating-function arguments remain possible.
None of these evaluations implies the sharp value. [Blackburn, Lemmas 7–8](https://arxiv.org/html/2611.21913v2#S3.SS3) · [Exact arithmetic receipt](hostile-bounds.txt)

## Algorithmic credit and independent checks

- SMM Theorem 15, Definition 9, and Appendix A Algorithm 3 establish and implement the optimal one-sided continuation beyond the midpoint. The reverse multiplier recurrence used here is a direct way to evaluate that known exact optimization. Its use as the mixed-term part of a pre-midpoint upper bound drives the current certificate. No priority is claimed for exact continuation, the split model, or using branch search. [SMM, Theorem 15 and Appendix A](https://doi.org/10.1007/s10623-023-01344-z)
- A local build of the author repository's C continuation routines agreed with the reverse multiplier on all **59,060** midpoint prefixes reached by the independent traversal. This cross-check requires the upstream repository and is separate from the offline certificate. The original published exhaustive length-30 program was left unexecuted. [Comparison receipt](published-tail-crosscheck.txt)
- Both full local exact traversals and the small-length structural controls passed after an isolated extraction of the original archive. Both exact search orders retain every tie when run with the strict cut, independently producing two early profiles. The two implementations share the mathematical ceiling, so their agreement checks implementation and coverage rather than supplying independent mathematical relaxations. [Independent verifier](independent_verifier.cpp) · [Strict profile count](extremizer-count.txt)
- The count of **$4\cdot2^{3,919,944}$** distinct attaining sets on the labelled binary alphabet applies SMM Propositions 9 and 11 to the newly exhausted instance. The two normalized profiles are already different below the midpoint. Each has a 401-element midpoint set, ruling out the theorem's exceptional duplicate mechanism, and strictly one-sided levels through 28. Only the last partition is freely chosen. The old theorem supplies the inference from partition counts to distinct codes. [Standalone count verifier](extremizer_count.py) · [Proof manuscript](manuscript.pdf)

## Significance decision

The upper bound closes a named missing entry in a published extremal
coding table, and the exact extremizer count supplies its second missing
column. This is a **computational extension of existing theory** with an
explicit pruning proof, two archived traversals, and a full extremizer
count. The data show no larger code construction, modified asymptotic
constant, general classification theorem, or established algorithmic
priority beyond this certificate. The previous seven entries
$23\le n\le29$ already matched the same family of marker
constructions. Thus confirming the next instance is mathematically
useful and computationally substantive, while the shape of the
answer is unsurprising. A strong standalone computational note is
plausible. A claim of major new extremal theory would be unsupported.
