"""Compactly summarise the JSON artifacts listed in the audit brief (read-only).

Prints every scalar leaf (dicts flattened to dotted keys, lists truncated) so the
auditor can locate the exact evidence path for each numeric claim.
"""
from __future__ import annotations

import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))

FILES = [
    "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_planes/result.json",
    "research/experiments/cis-constant-intersection-20261201/independent_theory/theory_check.json",
    "research/experiments/w35-2ovoid-20261201/independent_lit/lit.json",
]

MAXSTR = 160


def walk(node, prefix, out, depth=0):
    if depth > 7:
        out.append(f"{prefix} = <depth-limit {type(node).__name__}>")
        return
    if isinstance(node, dict):
        for k, v in node.items():
            walk(v, f"{prefix}.{k}" if prefix else str(k), out, depth + 1)
    elif isinstance(node, (list, tuple)):
        if len(node) <= 12 and all(not isinstance(x, (dict, list)) for x in node):
            out.append(f"{prefix} = {node!r}")
        else:
            first = repr(node[0]) if node else "None"
            out.append(f"{prefix} = <list len={len(node)} first={first}>")
    else:
        s = repr(node)
        if len(s) > MAXSTR:
            s = s[:MAXSTR] + "...<trunc>"
        out.append(f"{prefix} = {s}")


def main() -> None:
    for rel in FILES:
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        print("=" * 100)
        print(f"FILE {rel}  ({'MISSING' if not os.path.exists(path) else str(os.path.getsize(path)) + ' bytes'})")
        if not os.path.exists(path):
            continue
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        out: list[str] = []
        walk(data, "", out)
        for line in out:
            print("  " + line)


if __name__ == "__main__":
    main()
