#!/usr/bin/env python3
"""Build both implementations offline, demand exhaustion, and check the count."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


def replay(length, out):
    sources = Path(__file__).resolve().parent
    optimum = {31: 14_564_533, 32: 28_074_040, 33: 54_114_452}[length]
    out.mkdir(parents=True, exist_ok=True)
    logs = []
    with tempfile.TemporaryDirectory(prefix="nonoverlap-replay-") as work:
        for variant, source in (("direct", "extension_scan.cpp"),
                                ("quadratic", "quadratic_scan.cpp")):
            exe = Path(work) / variant
            log = out / f"{variant}{length}.log"
            subprocess.run(["g++", "-O3", "-Wall", "-Wextra", "-Werror", "-std=c++17",
                            f"-DCODE_LENGTH={length}", str(sources / source), "-o", str(exe)],
                           check=True)
            with log.open("x") as handle:
                limits = ("4000000000", "7200") if length == 33 else ("800000000", "1200")
                subprocess.run([str(exe), *limits], check=True, stdout=handle)
            logs.append(str(log))
    subprocess.run([sys.executable, str(sources / "count_extension.py"), str(length),
                    str(optimum), *logs], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", choices=(31, 32, 33), type=int)
    parser.add_argument("out", type=Path, help="Directory for newly generated logs")
    args = parser.parse_args()
    replay(args.length, args.out)
