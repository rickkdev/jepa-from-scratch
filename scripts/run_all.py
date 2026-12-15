#!/usr/bin/env python3
"""Execute all 10 JEPA-from-scratch notebooks in order and verify zero errors."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

NOTEBOOKS_DIR = Path(__file__).resolve().parent.parent / "notebooks"


def run_notebook(path: Path, inplace: bool = False, timeout: int = 300) -> float:
    t0 = time.perf_counter()
    nb = nbformat.read(path, as_version=4)
    client = NotebookClient(
        nb,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": str(path.parent)}},
    )
    client.execute()
    if inplace:
        nbformat.write(nb, path)
    return time.perf_counter() - t0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--inplace",
        action="store_true",
        help="Write executed outputs back into each .ipynb file.",
    )
    parser.add_argument(
        "--only",
        nargs="*",
        help="Optional substring filters (e.g. --only 01 02).",
    )
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    notebooks = sorted(NOTEBOOKS_DIR.glob("*.ipynb"))
    if args.only:
        notebooks = [p for p in notebooks if any(f in p.name for f in args.only)]

    if not notebooks:
        print("No notebooks found.", file=sys.stderr)
        return 1

    total = 0.0
    for path in notebooks:
        print(f"Running {path.name} ... ", end="", flush=True)
        elapsed = run_notebook(path, inplace=args.inplace, timeout=args.timeout)
        total += elapsed
        print(f"OK ({elapsed:.1f}s)")

    print(f"\nAll {len(notebooks)} notebooks passed in {total:.1f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
