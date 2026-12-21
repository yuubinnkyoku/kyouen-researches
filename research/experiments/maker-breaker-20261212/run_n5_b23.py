"""Driver for the n=5 b=2 and b=3 columns (solver3, D4-canonical DFS).

What it does, in order:

1. builds ``solver3`` into ``%TEMP%\\mb_solver3.exe`` and ``solver2`` into
   ``%TEMP%\\mb_solver2.exe`` (never into the repo);
2. cross-checks the forbidden-quadruple digests of solver3 against
   ``output/results.json`` for n = 3, 4, 5 (and asserts 8 D4 permutations);
3. re-validates solver3 against **every** completed cell of
   ``output/results.json`` (n=3 all k=1..5 x b=1..3, n=4 all k=1..7 x
   b=1..3): outcome *and* full ``first_moves_winning`` list must match
   exactly (0 mismatches required before any n=5 claim);
4. re-runs n=5, b=1 cells k=5,6,7,9 with solver3 and asserts they still
   match solver2's record in ``n5_results.json``;
5. computes the board-fill upper bound on Maker stones for b=2 and b=3
   (the reasoning behind "b=3, k>=8 is trivially Breaker") in code;
6. attacks the target cells with escalating budgets
     quaddeg@80M -> (if limit) quaddeg@160M when the RAM guard allows
     -> (if still limit) flex@80M, center@80M; stops at the first
     non-limit outcome per cell;
     b=2: k=5,6,7,8 ;  b=3: k=4,5,6,7
7. cross-checks every resolved target cell against plain-DFS solver2
   (maxtt=80M, maxsec=1700); a solver2 ``limit`` is recorded as a skip,
   never as agreement;
8. writes ``output/n5_b23_results.json`` after every cell.

``output/n5_b23_results.json`` contains **no timing field at all**; every
runtime is printed to stdout.  Node/TT counters are deterministic for a
fixed configuration (the only environment branch is the RAM guard for
160M attempts; on this machine it is stable).

Exit code 0 = all checks passed, 1 = validation/cross-check mismatch.
"""

import ctypes
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
GO = r"C:\Program Files\Go\bin\go.exe"
SOLVER3_DIR = os.path.join(HERE, "solver3")
SOLVER2_DIR = os.path.join(HERE, "solver2")
BIN3 = os.path.join(os.environ.get("TEMP", "."), "mb_solver3.exe")
BIN2 = os.path.join(os.environ.get("TEMP", "."), "mb_solver2.exe")
RESULTS = os.path.join(HERE, "output", "results.json")
N5_SOLVER2 = os.path.join(HERE, "output", "n5_results.json")
OUT = os.path.join(HERE, "output", "n5_b23_results.json")

# Fixed, deterministic search configuration.
ORDER_MAKER = "quaddeg"
ORDER_BREAKER = "quaddeg"

VALID = {"maxnodes": 1_000_000_000, "maxtt": 30_000_000, "maxsec": 280}
VALID_TIMEOUT = 300
CROSS = {"maxnodes": 10_000_000_000, "maxtt": 30_000_000, "maxsec": 1150}
CROSS_TIMEOUT = 1250
CELL_MAXSEC = 1700
CELL_TIMEOUT = 1800
CELL_PLAN = [("quaddeg", 80_000_000), ("quaddeg", 160_000_000),
             ("flex", 80_000_000), ("center", 80_000_000)]
TARGET_CELLS = [(2, 5), (2, 6), (2, 7), (2, 8),
                (3, 4), (3, 5), (3, 6), (3, 7)]
CROSS_K = (5, 6, 7, 9)          # n=5, b=1, vs solver2 record
SOLVER2_CROSS_LIMITS = {"maxnodes": 10_000_000_000, "maxtt": 80_000_000,
                        "maxsec": 1700}
SOLVER2_CROSS_TIMEOUT = 1800

RAM_RULE = "attempt maxtt=160M iff total>=8GiB and free>=4GiB at decision"
RAM_MIN_TOTAL = 8 * (1 << 30)
RAM_MIN_FREE = 4 * (1 << 30)


def log(msg):
    print(msg, flush=True)


def memory_status():
    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    stat = MEMORYSTATUSEX()
    stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
        raise OSError("GlobalMemoryStatusEx failed")
    return stat.ullTotalPhys, stat.ullAvailPhys


def tt_geometry(entries):
    """Slots/bytes of the solver3 TT when it holds `entries` entries.

    The table doubles while (stored+1)*10 >= slots*7, so the final slot
    count is the smallest power of two > entries*10/7; each slot is one
    uint64 key plus one uint8 value = 9 bytes.  During the last rehash the
    old (half-sized) table is still live, so the peak is 1.5x.
    """
    slots = 1
    while slots * 7 <= entries * 10:
        slots *= 2
    return slots, slots * 9, int(slots * 9 * 1.5)


def max_maker_stones(n, b):
    """Board-fill upper bound on Maker stones, derived from the round rules.

    Each round is Maker 1 point + Breaker exactly min(b, free) points
    (solver3's Breaker recursion claims one point per step until
    claimsLeft == 0 or the board is full, and terminal() awards Breaker
    when the board fills during Breaker's claims).  Consumption is
    therefore forced: simulating the greediest possible longevity gives
    an upper bound on |Maker| that holds for every line of play.  Maker
    also loses earlier if he ever has no legal claim, which only
    decreases the count.
    """
    total = n * n
    used = 0
    stones = 0
    while used < total:
        stones += 1   # Maker claims 1
        used += 1
        if used >= total:
            break
        used += min(b, total - used)   # Breaker claims b or all free
    return stones


def build_solver(bin_path, cwd):
    if os.path.exists(bin_path):
        os.remove(bin_path)
    r = subprocess.run([GO, "build", "-o", bin_path, "."],
                       cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("go build failed in %s:\n%s" % (cwd, r.stdout + r.stderr))
    stray = [os.path.join(dp, f)
             for dp, _, fs in os.walk(HERE) for f in fs
             if f.lower().endswith(".exe") and os.path.join(dp, f) not in (BIN3, BIN2)]
    if stray:
        raise SystemExit("binary left inside the repo: %r" % stray)
    log("built %s" % bin_path)


def run_solver(bin_path, n, k, b, limits, timeout, order, extra=()):
    cmd = [bin_path, "--n", str(n), "--k", str(k), "--b", str(b),
           "--order-maker", order, "--order-breaker", ORDER_BREAKER,
           "--maxnodes", str(limits["maxnodes"]),
           "--maxtt", str(limits["maxtt"]),
           "--maxsec", str(limits["maxsec"])] + list(extra)
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              timeout=timeout)
    except subprocess.TimeoutExpired:
        return ({"outcome": None, "status": "timeout",
                 "first_moves_winning": None, "d4_perms": None},
                time.perf_counter() - t0)
    seconds = time.perf_counter() - t0
    lines = [ln for ln in (proc.stdout or "").splitlines() if ln.strip()]
    if not lines:
        return ({"outcome": None,
                 "status": "error: no output: " + (proc.stderr or "")[:200],
                 "first_moves_winning": None, "d4_perms": None}, seconds)
    try:
        data = json.loads(lines[-1])
    except json.JSONDecodeError:
        return ({"outcome": None, "status": "error: unparsable output",
                 "first_moves_winning": None, "d4_perms": None}, seconds)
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
             "d4_perms": data.get("d4_perms"),
             "first_moves_winning": data.get("first_moves_winning"),
             "status": status}, seconds)


def quad_digest_solver3(n):
    proc = subprocess.run([BIN3, "--n", str(n), "--print-quads"],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("--print-quads failed for n=%d: %s" % (n, proc.stderr))
    data = json.loads(proc.stdout.strip().splitlines()[-1])
    return data["nquads"], data["sha256"], data["d4_perms"]


# ---------------------------------------------------------------------- main
def main():
    t_start = time.perf_counter()
    build_solver(BIN3, SOLVER3_DIR)
    build_solver(BIN2, SOLVER2_DIR)
    ref = json.load(open(RESULTS, encoding="utf-8"))
    ref_cells = {(c["n"], c["k"], c["b"]): c for c in ref["cells"]}
    solver2_n5 = {c["k"]: c for c in
                  json.load(open(N5_SOLVER2, encoding="utf-8"))["cells"]}

    fill_bound = {str(b): max_maker_stones(5, b) for b in (2, 3)}
    results = {
        "experiment": "maker-breaker-20261212",
        "method": ("solver3 (solver2 DFS minimax + D4-canonical transposition "
                   "keys) applied to the n=5, b=2 and b=3 columns; canonical "
                   "key = argmin over the 8-element dihedral orbit of the "
                   "packed pair maker<<n^2|breaker; all limits are hard "
                   "(outcome=limit on exceed)"),
        "config": {
            "order_maker": ORDER_MAKER,
            "order_breaker": ORDER_BREAKER,
            "validation_limits": dict(VALID),
            "crosscheck_limits": dict(CROSS),
            "cell_maxsec": CELL_MAXSEC,
            "cell_plan": [{"order": o, "maxtt": t} for o, t in CELL_PLAN],
            "cell_plan_rule": ("attempts run in order while the outcome is "
                               "limit; stop at the first maker/breaker"),
            "solver2_crosscheck_limits": dict(SOLVER2_CROSS_LIMITS),
            "ram_rule_160m": RAM_RULE,
            "tt_entry_bytes": 9,
            "tt_capacity_rule": ("slots = smallest power of two > "
                                 "entries*10/7; steady bytes = 9*slots; "
                                 "rehash peak = 1.5x"),
            "target_cells": [{"b": b, "k": k} for b, k in TARGET_CELLS],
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
            "d4_perm_mismatches": [],
        },
        "crosscheck_b1": [],
        "trivial_breaker_bounds": {},
        "cells": [],
        "k_star_5_2_bounds": None,
        "k_star_5_3_bounds": None,
        "notes": [],
    }

    def save():
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(results, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    # --- forbidden quadruple digests + D4 group sanity
    for n in (3, 4, 5):
        nq, sha, nperm = quad_digest_solver3(n)
        want = ref["quads"][str(n)]
        match = (nq == want["nquads"] and sha == want["sha256_python"])
        perm_ok = (nperm == 8)
        results["quads"][str(n)] = {
            "nquads": nq, "sha256_solver3": sha, "d4_perms": nperm,
            "matches_results_json": match,
        }
        log("quads n=%d: solver3=%d/%s d4_perms=%d match=%s"
            % (n, nq, sha[:16], nperm, match))
        if not match:
            results["validation"]["quad_digest_mismatches"].append(n)
        if not perm_ok:
            results["validation"]["d4_perm_mismatches"].append(n)
    save()

    # --- validate solver3 against every completed n=3, n=4 cell
    cells34 = [(c["n"], c["k"], c["b"]) for c in ref["cells"]
               if c["n"] in (3, 4) and c["status"] == "ok"]
    for (n, k, b) in cells34:
        want = ref_cells[(n, k, b)]
        got, seconds = run_solver(BIN3, n, k, b, VALID, VALID_TIMEOUT,
                                  ORDER_MAKER, extra=("--first-moves",))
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

    # --- sanity: solver3 still agrees with solver2 on n=5, b=1
    for k in CROSS_K:
        want = solver2_n5[k]
        got, seconds = run_solver(BIN3, 5, k, 1, CROSS, CROSS_TIMEOUT,
                                  ORDER_MAKER, extra=("--first-moves",))
        rec = {"k": k,
               "outcome": got["outcome"],
               "solver2_outcome": want["outcome"],
               "outcome_matches_solver2":
                   got["outcome"] == want["outcome"],
               "first_moves_winning": got.get("first_moves_winning"),
               "solver2_first_moves_winning": want["first_moves_winning"],
               "first_moves_match_solver2":
                   got.get("first_moves_winning")
                   == want["first_moves_winning"],
               "nodes": got.get("nodes"),
               "tt_hits": got.get("tt_hits"),
               "tt_entries": got.get("tt_entries"),
               "status": got["status"]}
        results["crosscheck_b1"].append(rec)
        log("crosscheck b=1 k=%d outcome=%s (solver2=%s) nodes=%s tt=%s "
            "seconds=%.3f match=%s"
            % (k, rec["outcome"], rec["solver2_outcome"], rec["nodes"],
               rec["tt_entries"], seconds,
               rec["outcome_matches_solver2"]
               and rec["first_moves_match_solver2"]))
        save()

    # --- board-fill (trivial Breaker) bounds, computed in code
    for b in (2, 3):
        stones = fill_bound[str(b)]
        results["trivial_breaker_bounds"][str(b)] = {
            "max_maker_stones": stones,
            "trivial_breaker_from_k": stones + 1,
            "derivation": (
                "each round claims 1 (Maker) + min(b, free) (Breaker) "
                "points; simulating the forced consumption on 25 points "
                "gives at most %d Maker stones on any line of play, so "
                "k>=%d is trivially Breaker" % (stones, stones + 1)),
        }
        log("fill bound b=%d: max maker stones=%d -> k>=%d trivially breaker"
            % (b, stones, stones + 1))
    save()

    # --- target cells with the escalation plan
    total_phys, free_phys = memory_status()
    for (b, k) in TARGET_CELLS:
        cell = {"b": b, "k": k, "attempts": [], "final_outcome": None,
                "solver2_crosscheck": None}
        results["cells"].append(cell)
        for idx, (order, maxtt) in enumerate(CELL_PLAN):
            if idx > 0 and cell["final_outcome"] is not None:
                break
            ram_ok = True
            if maxtt > 80_000_000:
                ram_ok = (total_phys >= RAM_MIN_TOTAL
                          and free_phys >= RAM_MIN_FREE)
                if not ram_ok:
                    results["notes"].append(
                        "b=%d k=%d maxtt=%d attempt skipped: %s "
                        "(total=%d free=%d)"
                        % (b, k, maxtt, RAM_RULE, total_phys, free_phys))
                    continue  # cheaper ordering attempts still apply
            limits = {"maxnodes": 10_000_000_000, "maxtt": maxtt,
                      "maxsec": CELL_MAXSEC}
            got, seconds = run_solver(BIN3, 5, k, b, limits, CELL_TIMEOUT,
                                      order, extra=("--first-moves",))
            slots, steady, peak = tt_geometry(maxtt)
            attempt = {"order": order, "maxtt": maxtt, "maxsec": CELL_MAXSEC,
                       "outcome": got["outcome"], "nodes": got.get("nodes"),
                       "tt_hits": got.get("tt_hits"),
                       "tt_entries": got.get("tt_entries"),
                       "status": got["status"],
                       "first_moves_winning": got.get("first_moves_winning"),
                       "tt_slots": slots, "tt_bytes_steady": steady,
                       "tt_bytes_rehash_peak": peak}
            if maxtt > 80_000_000:
                attempt["ram_guard_ok"] = ram_ok
            cell["attempts"].append(attempt)
            log("cell b=%d k=%d attempt order=%s maxtt=%d outcome=%s "
                "nodes=%s tt=%s seconds=%.3f status=%s "
                "(tt steady %.2f GiB, peak %.2f GiB)"
                % (b, k, order, maxtt, attempt["outcome"], attempt["nodes"],
                   attempt["tt_entries"], seconds, attempt["status"],
                   steady / (1 << 30), peak / (1 << 30)))
            if got["outcome"] != "limit":
                cell["final_outcome"] = got["outcome"]
            save()
        if cell["final_outcome"] is None:
            cell["final_outcome"] = "limit"
            results["notes"].append(
                "b=%d k=%d exhausted every planned budget without a proof"
                % (b, k))
        save()

    # --- cross-check resolved target cells against plain-DFS solver2
    for cell in results["cells"]:
        b, k = cell["b"], cell["k"]
        if cell["final_outcome"] == "limit":
            cell["solver2_crosscheck"] = {"status": "skipped: solver3 limit"}
            continue
        got, seconds = run_solver(BIN2, 5, k, b, SOLVER2_CROSS_LIMITS,
                                  SOLVER2_CROSS_TIMEOUT, ORDER_MAKER)
        rec = {"solver2_outcome": got["outcome"],
               "solver3_outcome": cell["final_outcome"],
               "nodes": got.get("nodes"),
               "tt_entries": got.get("tt_entries"),
               "status": got["status"]}
        if got["status"] == "ok":
            rec["matches"] = (got["outcome"] == cell["final_outcome"])
        else:
            rec["matches"] = None  # solver2 limit/error: not a comparison
            rec["skip_reason"] = "solver2 %s" % got["status"]
        cell["solver2_crosscheck"] = rec
        log("solver2 crosscheck b=%d k=%d solver2=%s solver3=%s "
            "nodes=%s seconds=%.3f match=%s"
            % (b, k, rec["solver2_outcome"], rec["solver3_outcome"],
               rec["nodes"], seconds, rec["matches"]))
        save()

    # --- bounds on k*(5,2) and k*(5,3)
    for b, key in ((2, "k_star_5_2_bounds"), (3, "k_star_5_3_bounds")):
        cells = [c for c in results["cells"] if c["b"] == b]
        maker_ks = [c["k"] for c in cells if c["final_outcome"] == "maker"]
        breaker_ks = [c["k"] for c in cells if c["final_outcome"] == "breaker"]
        trivial_from = results["trivial_breaker_bounds"][str(b)]["trivial_breaker_from_k"]
        lo = max(maker_ks) if maker_ks else None
        hi_candidates = breaker_ks + [trivial_from]
        hi = min(hi_candidates) - 1
        results[key] = [lo, hi]
        save()

    # --- aggregate checks
    v = results["validation"]
    x_bad = [r for r in results["crosscheck_b1"]
             if not (r["outcome_matches_solver2"]
                     and r["first_moves_match_solver2"])]
    s2_bad = [c for c in results["cells"]
              if c["solver2_crosscheck"] is not None
              and c["solver2_crosscheck"].get("matches") is False]
    clean = (not v["outcome_mismatches"] and not v["first_moves_mismatches"]
             and not v["quad_digest_mismatches"]
             and not v["d4_perm_mismatches"] and not x_bad and not s2_bad)
    blob = open(OUT, "rb").read()
    digest = hashlib.sha256(blob).hexdigest()
    log("validation: cells=%d outcome_mismatches=%d first_moves_mismatches="
        "%d quad_digest_mismatches=%d d4_perm_mismatches=%d"
        % (v["cells_checked"], len(v["outcome_mismatches"]),
           len(v["first_moves_mismatches"]),
           len(v["quad_digest_mismatches"]),
           len(v["d4_perm_mismatches"])))
    log("crosscheck b=1 mismatches: %d ; solver2 crosscheck disagreements: %d"
        % (len(x_bad), len(s2_bad)))
    for c in results["cells"]:
        log("FINAL b=%d k=%d outcome=%s attempts=%d"
            % (c["b"], c["k"], c["final_outcome"], len(c["attempts"])))
    log("k*(5,2) bounds = %s ; k*(5,3) bounds = %s"
        % (results["k_star_5_2_bounds"], results["k_star_5_3_bounds"]))
    log("wrote %s (%d bytes)" % (OUT, len(blob)))
    log("sha256(output/n5_b23_results.json) = %s" % digest)
    log("total wall clock: %.1f s" % (time.perf_counter() - t_start))
    print("SHA256:" + digest)
    sys.exit(0 if clean else 1)


if __name__ == "__main__":
    main()
