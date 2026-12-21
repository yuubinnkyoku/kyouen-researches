#!/usr/bin/env python3
"""W70: extend the p-free C1 template core from k=60 to k=64.

Reuses the independent implementation of W63
(`../w63-independent-recompute-omp-20261214/w63_recompute.py`) exactly as
W66/W67/W68/W69 did.  A new prime p=5563 (> p0(64)=5548, p == 3 mod 4) was
chosen for the real-CNF check; its edge list was generated with
`bin/forbidden_edges.exe 5563` into `output/edges_5563.txt`.

Steps (separate logs):
  validate   re-check the W63 reduction against the audited CNF (k=40,41)
  prime      confirm primality of p=5563 and the boundary condition for k=61..64
  extend     k=61..64: minimal width W(k), p0, template UNSAT + DRAT,
             deletion-minimal core, determinant of every core clause
  equality   template==actual on p=2207,2531,2647,3251,3691,4259,4903 (below
             p0(61..64)) and p=5563 (above p0(64)); record divergence
  full       real CNF UNSAT + DRAT at p=5563 for k=61..64
"""
from __future__ import annotations

import gzip
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W63 = HERE.parent / "w63-independent-recompute-omp-20261214"
W67 = HERE.parent / "w67-c1-template-k49-52-omp-20261214"
W68 = HERE.parent / "w68-c1-template-k53-56-omp-20261214"
W69 = HERE.parent / "w69-c1-template-k57-60-omp-20261215"
sys.path.insert(0, str(W63))

from w63_recompute import (  # noqa: E402
    AUDITED, EDGES as W63_EDGES, base_clauses, cnf_for_d,
    drat_verify, exact_det, first_boundary_prime, h_of, is_prime, load_edges,
    minimal_width, mus, no_carry_boundary, realize, solve, template,
    window_from_base,
)

OUT = HERE / "output"
KS = (61, 62, 63, 64)
NEW_P = 5563
EDGES = dict(W63_EDGES)
EDGES[3691] = str(W67 / "output" / "edges_3691.txt")
EDGES[4259] = str(W68 / "output" / "edges_4259.txt")
EDGES[4903] = str(W69 / "output" / "edges_4903.txt")
EDGES[NEW_P] = str(OUT / f"edges_{NEW_P}.txt")
PRIMES = (2207, 2531, 2647, 3251, 3691, 4259, 4903, NEW_P)
BUDGET = 100_000_000


def cmd_validate() -> int:
    p, edges = 2207, load_edges(EDGES[2207])
    base = base_clauses(p, edges)
    report = {"p": p, "edges": len(edges), "base": len(base), "k": {}}
    for k in (40, 41):
        d = h_of(p) - k
        with gzip.open(AUDITED / f"d{d}" / "input.cnf.gz", "rt") as f:
            aud = {tuple(int(x) for x in ln.split()[:-1]) for ln in f
                   if ln[:1] and ln[0] not in "pc"}
        mine = set(cnf_for_d(base, d))
        rec = {"audited": len(aud), "mine": len(mine),
               "only_audited": len(aud - mine), "only_mine": len(mine - aud)}
        report["k"][k] = rec
        print(f"k={k} d={d} audited={len(aud)} mine={len(mine)} "
              f"onlyA={rec['only_audited']} onlyM={rec['only_mine']}")
    OUT.mkdir(exist_ok=True)
    (OUT / "validate.json").write_text(json.dumps(report, indent=1) + "\n")
    return 0


def cmd_prime() -> int:
    s_list = {}
    for k in KS:
        W = minimal_width(k)["W"]
        s = max(k, W)
        p0 = no_carry_boundary(s)
        s_list[k] = {"W": W, "s": s, "p0": p0,
                     "cond_5563": (2 * s + 1) ** 2 < 3 * NEW_P,
                     "boundary_prime": first_boundary_prime(s)}
    rec = {"p": NEW_P, "is_prime": is_prime(NEW_P),
           "mod4": NEW_P % 4, "sqrt_bound": int(NEW_P ** 0.5) + 2,
           "above_p0_64": NEW_P > no_carry_boundary(64),
           "ks": s_list}
    print(json.dumps(rec, indent=1))
    (OUT / "prime.json").write_text(json.dumps(rec, indent=1) + "\n")
    return 0


def cmd_extend() -> int:
    rows = []
    t0 = time.time()
    for k in KS:
        m = minimal_width(k)
        W = m["W"]
        s = max(W, k)
        p0 = no_carry_boundary(s)
        F = template(k, W)
        r = solve(F, want_proof=True)
        rec = {"k": k, "W": W, "clauses": len(F), "vars": m["vars"],
               "status": r["status"], "boundary_height": s, "p0": p0,
               "boundary_prime": first_boundary_prime(s)}
        if r["status"] == "UNSAT":
            rec["drat"] = drat_verify(F, r["proof"])
            C = mus(F)
            rec["core"] = len(C)
            p = first_boundary_prime(s)
            h = h_of(p)
            ok = bad = skip = 0
            for cl in C:
                rr = realize(cl, k, W)
                if rr is None:
                    skip += 1
                    continue
                quad, signs = rr
                us = [w if sg > 0 else -1 - w for w, sg in zip(quad, signs)]
                ts = [h + 1 + u for u in us]
                if exact_det(ts, p) == 0:
                    ok += 1
                else:
                    bad += 1
            rec.update(det_ok=ok, det_bad=bad, det_skip=skip, det_prime=p)
        rows.append(rec)
        print(json.dumps(rec), flush=True)
    OUT.mkdir(exist_ok=True)
    (OUT / "extend.json").write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{time.time()-t0:.1f}s")
    return 0


def cmd_equality() -> int:
    out = []
    for p in PRIMES:
        h = h_of(p)
        base = base_clauses(p, load_edges(EDGES[p]))
        for k in KS:
            W = minimal_width(k)["W"]
            d = h - k
            A = window_from_base(base, h, d, W)
            M = template(k, W)
            s = max(W, k)
            nc = (2 * s + 1) ** 2 < 3 * p
            rec = {"p": p, "k": k, "W": W,
                   "p0": no_carry_boundary(s), "no_carry": nc,
                   "equal": A == M, "only_actual": len(A - M),
                   "only_model": len(M - A)}
            out.append(rec)
            print(f"p={p} k={k} W={W} p0={rec['p0']} no_carry={nc} "
                  f"equal={A == M} onlyA={len(A - M)} onlyM={len(M - A)}",
                  flush=True)
    (OUT / "equality.json").write_text(json.dumps(out, indent=1) + "\n")
    return 0


def cmd_full() -> int:
    rows = []
    p = NEW_P
    h = h_of(p)
    base = base_clauses(p, load_edges(EDGES[p]))
    for k in KS:
        d = h - k
        full = set(cnf_for_d(base, d))
        r = solve(full, want_proof=True, budget=BUDGET)
        rec = {"p": p, "k": k, "clauses": len(full),
               "status": r["status"]}
        if r["status"] == "UNSAT":
            rec["drat"] = drat_verify(full, r["proof"])
        rows.append(rec)
        print(json.dumps(rec), flush=True)
    (OUT / "full_drat.json").write_text(json.dumps(rows, indent=1) + "\n")
    return 0


def main() -> int:
    cmds = {"validate": cmd_validate, "prime": cmd_prime,
            "extend": cmd_extend, "equality": cmd_equality, "full": cmd_full}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        print("usage: w70_extend.py {validate|prime|extend|equality|full}")
        return 2
    return cmds[sys.argv[1]]()


if __name__ == "__main__":
    raise SystemExit(main())
