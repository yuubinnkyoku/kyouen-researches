#!/usr/bin/env python3
"""Verify base_clauses+cnf_for_d == clauses_for_pair on sample k values."""
from __future__ import annotations
import hashlib, json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from lib import base_clauses, cnf_for_d
from parabola_half_bound import clauses_for_pair
from w62_compact_scan import EDGES, load_edges_compact

def digest(cls):
    h = hashlib.sha256()
    for c in sorted(cls):
        h.update((" ".join(map(str, c)) + "\n").encode())
    return h.hexdigest()

out = {}
for spec in sys.argv[1].split(","):
    p, k = (int(x) for x in spec.split(":"))
    h = (p - 1) // 2; d = h - k
    edges = load_edges_compact(EDGES[p])
    t0 = time.time(); base = base_clauses(p, edges); tb = round(time.time()-t0,2)
    t0 = time.time(); fast = cnf_for_d(base, d); tf = round(time.time()-t0,2)
    t0 = time.time(); full = clauses_for_pair(p, edges, d); tu = round(time.time()-t0,2)
    same = set(full) == set(fast) and len(full) == len(fast)
    out[spec] = {"p":p,"k":k,"d":d,"n_full":len(full),"n_fast":len(fast),
                 "identical":same,"sha256_full":digest(full),"sha256_fast":digest(fast),
                 "base_seconds":tb,"fast_seconds":tf,"full_seconds":tu}
    print(f"p={p} k={k} n={len(full)}/{len(fast)} identical={same} base={tb}s fast={tf}s full={tu}s", flush=True)
target = HERE.parent / "cross-prime-k-window-20261118/output/w62_fast_clause_equivalence.json"
target.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
