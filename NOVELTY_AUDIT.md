# Priority audit for the length-30 binary upper bound

**December 3, 2026.** No earlier result proving the matching upper bound was located in the public sources checked. The strongest positive evidence is three independent records of the prior boundary: the 2024 exact-computation paper, Stanovnik’s 2025 dissertation, and Blackburn’s November 2026 survey of exact binary values. The result is a provisional new exact upper bound. The same construction size was already known.

The [adversarial follow-up](HOSTILE_NOVELTY_AUDIT.md) tests the apparent counterclaims in the 2014 and 2024 papers, evaluates the finite analytical alternatives exactly, and records the known midpoint and counting reductions.

## Chronological evidence

| Primary source | What it establishes |
|---|---|
| [Chee, Kiah, Purkayastha & Wang, 2013, Section III-A and Table I](https://ymchee66.github.io/home/PDF/crossbifixjournal.pdf#page=4) | Reports the marker construction’s length-30 count of 7,555,935 for run parameter 4. The explicit unrestricted maximum computation only goes through length 16. The expression “maximal size” in the Table I explanation means the best within that construction over its parameter, as its column headings and text specify. |
| [Fimmel et al., 2019](https://hal.science/hal-02376793) and [Stanovnik, Moškon & Mraz, 2024, Proposition 10 and Table 2](https://doi.org/10.1007/s10623-023-01344-z) | The former introduces the split construction, and the latter gives the exact integer optimization framework. Table 2 has exact binary entries through length 29, then lists only the bound of at least 7,555,935 at length 30, marked by an asterisk for incomplete computation. [Open-access full paper, Table 2](https://d-nb.info/1324183985/34#page=23). |
| [Authors’ supplementary repository](https://github.com/magdevska/nono-codes/tree/d71b2a10c764bdd86b3a2754bf819c20927a3d18) | The author-maintained code and accompanying `results/optimal_solutions.pdf` were inspected at the pinned HEAD. No matching certificate for binary length 30 was found. |
| [Stanovnik dissertation, 2025, Table 5.2, p. 104 and §10](https://hdl.handle.net/20.500.12556/RUL-175231) | The full PDF, accessed via the institutional repository, lists 7,555,935 with an asterisk at length 30. Its caption marks the exact value as undetermined. The conclusion says the binary exhaustive computation stalled past length 29 on a 128-core cluster node. This rules out interpreting the table’s displayed zero construction gap as an established exact optimum. |
| [Blackburn, updated November 2026, §1 and Theorem 1](https://arxiv.org/html/2611.21913v2#S1) | Explicitly records that unrestricted exact binary computations extend to length 29. The new leading asymptotic upper term for fixed alphabet and growing length has an unspecified remainder at 30, so it does not establish the finite optimum. |
| [Chee, November 2026, Theorem I.1](https://arxiv.org/html/2611.28776v2#S1.SS2) and [Wu & Peng, November 2026](https://hexagonmath.org/pdf/2611.01321v1) | Solve or narrow different questions about sufficiently large alphabet size at fixed length, including the latter paper’s disproof of the Stanovnik–Moškon–Mraz structural conjecture. Wu and Peng determine fixed lengths 5 and 6 across alphabet sizes. Neither verifies the binary length-30 upper bound. |
| [Stanovnik, Moškon & Mraz, restrictions paper](https://doi.org/10.1007/s40314-024-03055-0), [Stanovnik, partial-overlap restrictions](https://arxiv.org/abs/2411.02899), and [Zakharov, bipartite overlap bound](https://arxiv.org/html/2602.20143) | The first two impose balance, run-length, or forbidden-overlap-range conditions. The last gives a density-product bound for two families, with full-length coincidences prohibited as well. None gives the unrestricted binary length-30 sharp upper bound. |

For comparison, the general Levenshtein upper bound alone gives
`floor(2**30 * 29**29 / 30**30) = 13,390,727`, by exact integer division.
Combining Blackburn’s Lemmas 7–8 and inequality (15), the bound for $d=16$ is $2^{29}(\lambda_{17}+2\lambda_{14}\lambda_{16}+\lambda_{15}^2)$, whose exact floor is 13,012,208, with $\lambda_j=(j-1)^{j-1}/j^j$. Neither bound reaches the required precision.

## Search coverage

Searches included the exact decimal in comma-separated and unpunctuated forms, length 30 and $S(2,30)$, plus “non-overlapping,” “cross-bifix-free,” “strongly regular,” “strong comma-free,” and “mutually uncorrelated” under fixed-length, binary, maximum, and exact upper-bound variants. Search hits associated with the published construction and the tetranacci sequence are lower-bound counts rather than universal exclusion certificates. [OEIS A000078](https://oeis.org/A000078/list)

The 12 indexed forward citations of the 2024 source at [OpenAlex](https://api.openalex.org/works?filter=cites%3AW4390672298&per_page=100) were screened by title, scope, and theorem or abstract against their primary papers. The included JSON records the query result. The citation set contains asymptotic and structural bounds, word-period sets, sparse rulers, and constrained, non-expandable, variable-length, or alphabet-threshold code results. None was located with a matching finite exclusion. Targeted searches in arXiv, Hexagon/aiXiv, TheoremDB, GitHub, and Unsolved Science returned no matching upper proof. The closest TheoremDB entry concerns exact binary length 11.

Unpublished results and records missed by public search indexing remain possible. The manuscript identifies the result by its exact statement and evidence and describes priority conditionally.
