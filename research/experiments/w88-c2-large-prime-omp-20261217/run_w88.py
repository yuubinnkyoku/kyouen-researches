#!/usr/bin/env python3
"""W88: C2 boundary check for p ~ 20000 (one p=1 mod 4, one p=3 mod 4).

Measures, without global edge files:
  - primality (deterministic trial division, p < 20000)
  - W84 integer boundary prediction k*(p) and K1_pred = k* - 1
  - actual local top-window clauses vs template F(k,W) at k*-1 and k*
    (local_window.compare, exact integer det4 and sum(t)==0 mod p)
  - local-window solver statuses under conf_budget (not full-CNF K1_contig)

Full-CNF K1_contig (W57/W86 pipeline) needs the global edge file; its
generation is O(p^3) and timed out the budget, so K1_contig stays UNKNOWN.
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "research/experiments/w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(REPO / "research/experiments/w84-c2-mod4-mechanism-omp-20261217"))
import lib  # noqa: E402
from local_window import compare, pred_kstar  # noqa: E402

OUT = REPO / "research/experiments/cross-prime-k-window-20261118/output"
PRIMES = [19993, 19991]  # 19993 = 1 mod 4 (mod 8 = 1), 19991 = 3 mod 4 (mod 8 = 7)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def local_rows_actual(p: int, k: int, W: int) -> set[tuple[int, ...]]:
    from local_window import actual_window_local
    return actual_window_local(p, k, W)


def solve_status(clauses, budget: int) -> dict:
    from pysat.solvers import Cadical195
    t0 = time.time()
    with Cadical195(bootstrap_with=[list(c) for c in clauses]) as s:
        s.conf_budget(budget)
        r = s.solve_limited()
        conf = s.accum_stats().get("conflicts")
    status = "UNSAT" if r is False else ("SAT" if r else "UNKNOWN")
    return {"status": status, "conflicts": conf,
            "seconds": round(time.time() - t0, 3)}


def run(p: int) -> dict:
    t_start = datetime.now(timezone.utc).isoformat()
    t0 = time.time()
    factor = 3 if p % 4 == 3 else 1
    ks = pred_kstar(p)
    W_prev = (ks - 1 + 4) // 3
    W_at = (ks + 4) // 3
    tpl_prev = compare(p, ks - 1, W_prev)
    tpl_at = compare(p, ks, W_at)

    # Solver check on the local window clauses only (supplementary).
    act_prev = local_rows_actual(p, ks - 1, W_prev)
    act_at = local_rows_actual(p, ks, W_at)
    mod_prev = lib.window_model(ks - 1, W_prev)
    mod_at = lib.window_model(ks, W_at)
    solver = {
        "actual_kstar_minus_1": {
            "budget_10": solve_status(act_prev, 10),
            "budget_100000": solve_status(act_prev, 100000),
        },
        "actual_kstar": {
            "budget_10": solve_status(act_at, 10),
            "budget_10000": solve_status(act_at, 10000),
        },
        "template_kstar_minus_1": {
            "budget_100000": solve_status(mod_prev, 100000),
        },
        "template_kstar": {
            "budget_10000": solve_status(mod_at, 10000),
        },
    }

    sqrt_p = p ** 0.5
    kstar_ratio = ks / sqrt_p
    k1_pred_ratio = (ks - 1) / sqrt_p
    target = 3 ** 0.5 / 2 if p % 4 == 3 else 0.5
    rec = {
        "p": p,
        "p_is_prime": is_prime(p),
        "p_mod_4": p % 4,
        "p_mod_8": p % 8,
        "sqrt_p": round(sqrt_p, 6),
        "threshold_factor": factor,
        "predicted_kstar": ks,
        "predicted_K1_contig": ks - 1,
        "boundary_check": {
            "(2k*+1)^2": (2 * ks + 1) ** 2,
            "(2k*-1)^2": (2 * (ks - 1) + 1) ** 2,
            "factor*p": factor * p,
            "satisfies": (2 * (ks - 1) + 1) ** 2 < factor * p <= (2 * ks + 1) ** 2,
        },
        "predicted_K1_contig_over_sqrt": round(k1_pred_ratio, 6),
        "predicted_kstar_over_sqrt": round(kstar_ratio, 6),
        "asymptotic_target": round(target, 6),
        "diff_K1_pred_to_target": round(k1_pred_ratio - target, 6),
        "diff_kstar_to_target": round(kstar_ratio - target, 6),
        "template_check": {
            "kstar_minus_1": tpl_prev,
            "kstar": tpl_at,
        },
        "local_window_solver": solver,
        "K1_contig": None,
        "K1_contig_status": "UNKNOWN",
        "K1_contig_reason": "global edge file not generated within budget "
                            "(O(p^3) enumerator; estimated > 60 min per prime)",
        "seconds": round(time.time() - t0, 2),
        "start_utc": t_start,
        "end_utc": datetime.now(timezone.utc).isoformat(),
    }
    return rec


def main() -> int:
    import pysat
    recs = []
    for p in PRIMES:
        rec = run(p)
        rec["pysat_version"] = pysat.__version__
        rec["python_version"] = sys.version.split()[0]
        recs.append(rec)
        print(f"p={p} prime={rec['p_is_prime']} mod4={rec['p_mod_4']} "
              f"mod8={rec['p_mod_8']} k*={rec['predicted_kstar']} "
              f"K1_pred={rec['predicted_K1_contig']} "
              f"K1_pred/sqrt={rec['predicted_K1_contig_over_sqrt']:.6f} "
              f"target={rec['asymptotic_target']:.6f} "
              f"tpl_prev={rec['template_check']['kstar_minus_1']['match']} "
              f"tpl_at={rec['template_check']['kstar']['match']} "
              f"local_prev={rec['local_window_solver']['actual_kstar_minus_1']['budget_100000']['status']} "
              f"local_at_10={rec['local_window_solver']['actual_kstar']['budget_10']['status']} "
              f"local_at_10k={rec['local_window_solver']['actual_kstar']['budget_10000']['status']} "
              f"sec={rec['seconds']}", flush=True)
    obj = {
        "work": "W88: C2 boundary check at p ~ 20000 (p=1 mod 4 and p=3 mod 4)",
        "date": "2026-12-17",
        "method": "W84 local_window.compare + local-window Cadical195; "
                  "no global edge file, full-CNF K1_contig UNKNOWN",
        "primes": recs,
    }
    out = OUT / "w88_large_prime_omp.json"
    out.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
