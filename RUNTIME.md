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
