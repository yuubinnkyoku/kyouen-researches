"""Driver for the n=5 D4-canonical attempt (solver3).

What it does, in order:

1. builds ``solver3`` into ``%TEMP%\\mb_solver3.exe`` (never into the repo);
2. cross-checks the forbidden-quadruple digests of solver3 against
   ``output/results.json`` for n = 3, 4, 5 (and asserts 8 D4 permutations);
3. validates solver3 against **every** completed cell of
   ``output/results.json`` (n=3 all k=1..5 x b=1..3, n=4 all k=1..7 x
   b=1..3): outcome *and* full ``first_moves_winning`` list must match
   exactly — this is what catches a broken canonicalization;
4. re-runs n=5, b=1 cells k=5,6,7,9 with solver3 and asserts the outcomes
   (and first-move lists) match solver2's record in ``n5_results.json``;
5. attacks k=8 with escalating budgets:
     quaddeg@80M -> (if limit) quaddeg@160M when the RAM guard allows
     -> (if still limit) flex@80M, center@80M; stops at the first
     non-limit outcome;
6. writes ``output/n5_canonical.json`` after every attempt/cell.

``output/n5_canonical.json`` contains **no timing field at all**; every
runtime is printed to stdout.  Node/TT counters are deterministic for a
fixed configuration (the only environment branch is the RAM guard for the
160M attempt; on this machine it is stable).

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
BIN = os.path.join(os.environ.get("TEMP", "."), "mb_solver3.exe")
RESULTS = os.path.join(HERE, "output", "results.json")
N5_SOLVER2 = os.path.join(HERE, "output", "n5_results.json")
OUT = os.path.join(HERE, "output", "n5_canonical.json")

# Fixed, deterministic search configuration.
ORDER_MAKER = "quaddeg"
ORDER_BREAKER = "quaddeg"

VALID = {"maxnodes": 1_000_000_000, "maxtt": 30_000_000, "maxsec": 280}
VALID_TIMEOUT = 300
CROSS = {"maxnodes": 10_000_000_000, "maxtt": 30_000_000, "maxsec": 1150}
CROSS_TIMEOUT = 1250
K8_MAXSEC = 1700
K8_TIMEOUT = 1800
K8_PLAN = [("quaddeg", 80_000_000), ("quaddeg", 160_000_000),
           ("flex", 80_000_000), ("center", 80_000_000)]
CROSS_K = (5, 6, 7, 9)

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


def build_solver3():
    if os.path.exists(BIN):
        os.remove(BIN)
    r = subprocess.run([GO, "build", "-o", BIN, "."],
                       cwd=SOLVER3_DIR, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("go build failed:\n" + r.stdout + r.stderr)
    stray = [os.path.join(dp, f)
             for dp, _, fs in os.walk(HERE) for f in fs
             if f.lower().endswith(".exe") and os.path.join(dp, f) != BIN]
    if stray:
        raise SystemExit("binary left inside the repo: %r" % stray)
    log("built %s" % BIN)


def run_solver(n, k, b, limits, timeout, order, extra=()):
    cmd = [BIN, "--n", str(n), "--k", str(k), "--b", str(b),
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
    proc = subprocess.run([BIN, "--n", str(n), "--print-quads"],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit("--print-quads failed for n=%d: %s" % (n, proc.stderr))
    data = json.loads(proc.stdout.strip().splitlines()[-1])
    return data["nquads"], data["sha256"], data["d4_perms"]


# ---------------------------------------------------------------------- main
def main():
    t_start = time.perf_counter()
    build_solver3()
    ref = json.load(open(RESULTS, encoding="utf-8"))
    ref_cells = {(c["n"], c["k"], c["b"]): c for c in ref["cells"]}
    solver2_n5 = {c["k"]: c for c in
                  json.load(open(N5_SOLVER2, encoding="utf-8"))["cells"]}

    results = {
        "experiment": "maker-breaker-20261212",
        "method": ("solver3: solver2 DFS minimax + D4-canonical "
                   "transposition keys; the pair (makerMask, breakerMask) "
                   "is minimized over the 8-element dihedral orbit as the "
                   "packed value maker<<n^2|breaker (lexicographic min on "
                   "(maker, breaker)); sideToMove/claimsLeft are invariant "
                   "and pass through; moves expand from the canonical "
                   "representative and successors are canonicalized by "
                   "their own eval"),
        "config": {
            "order_maker": ORDER_MAKER,
            "order_breaker": ORDER_BREAKER,
            "validation_limits": dict(VALID),
            "crosscheck_limits": dict(CROSS),
            "k8_maxsec": K8_MAXSEC,
            "k8_plan": [{"order": o, "maxtt": t} for o, t in K8_PLAN],
            "k8_plan_rule": ("attempts run in order while the outcome is "
                             "limit; stop at the first maker/breaker"),
            "ram_rule_160m": RAM_RULE,
            "tt_entry_bytes": 9,
            "tt_capacity_rule": ("slots = smallest power of two > "
                                 "entries*10/7; steady bytes = 9*slots; "
                                 "rehash peak = 1.5x"),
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
        "crosscheck": [],
        "k8_attempts": [],
        "k8_final": None,
        "k_star_5_1_bounds": None,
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
        got, seconds = run_solver(n, k, b, VALID, VALID_TIMEOUT,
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

    # --- cross-check solver3 against solver2's n=5 record
    for k in CROSS_K:
        want = solver2_n5[k]
        got, seconds = run_solver(5, k, 1, CROSS, CROSS_TIMEOUT,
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
        results["crosscheck"].append(rec)
        log("crosscheck k=%d outcome=%s (solver2=%s) nodes=%s tt=%s "
            "seconds=%.3f match=%s"
            % (k, rec["outcome"], rec["solver2_outcome"], rec["nodes"],
               rec["tt_entries"], seconds,
               rec["outcome_matches_solver2"]
               and rec["first_moves_match_solver2"]))
        save()

    # --- k=8 escalation plan
    total_phys, free_phys = memory_status()
    for idx, (order, maxtt) in enumerate(K8_PLAN):
        if idx > 0 and results["k8_final"] is not None:
            break
        ram_ok = True
        if maxtt > 80_000_000:
            ram_ok = (total_phys >= RAM_MIN_TOTAL
                      and free_phys >= RAM_MIN_FREE)
            if not ram_ok:
                results["notes"].append(
                    "maxtt=%d attempt skipped: %s (total=%d free=%d)"
                    % (maxtt, RAM_RULE, total_phys, free_phys))
                continue  # cheaper ordering attempts still apply
        limits = {"maxnodes": 10_000_000_000, "maxtt": maxtt,
                  "maxsec": K8_MAXSEC}
        slots, steady, peak = tt_geometry(maxtt)
        got, seconds = run_solver(5, 8, 1, limits, K8_TIMEOUT, order,
                                  extra=("--first-moves",))
        attempt = {"order": order, "maxtt": maxtt, "maxsec": K8_MAXSEC,
                   "outcome": got["outcome"], "nodes": got.get("nodes"),
                   "tt_hits": got.get("tt_hits"),
                   "tt_entries": got.get("tt_entries"),
                   "status": got["status"],
                   "first_moves_winning": got.get("first_moves_winning"),
                   "tt_slots": slots, "tt_bytes_steady": steady,
                   "tt_bytes_rehash_peak": peak}
        if maxtt > 80_000_000:
            attempt["ram_guard_ok"] = ram_ok
        results["k8_attempts"].append(attempt)
        log("k=8 attempt order=%s maxtt=%d outcome=%s nodes=%s tt=%s "
            "seconds=%.3f status=%s (tt steady %.2f GiB, peak %.2f GiB)"
            % (order, maxtt, attempt["outcome"], attempt["nodes"],
               attempt["tt_entries"], seconds, attempt["status"],
               steady / (1 << 30), peak / (1 << 30)))
        if got["outcome"] != "limit":
            results["k8_final"] = got["outcome"]
        save()

    if results["k8_final"] is None:
        results["k8_final"] = "limit"
        results["notes"].append(
            "k=8 exhausted every planned budget without a proof")

    # --- bounds on k*(5,1)
    maker_ks = [r["k"] for r in results["crosscheck"]
                if r["outcome"] == "maker"]
    breaker_ks = [r["k"] for r in results["crosscheck"]
                  if r["outcome"] == "breaker"]
    if results["k8_final"] == "maker":
        maker_ks.append(8)
    elif results["k8_final"] == "breaker":
        breaker_ks.append(8)
    lo = max(maker_ks) if maker_ks else None
    hi = (min(breaker_ks) - 1) if breaker_ks else None
    results["k_star_5_1_bounds"] = [lo, hi]
    save()

    # --- aggregate checks
    v = results["validation"]
    x_bad = [r for r in results["crosscheck"]
             if not (r["outcome_matches_solver2"]
                     and r["first_moves_match_solver2"])]
    clean = (not v["outcome_mismatches"] and not v["first_moves_mismatches"]
             and not v["quad_digest_mismatches"]
             and not v["d4_perm_mismatches"] and not x_bad)
    blob = open(OUT, "rb").read()
    digest = hashlib.sha256(blob).hexdigest()
    log("validation: cells=%d outcome_mismatches=%d first_moves_mismatches="
        "%d quad_digest_mismatches=%d d4_perm_mismatches=%d"
        % (v["cells_checked"], len(v["outcome_mismatches"]),
           len(v["first_moves_mismatches"]),
           len(v["quad_digest_mismatches"]),
           len(v["d4_perm_mismatches"])))
    log("crosscheck mismatches: %d" % len(x_bad))
    log("k8_final=%s attempts=%d" % (results["k8_final"],
                                     len(results["k8_attempts"])))
    log("k*(5,1) bounds = %s" % (results["k_star_5_1_bounds"],))
    log("wrote %s (%d bytes)" % (OUT, len(blob)))
    log("sha256(output/n5_canonical.json) = %s" % digest)
    log("total wall clock: %.1f s" % (time.perf_counter() - t_start))
    print("SHA256:" + digest)
    sys.exit(0 if clean else 1)


if __name__ == "__main__":
    main()
