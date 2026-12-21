"""Scan the evidence directories created for the current K1473 and pull the key
numbers referenced by its new sections."""
from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, ".."))

WANT = ["4950000", "4,950,000", "1650000", "1,650,000", "10880977", "10,880,977",
        "17930", "17,930", "520", "24700", "24,700", "21580", "21,580",
        "130000", "650000", "390000", "90000", "270000", "1950000", "1170000",
        "780000", "105641", "5700", "43", "93", "128", "100"]


def walk(node, prefix, rows, depth=0):
    if depth > 6:
        return
    if isinstance(node, dict):
        for k, v in node.items():
            walk(v, f"{prefix}.{k}" if prefix else str(k), rows, depth + 1)
    elif isinstance(node, list):
        rows.append((prefix, f"<list len={len(node)}>"))
    else:
        rows.append((prefix, node))


for d in sorted(os.listdir(BASE)):
    full = os.path.join(BASE, d)
    if not os.path.isdir(full) or not d.startswith("independent"):
        continue
    print("=" * 100)
    print("DIR", d, "files:", sorted(os.listdir(full))[:12])
    for fn in ("result.json", "counts.json", "orbits.json", "summary.json"):
        p = os.path.join(full, fn)
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        rows: list[tuple[str, object]] = []
        walk(data, "", rows)
        print(f"  --- {fn} ({len(rows)} leaves) ---")
        for k, v in rows:
            s = str(v)
            if any(w in s for w in WANT) or any(w in k for w in
                                                ("total", "count", "nodes", "classes",
                                                 "orbits", "partition", "billions")):
                print(f"    {k} = {s[:150]}")
