#!/usr/bin/env python3
"""Collect VISIT masks from engine TSVs, optionally emit a seeds file.

Usage: collect_visits.py OUT_SEEDS [--maxE 24] file1.tsv [file2.tsv ...]
"""
import sys
from pathlib import Path


def main():
    args = sys.argv[1:]
    out = args.pop(0)
    maxE = 24
    if args and args[0] == "--maxE":
        args.pop(0)
        maxE = int(args.pop(0))
    seen = {}
    order = []
    for fn in args:
        if not Path(fn).exists():
            continue
        for ln in Path(fn).read_text(encoding="utf-8", errors="replace").splitlines():
            if not ln.startswith("VISIT\t"):
                continue
            f = ln.split("\t")
            e = int(f[4]); h = f[5]
            if len(h) != 100 or e > maxE:
                continue
            if h not in seen:
                seen[h] = (e, f[2], f[6] if len(f) > 6 else "")
                order.append(h)
    with open(out, "w") as fo:
        for h in order:
            e, task, extra = seen[h]
            fo.write(f"{e}\t{h}\tvisit:{task}:{extra}\n")
    print(f"collected {len(order)} distinct VISIT masks E<={maxE} -> {out}")


if __name__ == "__main__":
    main()
