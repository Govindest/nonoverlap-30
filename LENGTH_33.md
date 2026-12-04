# Length 33 extension · v1.2.0 candidate

The exact maximum is 54,114,452. The direct and quadratic exact integer
traversals exhausted 2,981,665,673 and 2,287,655,803 nodes respectively.
Both recover the same canonical maximizing prefix. The existing
representation criterion and unique terminal tie give exactly
2^28,074,042 attaining codes on the labelled binary alphabet.

The unrestricted profile reduction uses published work, including
the midpoint and representation results cited in the manuscript.
The contribution here is the exhaustive certification and census at
length 33. Priority remains provisionally assessed. Substantive AI work
contributed to mathematical reasoning, search construction, verification
and drafting. Independent implementations are not human peer review.

Run `python3 extension/replay.py 33 /path/to/new-dir` for a clean
dual replay. It demands successful exhaustive exits and checks the exact
counts. Existing raw transcripts are in `extension/exact33.log` and
`extension/quadratic33.log`. Length 34 remains outside this package.
