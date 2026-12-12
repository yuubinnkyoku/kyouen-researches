"""Driver for the maker-breaker exact-solver grid.

Runs the Go retrograde solver on every cell of the grid, cross-checks it
against the independent Python minimax (brute.py) where required, verifies the
reachable-state count against a closed-form combinatorial count, checks
monotonicity in k and writes output/results.json.

output/results.json is deterministic: it contains no timing field at all.
Every runtime is printed to stdout instead.
"""

import hashlib
import json
import os
import subprocess
import sys
import time

import brute

HERE = os.path.dirname(os.path.abspath(__file__))
GO = r"C:\Program Files\Go\bin\go.exe"
SOLVER_DIR = os.path.join(HERE, "solver")
BIN = os.path.join(os.environ.get("TEMP", "."), "mb_solver.exe")
OUT = os.path.join(HERE, "output", "results.json")

MAXSTATES = 40_000_000
CELL_TIMEOUT = 300          # seconds, per cell; the child is killed on expiry
N5_GATE_SECONDS = 60.0      # attempt n=5 only if every n=4 cell is faster

NS = (3, 4)
GRID3 = [(3, k, b) for b in (1, 2, 3) for k in range(1, 6)]
GRID4 = [(4, k, b) for b in (1, 2, 3) for k in range(1, 8)]
GRID5 = [(5, k, 1) for k in range(4, 10)]
BRUTE_NS = (3, 4)           # n whose cells are cross-checked against brute.py
BRUTE_KMAX = {3: 5, 4: 4}   # cross-check scope per board


# --------------------------------------------------------------- infrastructure
def log(msg):
    print(msg, flush=True)


def build_solver():
    if os.path.exists(BIN):
        os.remove(BIN)
    r = subprocess.run([GO, "build", "-o", BIN, "."],
                       cwd=SOLVER_DIR, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("go build failed:\n" + r.stdout + r.stderr)
    stray = [os.path.join(dp, f)
             for dp, _, fs in os.walk(HERE) for f in fs
             if f.lower().endswith(".exe") and os.path.join(dp, f) != BIN]
    if stray:
        raise SystemExit("binary left inside the repo: %r" % stray)
    log("built %s" % BIN)


def run_solver(n, k, b):
    """Run one cell.  Returns (record, seconds)."""
    cmd = [BIN, "--n", str(n), "--k", str(k), "--b", str(b),
           "--maxstates", str(MAXSTATES)]
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              timeout=CELL_TIMEOUT)
    except subprocess.TimeoutExpired:
        return ({"outcome": None, "states": None, "edges": None,
                 "first_moves_winning": None, "status": "timeout"},
                time.perf_counter() - t0)
    seconds = time.perf_counter() - t0
    lines = [ln for ln in (proc.stdout or "").splitlines() if ln.strip()]
    if not lines:
        return ({"outcome": None, "states": None, "edges": None,
                 "first_moves_winning": None,
                 "status": "error: no output: " + (proc.stderr or "")[:200]},
                seconds)
    try:
        data = json.loads(lines[-1])
    except json.JSONDecodeError:
        return ({"outcome": None, "states": None, "edges": None,
                 "first_moves_winning": None,
                 "status": "error: unparsable output"},
                seconds)
    if proc.returncode == 2 or data.get("outcome") == "limit":
        status = "limit"
    elif proc.returncode != 0:
        status = "error: exit %d" % proc.returncode
    else:
        status = "ok"
    return ({"outcome": data.get("outcome"),
             "states": data.get("states"),
             "edges": data.get("edges"),
             "first_moves_winning": data.get("first_moves_winning"),
             "status": status}, seconds)


def quad_digest_python(n):
    quads = brute.forbidden_quads(n)
    masks = sorted(sum(1 << i for i in q) for q in quads)
    blob = "".join("%08x" % m for m in masks).encode("ascii")
    return len(quads), hashlib.sha256(blob).hexdigest()


def quad_digest_go(n):
    proc = subprocess.run([BIN, "--n", str(n), "--print-quads"],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("--print-quads failed for n=%d: %s" % (n, proc.stderr))
    data = json.loads(proc.stdout.strip().splitlines()[-1])
    return data["nquads"], data["sha256"]


def safe_counts(n):
    """Number of safe Maker sets of each size (DP over all 2^(n*n) masks)."""
    N = n * n
    byp = [[] for _ in range(N)]
    for q in brute.forbidden_quads(n):
        mask = sum(1 << i for i in q)
        for p in range(N):
            if mask >> p & 1:
                byp[p].append(mask & ~(1 << p))
    safe = [False] * (1 << N)
    safe[0] = True
    counts = {0: 1}
    for mask in range(1, 1 << N):
        p = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << p)
        ok = safe[rest]
        if ok:
            for t in byp[p]:
                if rest & t == t:
                    ok = False
                    break
        safe[mask] = ok
        if ok:
            s = mask.bit_count()
            counts[s] = counts.get(s, 0) + 1
    return counts


def nCk(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r


def expected_states(n, k, b, counts):
    """Closed-form size of the reachable graph.

    Maker-to-move states satisfy |B| = b*|m| exactly (Breaker always finishes
    his round before Maker moves again); Breaker-to-move states have
    |B| = b*|m| - claimsLeft with claimsLeft in 1..b; the board-full corner
    cases are terminals on the side whose turn it is.  Every such combination
    of a safe Maker set and a disjoint Breaker set is reachable, because the
    Maker points can be played in any order and the Breaker points scheduled
    round by round.
    """
    N = n * n
    total = 0
    for s, c in sorted(counts.items()):
        if c == 0 or s > k:
            continue
        u = N - s
        if s < k:
            total += c * nCk(u, b * s)
            for claims_left in range(1, b + 1):
                j = b * s - claims_left
                if 0 <= j <= u - 1:
                    total += c * nCk(u, j)
            if u < b * s and u >= b * (s - 1):
                total += c          # Breaker filled the board mid-round
        else:                       # s == k: Maker-win terminal states
            total += c * nCk(u, b * (k - 1))
    return total


# ---------------------------------------------------------------------- cells
def cross_check(n, k, b, go):
    """Independent Python minimax vs the Go solver; asserts outcome and the
    visit counts (both engines enumerate the same graph)."""
    r = brute.Game(n, k, b).solve()
    assert r["outcome"] == go["outcome"], \
        "outcome mismatch n=%d k=%d b=%d: go=%s brute=%s" % (
            n, k, b, go["outcome"], r["outcome"])
    assert r["states"] == go["states"], \
        "state count mismatch n=%d k=%d b=%d: go=%d brute=%d" % (
            n, k, b, go["states"], r["states"])
    assert r["edges"] == go["edges"], \
        "edge count mismatch n=%d k=%d b=%d: go=%d brute=%d" % (
            n, k, b, go["edges"], r["edges"])
    return r


def run_cell(n, k, b, counts):
    go, seconds = run_solver(n, k, b)
    cell = {"n": n, "k": k, "b": b, "outcome": go["outcome"],
            "states": go["states"], "edges": go["edges"],
            "first_moves_winning": go["first_moves_winning"],
            "status": go["status"], "brute_checked": False}
    note = ""
    if cell["status"] == "ok" and n in BRUTE_NS and k <= BRUTE_KMAX[n]:
        cross_check(n, k, b, go)
        cell["brute_checked"] = True
        note = " brute=OK(outcome+states+edges)"
    if cell["status"] == "ok" and n in NS:
        want = expected_states(n, k, b, counts)
        if want != cell["states"]:
            cell["formula_states"] = want
            note += " FORMULA-MISMATCH expected=%d" % want
    log("n=%d k=%d b=%d outcome=%s states=%s edges=%s status=%s%s "
        "seconds=%.3f" % (n, k, b, cell["outcome"], cell["states"],
                          cell["edges"], cell["status"], note, seconds))
    return cell, seconds


# ----------------------------------------------------------------------- main
def main():
    t_start = time.perf_counter()
    build_solver()

    results = {
        "experiment": "maker-breaker-20261212",
        "rules": ("n x n grid points; Maker claims 1 point per move and his "
                  "set must stay free of forbidden quadruples (4 points "
                  "cocircular or collinear, det[[x^2+y^2,x,y,1]] = 0); "
                  "Breaker claims b points per round as pure blockers; Maker "
                  "wins when |Maker| = k, Maker loses when he has no legal "
                  "move at the start of his turn"),
        "point_index": "point (x, y) <-> index x + n*y",
        "solver": ("Go retrograde analysis: BFS over the reachable graph, "
                   "then queue propagation with regenerated predecessors"),
        "brute": ("independent Python memoized minimax; Laplace/Sarrus "
                  "determinant, full graph visit without early exit"),
        "quads": {},
        "cells": [],
        "checks": {
            "go_python_quads_agree": True,
            "brute_agreement_cells": 0,
            "state_count_formula_cells": 0,
            "state_count_formula_mismatches": [],
            "monotonicity_violations": [],
        },
        "k_star": {},
        "k_star_bounds": {},
        "n5_attempt": {},
    }

    # --- forbidden quadruples: two independent determinants must agree
    for n in (3, 4, 5):
        nq_py, sha_py = quad_digest_python(n)
        nq_go, sha_go = quad_digest_go(n)
        agree = (nq_py == nq_go and sha_py == sha_go)
        results["quads"][str(n)] = {
            "nquads": nq_py, "nquads_go": nq_go,
            "sha256_python": sha_py, "sha256_go": sha_go,
            "go_python_agree": agree,
        }
        if not agree:
            results["checks"]["go_python_quads_agree"] = False
        log("quads n=%d: python=%d go=%d agree=%s sha256=%s"
            % (n, nq_py, nq_go, agree, sha_py))
        assert agree, "determinant implementations disagree for n=%d" % n

    counts = {n: safe_counts(n) for n in NS}
    for n in NS:
        log("safe sets n=%d: %s" % (n, dict(sorted(counts[n].items()))))

    def save():
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(results, fh, indent=2, sort_keys=False,
                      ensure_ascii=False)
            fh.write("\n")

    # --- n = 3 and n = 4 grids
    cells4 = []
    for cell_tuple in GRID3 + GRID4:
        n, k, b = cell_tuple
        cell, seconds = run_cell(n, k, b, counts[n])
        if cell["brute_checked"]:
            results["checks"]["brute_agreement_cells"] += 1
        if "formula_states" in cell:
            results["checks"]["state_count_formula_mismatches"].append(
                {"n": n, "k": k, "b": b, "expected": cell["formula_states"],
                 "got": cell["states"]})
        elif n in NS and cell["status"] == "ok":
            results["checks"]["state_count_formula_cells"] += 1
        results["cells"].append(cell)
        if n == 4:
            cells4.append((cell, seconds))
        save()

    # --- n = 5 gate: only if every 4x4 cell was fast
    n4_ok_seconds = [s for c, s in cells4 if c["status"] == "ok"]
    n4_max_states = max([c["states"] for c, _ in cells4
                         if c["status"] == "ok"] or [0])
    n4_fast = bool(n4_ok_seconds) and max(n4_ok_seconds) < N5_GATE_SECONDS
    log("n=4 gate: cells_ok=%d max_seconds=%.3f (<%.0f -> %s)"
        % (len(n4_ok_seconds), max(n4_ok_seconds or [0]), N5_GATE_SECONDS,
           n4_fast))
    results["n5_attempt"] = {
        "criterion": "every completed n=4 cell faster than 60 s",
        "attempted": n4_fast,
        "max_n4_states": n4_max_states,
    }
    if n4_fast:
        for n, k, b in GRID5:
            cell, seconds = run_cell(n, k, b, None)
            results["cells"].append(cell)
            save()
    else:
        for n, k, b in GRID5:
            results["cells"].append({
                "n": n, "k": k, "b": b, "outcome": None, "states": None,
                "edges": None, "first_moves_winning": None,
                "status": "not_attempted_state_explosion_risk",
                "brute_checked": False,
                "evidence": {"max_n4_states": n4_max_states},
            })
        log("n=5 skipped: state explosion risk (max n=4 states = %d)"
            % n4_max_states)
        save()

    # --- monotonicity in k and the critical table
    by_nb = {}
    for c in results["cells"]:
        if c["status"] != "ok":
            continue
        by_nb.setdefault((c["n"], c["b"]), []).append(c)
    for (n, b), lst in sorted(by_nb.items()):
        lst.sort(key=lambda c: c["k"])
        seen_breaker = False
        for c in lst:
            if c["outcome"] == "breaker":
                seen_breaker = True
            elif seen_breaker:
                results["checks"]["monotonicity_violations"].append(
                    {"n": n, "b": b, "k": c["k"], "outcome": c["outcome"]})
        maker_ks = [c["k"] for c in lst if c["outcome"] == "maker"]
        breaker_ks = [c["k"] for c in lst if c["outcome"] == "breaker"]
        lo = max(maker_ks) if maker_ks else None
        hi = (min(breaker_ks) - 1) if breaker_ks else None
        results["k_star"].setdefault(str(n), {})[str(b)] = lo
        results["k_star_bounds"].setdefault(str(n), {})[str(b)] = [lo, hi]

    save()
    blob = open(OUT, "rb").read()
    digest = hashlib.sha256(blob).hexdigest()
    log("wrote %s (%d bytes)" % (OUT, len(blob)))
    log("sha256(output/results.json) = %s" % digest)
    log("total wall clock: %.1f s" % (time.perf_counter() - t_start))
    log("k* = %s" % json.dumps(results["k_star"]))
    log("monotonicity violations: %s"
        % results["checks"]["monotonicity_violations"])
    log("formula mismatches: %s"
        % results["checks"]["state_count_formula_mismatches"])
    print("SHA256:" + digest)


if __name__ == "__main__":
    main()
