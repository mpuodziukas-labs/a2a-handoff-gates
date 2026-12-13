#!/usr/bin/env python3
"""Run a command in a scratch copy of the repo so it cannot rewrite tracked proof files. Usage: scratch.py CMD [ARGS...]"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) < 2:
        sys.stderr.write("usage: scratch.py CMD [ARGS...]\n")
        return 2
    with tempfile.TemporaryDirectory() as t:
        dst = pathlib.Path(t) / "r"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
        return subprocess.run(sys.argv[1:], cwd=dst).returncode


if __name__ == "__main__":
    sys.exit(main())
