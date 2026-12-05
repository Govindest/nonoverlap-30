# Exact binary non-overlapping codes of lengths 30–32

The table uses the full proper-overlap prohibition, including overlaps between a word and itself. The established marker construction supplies each lower bound. Independent exact traversals certify the unrestricted maxima and determine the profiles used to count attaining sets on the labelled alphabet.

| Length | Maximum | Number attaining |
| ---: | ---: | ---: |
| 30 | 7,555,935 | $2^{3,919,946}$ |
| 31 | 14,564,533 | $2^{7,555,937}$ |
| 32 | 28,074,040 | $2^{14,564,535}$ |

- [Proof manuscript](manuscript.pdf) and [LaTeX source](manuscript.tex)
- [Primary-source priority audit](NOVELTY_AUDIT.md)
- [Adversarial priority, prior algorithms and significance audit](HOSTILE_NOVELTY_AUDIT.md)

## Reproduce

For lengths 31 and 32, see the [complete replay commands and bounds proof](extension/FOLLOW_UP.md) and the [enumeration and continuation tests](extension/ENUMERATION_STRUCTURE.md). The following commands check length 30.

Use Python 3.9 or newer and a C++17 GCC or Clang compiler available as `g++`. The verifier runs without third-party Python dependencies or downloads.

```sh
python3 verify.py
python3 strict_replay.py
python3 review_checks.py
python3 extremizer_count.py
python3 prior_bounds.py
g++ -O3 -Wall -Wextra -Werror -std=c++17 independent_verifier.cpp -o /tmp/nonoverlap30-independent
/tmp/nonoverlap30-independent
```

The first command compiles the exact integer search, reconstructs the lower bound, exhausts all 107,924 surviving first-stage prefixes to half depth, and checks that the upper bound matches the lower bound with no unscanned prefix. The second reruns the search retaining ties and prints two maximizing early count profiles. The third checks the explicit witness in exact arithmetic, exhausts short words as a control for the split representation, and independently checks the late optima for the two tied profiles. The standalone C++ verifier independently traverses the integer tree in increasing order, recomputes every residual by convolution, and rejects if a half-depth prefix remains unresolved. Its visit and cut counts agree with the first verifier from depth 10 onward. A profile specifies partition sizes. Many distinct word-level codes may have one profile.

The proof explains the coverage of the search and why each discarded subtree has a valid ceiling. The supplied programs independently recreate the lower construction and use checked unsigned arithmetic for the upper traversal. Logs are reproducibility receipts rather than inputs to the verifier. The computation has no Lean certificate.

The extremizer-count command compiles the independent search in tie-retaining mode and checks the two exact profiles, continuation signs and the cardinality of the final freely partitioned set. The final formula uses the injectivity criterion in Stanovnik, Moškon and Mraz's Propositions 9 and 11. The rational-bound command evaluates the applicable published comparisons. Both commands are offline.

An optional comparison uses a separate checkout of the published `magdevska/nono-codes` repository at the revision stated in [the audit](HOSTILE_NOVELTY_AUDIT.md). Run `python3 published_tail_crosscheck.py /path/to/checkout` to compile the upstream routines locally and compare every reached midpoint. The offline certificate requires no upstream files.

## Attribution

The lower code is the classical marker construction in the orientation of Chee, Kiah, Purkayastha, and Wang. Fimmel, Michel, Pirot, Sereni, and Strüngmann developed the underlying partition construction. Stanovnik, Moškon, and Mraz established the integer split program, exact one-sided continuation beyond the midpoint, and the distinct-code counting criterion used here. The pre-midpoint pruning computation, local cross-checks, and manuscript in this package received substantive OpenAI Codex contributions. MathLab prepared the package at Govind Ramanan’s direction. Attribution of human authorship and review remains pending.

## Runtime and reproducibility

See [runtime receipt](RUNTIME.md) for measured local verification times.
Wall time depends on hardware and compiler. Verify source and receipt
integrity with `shasum -a 256 -c SHA256SUMS`.

## Length 33 extension

[Verified length 33 result and replay instructions](LENGTH_33.md).

## Length 34 extension

[Exact result, coverage proof, and replay archive](LENGTH_34.md).
