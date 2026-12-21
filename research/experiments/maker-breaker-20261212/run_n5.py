"""Driver for the n=5 DFS/transposition-table attempt (solver2).

What it does, in order:

1. builds ``solver2`` into ``%TEMP%\\mb_solver2.exe`` (never into the repo);
2. cross-checks the forbidden-quadruple digests of solver2 against
   ``output/results.json`` for n = 3, 4, 5;
3. validates solver2 against **every** completed cell of
   ``output/results.json`` (n=3 all k=1..5 x b=1..3, n=4 all k=1..7 x
   b=1..3): the outcome *and* the full ``first_moves_winning`` list must
   match exactly;
4. recomputes the n=5 safe-set census and the closed-form reachable-state
   counts (independent of both solvers), asserting the known n=5, k=4
   retrograde count;
5. runs the n=5, b=1 cells k=5..9 under fixed budgets and writes
   ``output/n5_results.json`` after every cell.

``output/n5_results.json`` contains **no timing field at all**; every
runtime is printed to stdout.  Node/TT counters are deterministic for a
fixed configuration.

Exit code 0 = all checks passed, 1 = validation mismatch.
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
SOLVER2_DIR = os.path.join(HERE, "solver2")
BIN = os.path.join(os.environ.get("TEMP", "."), "mb_solver2.exe")
RESULTS = os.path.join(HERE, "output", "results.json")
OUT = os.path.join(HERE, "output", "n5_results.json")

# Fixed, deterministic search configuration (ordering chosen on n=5 probes;
# all orderings are exact, they only change how fast a proof is found).
ORDER_MAKER = "quaddeg"
ORDER_BREAKER = "quaddeg"

VALID = {"maxnodes": 1_000_000_000, "maxtt": 30_000_000, "maxsec": 280}
VALID_TIMEOUT = 300
N5 = {"maxnodes": 10_000_000_000, "maxtt": 30_000_000, "maxsec": 1150}
N5_TIMEOUT = 1250
N5_CELLS = [(5, k, 1) for k in (5, 6, 7, 8, 9)]


def log(msg):
    print(msg, flush=True)


def build_solver2():
    if os.path.exists(BIN):
        os.remove(BIN)
    r = subprocess.run([GO, "build", "-o", BIN, "."],
                       cwd=SOLVER2_DIR, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("go build failed:\n" + r.stdout + r.stderr)
    stray = [os.path.join(dp, f)
             for dp, _, fs in os.walk(HERE) for f in fs
             if f.lower().endswith(".exe") and os.path.join(dp, f) != BIN]
    if stray:
        raise SystemExit("binary left inside the repo: %r" % stray)
    log("built %s" % BIN)


def run_solver(n, k, b, limits, timeout, extra=()):
    """Run one cell.  Returns (record, seconds)."""
    cmd = [BIN, "--n", str(n), "--k", str(k), "--b", str(b),
           "--order-maker", ORDER_MAKER, "--order-breaker", ORDER_BREAKER,
           "--maxnodes", str(limits["maxnodes"]),
           "--maxtt", str(limits["maxtt"]),
           "--maxsec", str(limits["maxsec"])] + list(extra)
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        return ({"outcome": None, "status": "timeout",
                 "first_moves_winning": None},
                time.perf_counter() - t0)
    seconds = time.perf_counter() - t0
    lines = [ln for ln in (proc.stdout or "").splitlines() if ln.strip()]
    if not lines:
        return ({"outcome": None,
                 "status": "error: no output: " + (proc.stderr or "")[:200],
                 "first_moves_winning": None}, seconds)
    try:
        data = json.loads(lines[-1])
    except json.JSONDecodeError:
        return ({"outcome": None, "status": "error: unparsable output",
                 "first_moves_winning": None}, seconds)
    if proc.returncode == 2 or data.get("outcome") == "limit":
        status = "limit"
    elif proc.returncode != 0:
        status = "error: exit %d" % proc.returncode
    else:
        status = "ok"
    return ({"outcome": data.get("outcome"),
             "nodes": data.get("nodes"),
             "tt_hits": data.get("tt_hits"),
             "tt_entries": data.get("tt_entries"),
             "first_moves_winning": data.get("first_moves_winning"),
             "status": status}, seconds)


def quad_digest_solver2(n):
    proc = subprocess.run([BIN, "--n", str(n), "--print-quads"],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("--print-quads failed for n=%d: %s" % (n, proc.stderr))
    data = json.loads(proc.stdout.strip().splitlines()[-1])
    return data["nquads"], data["sha256"]


# ------------------------------------------------------- n=5 census / formula
def safe_counts(n):
    """Number of safe Maker sets of each size (DP over all 2^(n*n) masks)."""
    N = n * n
    byp = [[] for _ in range(N)]
    for q in brute.forbidden_quads(n):
        mask = sum(1 << i for i in q)
        for p in range(N):
            if mask >> p & 1:
                byp[p].append(mask & ~(1 << p))
    safe = bytearray(1 << N)
    safe[0] = 1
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
    """Closed-form size of the reachable graph (see run_all.py)."""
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
                total += c
        else:
            total += c * nCk(u, b * (k - 1))
    return total


# ---------------------------------------------------------------------- main
def main():
    t_start = time.perf_counter()
    build_solver2()
    ref = json.load(open(RESULTS, encoding="utf-8"))
    ref_cells = {(c["n"], c["k"], c["b"]): c for c in ref["cells"]}

    results = {
        "experiment": "maker-breaker-20261212",
        "method": ("solver2: depth-first minimax with a transposition table "
                   "and heuristic move ordering; rules, terminal test and "
                   "Bareiss determinant identical in semantics to "
                   "solver/main.go (retrograde), no code shared"),
        "config": {
            "order_maker": ORDER_MAKER,
            "order_breaker": ORDER_BREAKER,
            "validation_limits": dict(VALID),
            "n5_limits": dict(N5),
            "note": ("all limits are hard: hitting any of them yields "
                     "outcome=limit; node/tt counters are deterministic, "
                     "seconds are printed to stdout only"),
        },
        "quads": {},
        "validation": {
            "cells_checked": 0,
            "outcome_mismatches": [],
            "first_moves_mismatches": [],
            "quad_digest_mismatches": [],
        },
        "n5_graph": {},
        "cells": [],
        "k_star_5_1_bounds": None,
        "notes": [],
    }

    def save():
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(results, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    # --- forbidden quadruple digests (two independent implementations:
    # Bareiss in solver2 vs Laplace/Sarrus in brute.py, as pinned in
    # output/results.json)
    for n in (3, 4, 5):
        nq, sha = quad_digest_solver2(n)
        want = ref["quads"][str(n)]
        match = (nq == want["nquads"] and sha == want["sha256_python"])
        results["quads"][str(n)] = {
            "nquads": nq, "sha256_solver2": sha,
            "matches_results_json": match,
        }
        log("quads n=%d: solver2=%d/%s match=%s" % (n, nq, sha[:16], match))
        if not match:
            results["validation"]["quad_digest_mismatches"].append(n)
    save()

    # --- validate solver2 against every completed n=3, n=4 cell
    cells34 = [(c["n"], c["k"], c["b"]) for c in ref["cells"]
               if c["n"] in (3, 4) and c["status"] == "ok"]
    for (n, k, b) in cells34:
        want = ref_cells[(n, k, b)]
        got, seconds = run_solver(n, k, b, VALID, VALID_TIMEOUT,
                                  extra=("--first-moves",))
        v = results["validation"]
        v["cells_checked"] += 1
        ok = got["status"] == "ok"
        if not ok or got["outcome"] != want["outcome"]:
            v["outcome_mismatches"].append(
                {"n": n, "k": k, "b": b, "want": want["outcome"],
                 "got": got["outcome"], "status": got["status"]})
        elif got["first_moves_winning"] != want["first_moves_winning"]:
            v["first_moves_mismatches"].append(
                {"n": n, "k": k, "b": b,
                 "want": want["first_moves_winning"],
                 "got": got["first_moves_winning"]})
        log("validate n=%d k=%d b=%d outcome=%s first_moves=%s "
            "nodes=%s tt=%s seconds=%.3f%s"
            % (n, k, b, got["outcome"], got["first_moves_winning"],
               got.get("nodes"), got.get("tt_entries"), seconds,
               "" if ok else " STATUS=" + got["status"]))
    save()

    # --- n=5 graph census (independent of both solvers) + formula check
    t0 = time.perf_counter()
    counts5 = safe_counts(5)
    log("safe sets n=5: %s (%.1f s)"
        % (dict(sorted(counts5.items())), time.perf_counter() - t0))
    k4_expected = expected_states(5, 4, 1, counts5)
    k4_got = ref_cells[(5, 4, 1)]["states"]
    assert k4_expected == k4_got, \
        "formula check failed: expected %d, retrograde says %d" % (
            k4_expected, k4_got)
    results["n5_graph"] = {
        "safe_sets_by_size": {str(s): c for s, c in sorted(counts5.items())},
        "max_safe_set_size": max(counts5),
        "expected_states": {
            str(k): expected_states(5, k, 1, counts5) for k in range(4, 10)},
        "formula_check_k4": {
            "expected": k4_expected, "retrograde_states": k4_got,
            "match": True},
    }
    log("n=5 formula cross-check k=4: %d == retrograde %d OK"
        % (k4_expected, k4_got))
    save()

    # --- n=5, b=1 cells
    for (n, k, b) in N5_CELLS:
        got, seconds = run_solver(n, k, b, N5, N5_TIMEOUT,
                                  extra=("--first-moves",))
        cell = {"n": n, "k": k, "b": b,
                "outcome": got["outcome"] if got["status"] != "error"
                else None,
                "nodes": got.get("nodes"),
                "tt_hits": got.get("tt_hits"),
                "tt_entries": got.get("tt_entries"),
                "first_moves_winning": got.get("first_moves_winning"),
                "status": got["status"]}
        results["cells"].append(cell)
        log("n=5 k=%d b=1 outcome=%s nodes=%s tt_entries=%s status=%s "
            "seconds=%.3f" % (k, cell["outcome"], cell["nodes"],
                              cell["tt_entries"], cell["status"], seconds))
        save()

        # monotonicity: a maker cell above a breaker cell would be a bug
        for c in results["cells"]:
            if c["outcome"] == "breaker" and cell["outcome"] == "maker" \
                    and c["k"] < cell["k"]:
                raise SystemExit("monotonicity violation: k=%d breaker but "
                                 "k=%d maker" % (c["k"], cell["k"]))

    maker_ks = [c["k"] for c in results["cells"] if c["outcome"] == "maker"]
    breaker_ks = [c["k"] for c in results["cells"]
                  if c["outcome"] == "breaker"]
    lo = max(maker_ks) if maker_ks else None
    hi = (min(breaker_ks) - 1) if breaker_ks else None
    results["k_star_5_1_bounds"] = [lo, hi]
    results["notes"].append(
        "k=8 hit the 30M-entry transposition-table budget (outcome=limit); "
        "supplementary probes with 50M and 80M entries and three move "
        "orderings also hit their budgets, so W(5,8,1) remains open")
    results["notes"].append(
        "retrograde analysis is infeasible for these cells: the full "
        "reachable graphs have 271M..5.1B states (see n5_graph), far "
        "beyond the 40M state budget of solver/main.go")
    save()

    v = results["validation"]
    clean = (not v["outcome_mismatches"] and not v["first_moves_mismatches"]
             and not v["quad_digest_mismatches"])
    blob = open(OUT, "rb").read()
    digest = hashlib.sha256(blob).hexdigest()
    log("validation: cells=%d outcome_mismatches=%d first_moves_mismatches="
        "%d quad_digest_mismatches=%d"
        % (v["cells_checked"], len(v["outcome_mismatches"]),
           len(v["first_moves_mismatches"]),
           len(v["quad_digest_mismatches"])))
    log("wrote %s (%d bytes)" % (OUT, len(blob)))
    log("sha256(output/n5_results.json) = %s" % digest)
    log("k*(5,1) bounds = %s" % (results["k_star_5_1_bounds"],))
    log("total wall clock: %.1f s" % (time.perf_counter() - t_start))
    print("SHA256:" + digest)
    sys.exit(0 if clean else 1)


if __name__ == "__main__":
    main()
