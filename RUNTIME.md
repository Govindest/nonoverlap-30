# Runtime receipt

Measured one run per command on Darwin 25.6.0 (arm64).
Python 3.14.6. Compiler `Apple clang version 21.0.0 (clang-2100.1.1.101)`. Times include child
processes and any compilation. The memory column is peak child RSS observed
through each row, in bytes on macOS. All four commands exited successfully.

| Command | Elapsed seconds | Cumulative child peak RSS |
| --- | ---: | ---: |
| `python3 verify.py` | 9.65 | 127,549,440 |
| `python3 extremizer_count.py` | 9.60 | 127,549,440 |
| `python3 review_checks.py` | 2.71 | 127,549,440 |
| `python3 prior_bounds.py` | 0.04 | 127,549,440 |
# Lengths 31 and 32

The direct and quadratic replays took 23.68 and 20.99 seconds at
length 31, and 185.59 and 119.14 seconds at length 32. The runs used
Apple clang 21.0.0 on Darwin arm64 under variable background load.
The recorded times exclude compilation and are not platform limits.
[Receipts and commands](extension/FOLLOW_UP.md)

# Length 33

The direct and quadratic traversals visited 2,981,665,673 and
2,287,655,803 nodes respectively. The length-33 replay uses a
4,000,000,000-node ceiling per implementation and a two-hour wall
limit per executable. An incomplete run fails rather than certifying
an upper bound.
