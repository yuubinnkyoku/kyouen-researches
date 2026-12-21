#!/usr/bin/env python3
"""W63: independent recomputation of W59's C1-template claims, and extension
of the p-free template core to k=41..44.

This file deliberately does NOT import W57's lib.py.  The edge->CNF
reduction, the template, the minimal-width search, the deletion-minimal core
extraction, the 4x4 integer determinant and the boundary (p0) are all
re-implemented here from the definitions, and the result is cross-checked
against W57's audited CNF for p=2207 before being used.

Sub-commands (run one per step so each log is attributable):

  validate        my CNF reduction == audited W21/W47 CNF at p=2207 (k=40,41)
  recompute       part 1: W59 claims for k=4..40
                    * minimal template width W(k) and core span
                    * exact no-carry boundary p0(k), vs W59's D_table
                    * integer determinant of every realized core clause
                    * template==actual CNF on both sides of the boundary
  extend          part 2: k=41..44 (mstar, DRAT-verified core, boundary,
                    template==actual on primes in the no-carry range)
"""
from __future__ import annotations

import argparse
import gzip
import itertools
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
DRAT = Path("/home/hatch/workspace/kyouen-omp/bin/drat_check_minimal.exe")
EDGES = {
    2207: "/home/hatch/workspace/kyouen-omp/bin/p2207_drat/edges_2207.txt",
    2531: "/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt",
    2647: "/home/hatch/workspace/kyouen-omp/bin/edges_2647.txt",
    3251: "/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt",
}
AUDITED = (HERE.parent
           / "parabola-p2207-no-equality-witness-20261107/output/p2207-drat-full")
W59_TABLE = (HERE.parent
             / "w59-c1-template-determinant-omp-20261209/output/D_table.json")


# ---------------------------------------------------------------- arithmetic

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def h_of(p: int) -> int:
    return (p - 1) // 2


def no_carry_boundary(height: int) -> int:
    """Smallest integer p with (2*height+1)^2 < 3p.

    A point at height w (high: u=w, low: u=-1-w) carries iff
    u^2+u >= p-(p+1)//4, and u^2+u = w^2+w in both cases.  So the no-carry
    regime for every used height <= s is  s^2+s < (3p-1)/4
    <=> (2s+1)^2 < 3p.
    """
    return (2 * height + 1) ** 2 // 3 + 1


def first_boundary_prime(height: int) -> int:
    """Smallest prime p == 3 (mod 4) in the no-carry regime for `height`."""
    p = no_carry_boundary(height)
    while not (p % 4 == 3 and is_prime(p) and (2 * height + 1) ** 2 < 3 * p):
        p += 1
    return p


# ---------------------------------------------------------------- actual CNF

def load_edges(path) -> list[tuple[int, ...]]:
    with open(path, encoding="ascii") as f:
        return [tuple(int(x) for x in ln.split()) for ln in f if ln.strip()]


def base_clauses(p: int, edges) -> set[tuple[int, ...]]:
    """Edge -> clause over heights, before deleting the complete pair d.

    For each edge point t (skipping t=0) put v=min(t,p-t); side is high iff
    t>p/2.  A clause is the signed height set; if an edge asks both sides of
    one height the edge is impossible and dropped.
    """
    out: set[tuple[int, ...]] = set()
    for e in edges:
        req: dict[int, bool] = {}
        impossible = False
        for t in e:
            if t == 0:
                continue
            v = min(t, p - t)
            high = t > p // 2
            if v in req and req[v] != high:
                impossible = True
                break
            req[v] = high
        if not impossible:
            out.add(tuple(-v if high else v for v, high in req.items()))
    return out


def cnf_for_d(base, d: int) -> tuple[tuple[int, ...], ...]:
    return tuple({tuple(l for l in c if abs(l) != d) for c in base})


def window_from_base(base, h: int, d: int, W: int) -> set[tuple[int, ...]]:
    """Actual clauses whose heights all lie in the top window h-W..h,
    relabelled to top-relative heights (height w -> w+1, high negative)."""
    lo = h - W
    out: set[tuple[int, ...]] = set()
    for c in base:
        red = tuple(l for l in c if abs(l) != d)
        if red and all(abs(l) >= lo for l in red):
            out.add(tuple(sorted((h - abs(l) + 1) * (1 if l > 0 else -1)
                                 for l in red)))
    return out


# ---------------------------------------------------------------- template

def template(k: int, W: int) -> set[tuple[int, ...]]:
    """p-free top window F(k,W): heights 0..W (+k if k>W); a quadruple with
    +/- (2w+1) summing to 0 gives a clause on the heights, dropping k."""
    H = list(range(W + 1))
    if k > W and k not in H:
        H.append(k)
    out: set[tuple[int, ...]] = set()
    for quad in itertools.combinations(H, 4):
        mags = [2 * w + 1 for w in quad]
        for signs in itertools.product((1, -1), repeat=4):
            if sum(s * m for s, m in zip(signs, mags)) != 0:
                continue
            lits = tuple(sorted(-(w + 1) if s > 0 else (w + 1)
                                for w, s in zip(quad, signs) if w != k))
            if lits:
                out.add(lits)
    return out


def realize(clause, k, W):
    """Recover one (quad, signs) of F(k,W) that produced `clause`."""
    H = list(range(W + 1))
    if k > W and k not in H:
        H.append(k)
    for quad in itertools.combinations(H, 4):
        mags = [2 * w + 1 for w in quad]
        for signs in itertools.product((1, -1), repeat=4):
            if sum(s * m for s, m in zip(signs, mags)) != 0:
                continue
            lits = tuple(sorted(-(w + 1) if s > 0 else (w + 1)
                                for w, s in zip(quad, signs) if w != k))
            if lits == clause:
                return quad, signs
    return None


def exact_det(ts, p):
    """Integer 4x4 concyclicity determinant of (t, t^2 mod p)."""
    pts = [(t, (t * t) % p) for t in ts]
    x0, y0 = pts[0]
    r = [(x - x0, y - y0, (x * x + y * y) - (x0 * x0 + y0 * y0))
         for x, y in pts[1:]]
    (a, b, c), (d, e, f), (g, hh, i) = r
    return a * (e * i - f * hh) - b * (d * i - f * g) + c * (d * hh - e * g)


# ---------------------------------------------------------------- solving

def solve(clauses, *, budget: int = 10_000_000, want_proof: bool = False):
    from pysat.solvers import Cadical195
    try:
        with Cadical195(bootstrap_with=[list(c) for c in clauses],
                        with_proof=want_proof) as s:
            s.conf_budget = budget
            r = s.solve_limited()
            rec = {"status": "UNSAT" if r is False else
                   ("SAT" if r is True else "UNKNOWN")}
            if want_proof and r is False:
                rec["proof"] = s.get_proof()
    except Exception as e:  # runtime failure is UNKNOWN, never UNSAT
        rec = {"status": "UNKNOWN", "error": repr(e)}
    return rec


def minimal_width(k: int, wmax: int = 24) -> dict:
    """Smallest W with F(k,W) UNSAT (independent of W57's mstar)."""
    for W in range(wmax + 1):
        F = template(k, W)
        r = solve(F)["status"]
        if r == "UNSAT":
            return {"k": k, "W": W, "clauses": len(F),
                    "vars": max((abs(l) for c in F for l in c), default=0)}
        if r == "UNKNOWN":
            return {"k": k, "W": None, "unknown_at": W}
    return {"k": k, "W": None, "sat_through": wmax}


def mus(clauses) -> list[tuple[int, ...]]:
    """One deletion-minimal UNSAT subset; [] if not UNSAT."""
    cur = list(clauses)
    if solve(cur)["status"] != "UNSAT":
        return []
    i = 0
    while i < len(cur):
        cand = cur[:i] + cur[i + 1:]
        if solve(cand)["status"] == "UNSAT":
            cur = cand
        else:
            i += 1
    return cur


def drat_verify(clauses, proof_lines) -> dict:
    nvar = max((abs(l) for c in clauses for l in c), default=0)
    tmp = HERE / "output/_tmp"
    tmp.mkdir(exist_ok=True)
    cnf, drat = tmp / "t.cnf", tmp / "t.drat"
    with open(cnf, "w") as f:
        f.write(f"p cnf {nvar} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    with open(drat, "w") as f:
        for l in proof_lines:
            f.write(l.strip() + "\n")
    r = subprocess.run([str(DRAT), str(cnf), str(drat)],
                       capture_output=True, text=True)
    return {"rc": r.returncode, "out": r.stdout.strip().splitlines()[-1]
            if r.stdout.strip() else "", "lines": len(proof_lines)}


# ---------------------------------------------------------------- commands

def cmd_validate() -> int:
    p, h = 2207, 1103
    edges = load_edges(EDGES[p])
    base = base_clauses(p, edges)
    report = {"p": p, "edges": len(edges), "base": len(base), "k": {}}
    for k in (40, 41):
        d = h - k
        path = AUDITED / f"d{d}" / "input.cnf.gz"
        with gzip.open(path, "rt") as f:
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


def cmd_recompute() -> int:
    w59 = {r["k"]: r for r in json.loads(W59_TABLE.read_text())}
    rows = []
    det_total = det_bad = det_skip = 0
    span_bad = []
    t0 = time.time()
    print("k  W |core| p0_exact p0_W59 (2k+1)^2/3 det_ok det_bad")
    for k in range(4, 41):
        m = minimal_width(k)
        W = m["W"]
        s = max(W, k)  # heights actually used are 0..W plus k
        p0 = no_carry_boundary(s)
        C = mus(template(k, W))
        # core span: all core heights must be <= W (i.e. no core clause
        # needs height > W); record the max height of any core literal.
        maxh = max((abs(l) - 1 for cl in C for l in cl), default=0)
        if k > W and any(abs(l) - 1 == k for cl in C for l in cl):
            span_bad.append(k)
        # determinant check at the smallest boundary prime of the regime
        p = first_boundary_prime(s)
        h = h_of(p)
        ok = bad = skip = 0
        for cl in C:
            r = realize(cl, k, W)
            if r is None:
                skip += 1
                continue
            quad, signs = r
            us = [w if sg > 0 else -1 - w for w, sg in zip(quad, signs)]
            ts = [h + 1 + u for u in us]
            if exact_det(ts, p) == 0:
                ok += 1
            else:
                bad += 1
                if det_bad + bad <= 4:
                    print("  DET!=0", k, p, cl, us, exact_det(ts, p))
        det_total += ok + bad
        det_bad += bad
        det_skip += skip
        row = {"k": k, "W": W, "core": len(C), "core_max_height": maxh,
               "boundary_height": s, "p0_exact": p0,
               "p0_w59": w59.get(k, {}).get("p0"),
               "det_prime": p, "det_ok": ok, "det_bad": bad}
        rows.append(row)
        print(f"{k:2d} {W:2d} {len(C):5d} {p0:8d} "
              f"{str(row['p0_w59']):>7} {((2*k+1)**2)/3:9.2f} "
              f"{ok:6d} {bad:7d}")
    # template == actual, both sides of the boundary, on the four W57 primes
    eq = []
    for p in (2207, 2531, 2647, 3251):
        h = h_of(p)
        base = base_clauses(p, load_edges(EDGES[p]))
        for k in range(38, min(47, h - 1) + 1):
            m = minimal_width(k)
            W = m["W"]
            d = h - k
            A = window_from_base(base, h, d, W)
            M = template(k, W)
            s = max(W, k)
            nc = (2 * s + 1) ** 2 < 3 * p
            rec = {"p": p, "k": k, "W": W, "no_carry": nc,
                   "equal": A == M, "only_actual": len(A - M),
                   "only_model": len(M - A)}
            eq.append(rec)
            print(f"p={p} k={k} W={W} no_carry={nc} equal={A == M} "
                  f"onlyA={len(A - M)} onlyM={len(M - A)}")
    OUT.mkdir(exist_ok=True)
    (OUT / "recompute.json").write_text(json.dumps(
        {"table": rows, "det": {"ok": det_total, "bad": det_bad,
                                "skip": det_skip},
         "core_span_violations": span_bad, "equality": eq}, indent=1) + "\n")
    print(f"\ndet: ok={det_total} bad={det_bad} skip={det_skip}; "
          f"core span violations={span_bad}; {time.time()-t0:.1f}s")
    return 0


def cmd_extend() -> int:
    rows = []
    for k in range(41, 45):
        m = minimal_width(k)
        W = m["W"]
        s = max(W, k)
        p0 = no_carry_boundary(s)
        F = template(k, W)
        r = solve(F, want_proof=True)
        rec = {"k": k, "W": W, "clauses": len(F), "vars": m["vars"],
               "status": r["status"], "boundary_height": s, "p0": p0}
        if r["status"] == "UNSAT":
            rec["drat"] = drat_verify(F, r["proof"])
            C = mus(F)
            rec["core"] = len(C)
            p = first_boundary_prime(s)
            h = h_of(p)
            ok = bad = 0
            for cl in C:
                rr = realize(cl, k, W)
                quad, signs = rr
                us = [w if sg > 0 else -1 - w for w, sg in zip(quad, signs)]
                ts = [h + 1 + u for u in us]
                if exact_det(ts, p) == 0:
                    ok += 1
                else:
                    bad += 1
            rec.update(det_ok=ok, det_bad=bad, det_prime=p)
        rows.append(rec)
        print(json.dumps(rec))
    # template vs actual for primes inside each no-carry range
    eq = []
    for p in (2207, 2531, 2647, 3251):
        h = h_of(p)
        base = base_clauses(p, load_edges(EDGES[p]))
        for k in range(41, 45):
            W = next(x["W"] for x in rows if x["k"] == k)
            d = h - k
            A = window_from_base(base, h, d, W)
            M = template(k, W)
            s = max(W, k)
            nc = (2 * s + 1) ** 2 < 3 * p
            rec = {"p": p, "k": k, "W": W, "no_carry": nc,
                   "equal": A == M, "only_actual": len(A - M),
                   "only_model": len(M - A)}
            if nc and A == M:
                full = set(cnf_for_d(base, d))
                rec["full_status"] = solve(full)["status"]
            eq.append(rec)
            print(f"p={p} k={k} W={W} no_carry={nc} equal={A == M} "
                  f"onlyA={len(A - M)} onlyM={len(M - A)} "
                  f"full={rec.get('full_status')}")
    OUT.mkdir(exist_ok=True)
    (OUT / "extend.json").write_text(json.dumps(
        {"templates": rows, "equality": eq}, indent=1) + "\n")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["validate", "recompute", "extend"])
    return {"validate": cmd_validate, "recompute": cmd_recompute,
            "extend": cmd_extend}[ap.parse_args().cmd]()


if __name__ == "__main__":
    raise SystemExit(main())
