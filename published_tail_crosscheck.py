#!/usr/bin/env python3
"""Optional midpoint comparison with an existing checkout of SMM's code."""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_REVISION = "d71b2a10c764bdd86b3a2754bf819c20927a3d18"
EXPECTED_RECEIPT = "agreement at 59060 midpoint profiles"

MIDPOINT_CHECK = r'''
    Count compared = 0;

    void compare_with_published_half(Count expected) {
        std::array<uint128_t, length> l{}, r{};
        std::array<int128_t, length> signs{}, sides{};
        std::array<int128_t*, 2> conditions{signs.data(), sides.data()};
        std::array<std::array<int128_t, half>, half> triangle{};
        std::array<int128_t*, half> parameters{};
        for (int i = 0; i < half; ++i) {
            l[i] = left[i + 1];
            r[i] = right[i + 1];
            triangle[i][i] = 1;
            parameters[i] = triangle[i].data();
        }
        for (int i = 0; i < half; ++i) {
            compute_conditions(l.data(), r.data(), conditions.data(), parameters.data(), i, length);
        }
        for (int i = half; i < length - 1; ++i) {
            uint128_t available = compute_max_cardinality(l.data(), r.data(), i);
            if (signs[i] > 0) {
                l[i] = available;
            } else {
                r[i] = available;
            }
        }
        if (compute_max_cardinality(l.data(), r.data(), length - 1) != expected) {
            throw std::runtime_error("published second-half evaluator disagreed");
        }
        ++compared;
    }

'''


def insert_once(source, target, replacement):
    if source.count(target) != 1:
        raise RuntimeError(f"expected one matching source fragment: {target!r}")
    return source.replace(target, replacement, 1)


def main(upstream):
    actual = subprocess.check_output(
        ["git", "-C", str(upstream), "rev-parse", "HEAD"], text=True,
    ).strip()
    if actual != EXPECTED_REVISION:
        raise SystemExit(f"expected upstream revision {EXPECTED_REVISION}, got {actual}")
    subprocess.run(
        ["git", "-C", str(upstream), "diff", "--quiet", "HEAD", "--",
         "common_functions.c", "common_functions.h"], check=True,
    )

    source = (ROOT / "independent_verifier.cpp").read_text()
    source = insert_once(source, "#include <stdexcept>",
                         '#include <stdexcept>\nextern "C" {\n#include "common_functions.h"\n}')
    source = insert_once(source, "    void visit(int d) {",
                         MIDPOINT_CHECK + "    void visit(int d) {")
    source = insert_once(source, "        const Count ceiling = bound(d);",
                         "        const Count ceiling = bound(d);\n"
                         "        if (d == half) compare_with_published_half(ceiling);")
    source = insert_once(source, '    std::cout << "All integer profiles',
                         '    std::cout << "agreement at " << search.compared'
                         ' << " midpoint profiles\\n";\n    std::cout << "All integer profiles')

    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        compare = work / "compare.cpp"
        compare.write_text(source)
        obj = work / "prior.o"
        exe = work / "crosscheck"
        subprocess.run(["cc", "-O3", "-c", str(upstream / "common_functions.c"),
                        "-o", str(obj)], check=True)
        subprocess.run(["g++", "-O3", "-std=c++17", "-I", str(upstream),
                        str(compare), str(obj), "-o", str(exe)], check=True)
        replay = subprocess.check_output([str(exe)], text=True)
    if EXPECTED_RECEIPT not in replay:
        raise SystemExit("midpoint comparison did not cover the expected traversal")
    print(f"Prior C routines: magdevska/nono-codes {EXPECTED_REVISION}")
    print(replay, end="")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: published_tail_crosscheck.py /path/to/prior/nono-codes")
    main(Path(sys.argv[1]).resolve())
