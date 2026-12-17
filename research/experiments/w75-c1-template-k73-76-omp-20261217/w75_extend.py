#!/usr/bin/env python3
"""W75: extend the p-free C1 template core from k=72 to k=76.

Reuses the independent implementation of W63
(`../w63-independent-recompute-omp-20261214/w63_recompute.py`) exactly as
W66/W67/W68/W69/W70 did.  A new prime p=7823 (> p0(76)=7804, p == 3 mod 4)
was chosen for the real-CNF check; its edge list was generated with
`bin/forbidden_edges.exe 7823` into `output/edges_7823.txt`.

Steps (separate logs):
  validate   re-check the W63 reduction against the audited CNF (k=40,41)
  prime      confirm primality of p=7823 and the boundary condition for k=73..76
  extend     k=73..76: minimal width W(k), p0, template UNSAT + DRAT,
             deletion-minimal core, determinant of every core clause
  equality   template==actual on p=2207..7019 (below p0(73..76)) and
             p=7823 (above p0(76)); record divergence
  full       real CNF UNSAT + DRAT at p=7823 for k=73..76
"""
from __future__ import annotations

import gzip
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W63 = HERE.parent / "w63-independent-recompute-omp-20261214"
W67 = HERE.parent / "w67-c1-template-k49-52-omp-20261214"
W68 = HERE.parent / "w68-c1-template-k53-56-omp-20261214"
W69 = HERE.parent / "w69-c1-template-k57-60-omp-20261215"
W70 = HERE.parent / "w70-c1-template-k61-64-omp-20261215"
W71 = HERE.parent / "w71-c1-template-k65-68-omp-20261215"
W72 = HERE.parent / "w72-c1-template-k69-72-omp-20261216"
sys.path.insert(0, str(W63))

from w63_recompute import (  # noqa: E402
    AUDITED, EDGES as W63_EDGES, base_clauses, cnf_for_d,
    drat_verify, exact_det, first_boundary_prime, h_of, is_prime, load_edges,
    minimal_width, mus, no_carry_boundary, realize, solve, template,
    window_from_base,
)

OUT = HERE / "output"
DRAT = Path("/home/hatch/workspace/kyouen-omp/bin/drat_check_minimal.exe")


def drat_verify(clauses, proof_lines) -> dict:
    """Local DRAT verifier using a per-process temp file (avoids the shared
    W63 _tmp directory)."""
    nvar = max((abs(l) for c in clauses for l in c), default=0)
    tmp = OUT / "_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    tag = f"{os.getpid()}"
    cnf, drat = tmp / f"t_{tag}.cnf", tmp / f"t_{tag}.drat"
    with open(cnf, "w") as f:
        f.write(f"p cnf {nvar} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    with open(drat, "w") as f:
        for l in proof_lines:
            f.write(l.strip() + "\n")
    r = subprocess.run([str(DRAT), str(cnf), str(drat)],
                       capture_output=True, text=True)
    cnf.unlink(missing_ok=True)
    drat.unlink(missing_ok=True)
    return {"rc": r.returncode,
            "out": r.stdout.strip().splitlines()[-1]
            if r.stdout.strip() else "", "lines": len(proof_lines)}


KS = (73, 74, 75, 76)
NEW_P = 7823
EDGES = dict(W63_EDGES)
EDGES[3691] = str(W67 / "output" / "edges_3691.txt")
EDGES[4259] = str(W68 / "output" / "edges_4259.txt")
EDGES[4903] = str(W69 / "output" / "edges_4903.txt")
EDGES[5563] = str(W70 / "output" / "edges_5563.txt")
EDGES[6263] = str(W71 / "output" / "edges_6263.txt")
EDGES[7019] = str(W72 / "output" / "edges_7019.txt")
EDGES[NEW_P] = str(OUT / f"edges_{NEW_P}.txt")
PRIMES = (2207, 2531, 2647, 3251, 3691, 4259, 4903, 5563, 6263, 7019, NEW_P)
BUDGET = 100_000_000


def base_clauses_stream(path, p: int) -> set[tuple[int, ...]]:
    """Same reduction as w63.base_clauses, streaming the edge file so the
    full 5M-line edge list never sits in memory.  Used by equality/full."""
    out: set[tuple[int, ...]] = set()
    with open(path, encoding="ascii") as f:
        for ln in f:
            if not ln.strip():
                continue
            req: dict[int, bool] = {}
            impossible = False
            for tok in ln.split():
                t = int(tok)
                if t == 0:
                    continue
                v = min(t, p - t)
                high = t > p // 2
                if v in req and req[v] != high:
                    impossible = True
                    break
                req[v] = high
            if not impossible:
                out.add(tuple(-v if high else v
                              for v, high in req.items()))
    return out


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
        W = minimal_width(k, wmax=30)["W"]
        s = max(k, W)
        p0 = no_carry_boundary(s)
        s_list[k] = {"W": W, "s": s, "p0": p0,
                     "cond_newp": (2 * s + 1) ** 2 < 3 * NEW_P,
                     "boundary_prime": first_boundary_prime(s)}
    rec = {"p": NEW_P, "is_prime": is_prime(NEW_P),
           "mod4": NEW_P % 4, "sqrt_bound": int(NEW_P ** 0.5) + 2,
           "above_p0_76": NEW_P > no_carry_boundary(76),
           "ks": s_list}
    print(json.dumps(rec, indent=1))
    OUT.mkdir(exist_ok=True)
    (OUT / "prime.json").write_text(json.dumps(rec, indent=1) + "\n")
    return 0


def cmd_extend() -> int:
    rows = []
    t0 = time.time()
    for k in KS:
        m = minimal_width(k, wmax=30)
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
    widths = {k: minimal_width(k, wmax=30)["W"] for k in KS}
    for p in PRIMES:
        h = h_of(p)
        base = base_clauses_stream(EDGES[p], p)
        for k in KS:
            W = widths[k]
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
    base = base_clauses_stream(EDGES[p], p)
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


def cmd_widthcheck() -> int:
    rows = []
    for k in KS:
        W = minimal_width(k, wmax=30)["W"]
        F = template(k, W - 1)
        r = solve(F, want_proof=False)
        rec = {"k": k, "W": W, "check_W": W - 1,
               "clauses": len(F), "status": r["status"]}
        rows.append(rec)
        print(json.dumps(rec), flush=True)
    (OUT / "minimal_width_check.json").write_text(json.dumps(rows, indent=1) + "\n")
    return 0


def main() -> int:
    cmds = {"validate": cmd_validate, "prime": cmd_prime,
            "extend": cmd_extend, "equality": cmd_equality, "full": cmd_full,
            "widthcheck": cmd_widthcheck}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        print("usage: w75_extend.py "
              "{validate|prime|extend|equality|full|widthcheck}")
        return 2
    return cmds[sys.argv[1]]()


if __name__ == "__main__":
    raise SystemExit(main())
