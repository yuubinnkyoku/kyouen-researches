"""Turn the monitor snapshots + solver records into the end-of-run estimate.

Reads (read-only):  ../independent_sat/results_long.jsonl, progress_log.jsonl, verify_runs.jsonl
Writes (this directory): estimate.json, per_orbit.json
"""
import json
import math
import os
import statistics
import sys
from collections import Counter

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
SAT_DIR = os.path.abspath(os.path.join(HERE, "..", "independent_sat"))
RESULTS = os.path.join(SAT_DIR, "results_long.jsonl")
LOG = os.path.join(HERE, "progress_log.jsonl")
VERIFY = os.path.join(HERE, "verify_runs.jsonl")
OUT_EST = os.path.join(HERE, "estimate.json")
OUT_ORB = os.path.join(HERE, "per_orbit.json")

TOTAL_ORBITS = 86
sys.path.insert(0, SAT_DIR)
from sat_common import Geom, load_reps  # noqa: E402


def read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8", errors="replace") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                out.append(json.loads(ln))
            except Exception:
                pass
    return out


def main():
    geom = Geom()
    reps = load_reps()
    recs = read_jsonl(RESULTS)
    by_orbit = {}
    for r in recs:
        if isinstance(r.get("orbit"), int):
            by_orbit[r["orbit"]] = r
    snaps = read_jsonl(LOG)
    verify = read_jsonl(VERIFY)
    # de-duplicate own verification records (the script was re-run during the session)
    seen, vdedup = set(), []
    for v in verify:
        key = (v.get("kind"), v.get("case"), v.get("wall"))
        if key in seen:
            continue
        seen.add(key)
        vdedup.append(v)
    verify = vdedup

    # ---- per-orbit structural facts + observed record
    per_orbit = []
    for i in range(TOTAL_ORBITS):
        E = reps[i]
        mult = Counter(geom.class_of_point[e] for e in E)
        covE = set()
        for e in E:
            for li in geom.line_of_point[e]:
                if li not in geom.spread_set:
                    covE.add(li)
        M = 350 - len(covE)
        cand = 1
        for c in range(50):
            cand *= (8 - mult.get(c, 0))          # exact encoding: one non-extra per class
        r = by_orbit.get(i, {})
        per_orbit.append({
            "orbit": i, "extras": E, "M_required_lines": M, "waste_budget": 350 - M,
            "mult_pattern": sorted(mult.values(), reverse=True),
            "candidate_sets": str(cand),
            "in_long_run": i in by_orbit,
            "status": r.get("status"), "seconds": r.get("seconds"),
            "conflicts": r.get("conf_budget_used"),
            "conf_per_sec": (round(r["conf_budget_used"] / r["seconds"], 1)
                             if r.get("seconds") else None),
        })
    with open(OUT_ORB, "w", encoding="utf-8") as f:
        json.dump(per_orbit, f, indent=1)

    # ---- state
    confs = [int(r.get("conf_budget_used") or 0) for r in by_orbit.values()]
    secs = [float(r.get("seconds") or 0) for r in by_orbit.values()]
    status = Counter(r.get("status") for r in by_orbit.values())
    last_snap = snaps[-1] if snaps else {}
    span = round(last_snap.get("epoch", 0) - snaps[0]["epoch"], 1) if len(snaps) >= 2 else None
    rate_loaded = (sum(confs) / sum(secs)) if sum(secs) else None
    cand_by_pattern = {}
    for p in per_orbit:
        cand_by_pattern[str(tuple(p["mult_pattern"]))] = {
            "candidate_sets": p["candidate_sets"],
            "n_orbits": sum(1 for q in per_orbit
                            if q["mult_pattern"] == p["mult_pattern"]),
        }

    # ---- censored survival bound: 0 resolutions in n runs of B conflicts each
    B = statistics.median(confs) if confs else None
    n = len(confs)
    surv = {}
    if B and n:
        p_ub = 3.0 / n                                # rule of three, 95%
        lam_ub = -math.log(1 - p_ub) / B               # per conflict
        surv = {
            "B_conflicts": B, "n_runs": n, "resolutions": 0,
            "p_resolve_by_B_upper95": round(p_ub, 4),
            "lambda_per_conflict_upper95": lam_ub,
            "median_conflicts_lower95": round(math.log(2) / lam_ub) if lam_ub > 0 else None,
            "mean_conflicts_lower95": round(1 / lam_ub) if lam_ub > 0 else None,
            "assumption": "exponential (constant-hazard) survival, orbits exchangeable",
        }

    # ---- conflict-rate decay from the longest own run (measures clause-DB slowdown)
    decay = None
    long_run = None
    for v in verify:
        if v.get("kind") == "solver" and v.get("chunks"):
            if long_run is None or len(v["chunks"]) > len(long_run["chunks"]):
                long_run = v
    if long_run:
        pts, prev_c, prev_t = [], 0, 0.0
        for c in long_run["chunks"]:
            dt = c["elapsed"] - prev_t
            dc = (c.get("actual_conflicts") or 0) - prev_c
            if dt > 0 and dc > 0:
                pts.append({"cum_conflicts": c["actual_conflicts"],
                            "chunk_rate": round(dc / dt, 1)})
            prev_c, prev_t = (c.get("actual_conflicts") or 0), c["elapsed"]
        decay = {"case": long_run["case"], "n_chunks": len(long_run["chunks"]),
                 "first_chunk_rate": pts[0]["chunk_rate"] if pts else None,
                 "last_chunk_rate": pts[-1]["chunk_rate"] if pts else None,
                 "points": pts}
        xs = [math.log(p["cum_conflicts"]) for p in pts]
        ys = [math.log(p["chunk_rate"]) for p in pts]

        def fit(xs, ys):
            n = len(xs)
            mx, my = sum(xs) / n, sum(ys) / n
            sxx = sum((x - mx) ** 2 for x in xs)
            sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            if sxx <= 0:
                return None
            alpha = -sxy / sxx
            return alpha, math.exp(my + alpha * mx)

        steady = [(x, y) for x, y, p in zip(xs, ys, pts) if p["cum_conflicts"] >= 500000]
        for label, xy in (("all_chunks", list(zip(xs, ys))), ("steady_state_ge_500k", steady)):
            if len(xy) >= 3:
                r = fit([a for a, _ in xy], [b for _, b in xy])
                if r:
                    alpha, a0 = r
                    decay[label] = {
                        "alpha": round(alpha, 3),
                        "fitted_rate_at": {("%.0f" % C): round(a0 * C ** (-alpha), 1)
                                           for C in (1e6, 1e7, 3e7, 1e8)},
                    }
        decay["model"] = "rate(c) = a * c^(-alpha); wall to reach C conflicts ~ C/rate(C)"
        decay["note"] = ("own CaDiCaL run of orbit 0; the first ~340k conflicts are slow "
                         "(startup), so the steady-state fit is the meaningful one")

    # ---- projections: wall time for the full 86-orbit sweep at 14 workers
    def wall_hours(C, workers=14, rate=rate_loaded):
        return round(TOTAL_ORBITS * C / (workers * rate) / 3600.0, 2)

    proj = []
    for C in (1e7, 2e7, 5e7, 1e8, 5e8):
        proj.append({"conflicts_per_orbit": C,
                     "wall_hours_at_14w_loaded": wall_hours(C),
                     "cpu_hours": round(TOTAL_ORBITS * C / rate_loaded / 3600.0, 1)})
    # decay-adjusted: rate(c) = a*c^-alpha (steady-state fit of the 300 s probe)
    ss = (decay or {}).get("steady_state_ge_500k") or {}
    alpha = ss.get("alpha")
    if alpha is not None:
        # recover a from the fit table (rate at 1e6 conflicts)
        r1 = ss.get("fitted_rate_at", {}).get("1000000")
        if r1:
            a0 = r1 * (1e6 ** alpha)
            decay["decay_adjusted_projection"] = []
            for C in (7.5e6, 1e7, 3e7, 5e7, 1e8):
                rate_C = a0 * C ** (-alpha)
                t1_h = (C / rate_C) / (1 + alpha) / 3600.0     # one orbit, superlinear
                decay["decay_adjusted_projection"].append({
                    "conflicts_per_orbit": C,
                    "rate_at_C_conflicts_per_s": round(rate_C, 1),
                    "hours_per_orbit": round(t1_h, 2),
                    "full_sweep_wall_hours_14w": round(86 * t1_h / 14, 1),
                })

    est = {
        "generated": __import__("datetime").datetime.now().astimezone().isoformat(
            timespec="seconds"),
        "last_monitor_poll": last_snap.get("ts"),
        "n_snapshots": len(snaps),
        "monitor_window_s": span,
        "state_at_last_snapshot": {
            "n_records": len(by_orbit), "orbits_total": TOTAL_ORBITS,
            "orbits_covered": len(by_orbit),
            "coverage_frac": round(len(by_orbit) / TOTAL_ORBITS, 4),
            "status_counts": dict(status),
            "conflicts_total": sum(confs),
            "cpu_seconds_total": round(sum(secs), 1),
            "cpu_hours_total": round(sum(secs) / 3600.0, 2),
            "conflicts_per_orbit": {"min": min(confs), "median": B, "max": max(confs)},
            "seconds_per_orbit": {"min": round(min(secs), 1),
                                  "median": round(statistics.median(secs), 1),
                                  "max": round(max(secs), 1)},
            "conflicts_per_sec_aggregate": round(rate_loaded, 1),
        },
        "parent_run_configuration": {
            "job": "long", "wall_s": 1200, "conf_cap": 30000000, "workers": 14,
            "max_chunk": 100000, "mode": "exact", "cap_k": 4, "cover_card": 1,
            "results_file": RESULTS,
        },
        "candidate_space": {
            "transversal_space": "8^50 = %s" % (8 ** 50),
            "per_orbit_exact_candidates": cand_by_pattern,
            "note": "one non-extra point per spread class; extras are units",
        },
        "survival_bound": surv,
        "conflict_rate_decay": decay,
        "projections": proj,
        "full_sweep_if_completed": {
            "conflicts": 86 * B if B else None,
            "cpu_hours": round(86 * statistics.median(secs) / 3600.0, 1) if secs else None,
            "wall_hours_waves": round(86 / 14 * statistics.median(secs) / 3600.0, 2) if secs else None,
        },
        "controls": [{"case": v.get("case"), "status": v.get("status"),
                      "expect": v.get("expect"), "matches_expect": v.get("matches_expect"),
                      "size": v.get("size"), "blocking": v.get("blocking"),
                      "n_uncovered": v.get("n_uncovered"),
                      "seconds": v.get("seconds"), "conflicts": v.get("conf_actual"),
                      "conf_per_sec": v.get("conf_per_sec"),
                      "resume_ratio": v.get("resume_ratio"),
                      "cnf_model_ok": v.get("cnf_model_ok")}
                     for v in verify if v.get("kind") == "solver"],
        "static_checks": [{"case": v.get("case"), "status": v.get("status")}
                          for v in verify if v.get("kind") == "static"],
    }
    with open(OUT_EST, "w", encoding="utf-8") as f:
        json.dump(est, f, indent=1)
    print(json.dumps(est, indent=1))


if __name__ == "__main__":
    main()
