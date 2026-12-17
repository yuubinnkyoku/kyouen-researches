#!/usr/bin/env python3
"""W62: check that the compact edge container gives the identical clause set.

For each (p, k) pair: build the CNF once from the full list-of-tuples loader
(w62_k1_scan.load_edges) and once from the flat array loader
(w62_compact_scan.load_edges_compact), compare the two clause sets as sorted
tuples and record a sha256 of the sorted clause list.

Usage: w62_compare_clauses.py <p>:<k>[,<p>:<k>...]
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from parabola_half_bound import clauses_for_pair  # noqa: E402
from w62_compact_scan import EDGES, load_edges_compact  # noqa: E402
from w62_k1_scan import load_edges  # noqa: E402


def digest(cls) -> str:
    h = hashlib.sha256()
    for c in sorted(cls):
        h.update((" ".join(map(str, c)) + "\n").encode())
    return h.hexdigest()


def main() -> int:
    out = {}
    for spec in sys.argv[1].split(","):
        p, k = (int(x) for x in spec.split(":"))
        h = (p - 1) // 2
        d = h - k
        t0 = time.time()
        full = clauses_for_pair(p, load_edges(EDGES[p]), d)
        t_full = round(time.time() - t0, 2)
        t0 = time.time()
        compact = clauses_for_pair(p, load_edges_compact(EDGES[p]), d)
        t_compact = round(time.time() - t0, 2)
        # clauses_for_pair already returns tuple(set(...)); compare as sets.
        same = set(full) == set(compact) and len(full) == len(compact)
        out[spec] = {"p": p, "k": k, "d": d,
                     "n_full": len(full), "n_compact": len(compact),
                     "identical": same,
                     "sha256_full": digest(full),
                     "sha256_compact": digest(compact),
                     "full_seconds": t_full, "compact_seconds": t_compact}
        print(f"p={p} k={k} n={len(full)}/{len(compact)} identical={same} "
              f"full={t_full}s compact={t_compact}s", flush=True)
    target = HERE.parent / "cross-prime-k-window-20261118/output/w62_clause_equivalence.json"
    target.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
