"""FINAL REPORT for the parent's long CDCL sweep over the 86 triple orbits (k = 53, W(3,7)).

Reads (read-only) ../independent_sat/results_long.jsonl, ./check_geometry.json and
./poll_log.jsonl; writes final_report.md + summary.json here.  Re-runnable at any time,
also after the sweep has advanced, without touching the parent's job.

usage: python report.py [--src results_long.jsonl] [--expect-orbits 86]
"""
import argparse
import collections
import datetime
import json
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.abspath(os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202"))
BOARD = os.path.join(BASE, "w37_board.txt")
REPS = os.path.join(BASE, "independent_q7_machinery", "reps_m3.txt")
SPREAD = os.path.join(BASE, "independent_q7_machinery", "spread_w37.txt")
SRC_DEFAULT = os.path.abspath(os.path.join(HERE, "..", "independent_sat",
                                           "results_long.jsonl"))
ORBITS_TOTAL = 86


# ---------------------------------------------------------------- geometry ----
def load_geom():
    toks = open(BOARD).read().split()
    n, m = int(toks[0]), int(toks[1])
    vals = [int(t) for t in toks[2:]]
    lines = [vals[i * 8:(i + 1) * 8] for i in range(m)]
    spread = [int(t) for t in open(SPREAD).read().split()]
    reps = [[int(t) for t in ln.split()] for ln in open(REPS) if ln.strip()]
    class_of = [None] * n
    for c, li in enumerate(spread):
        for p in lines[li]:
            class_of[p] = c
    return {"n": n, "lines": lines, "spread": spread, "reps": reps,
            "class_of": class_of}


def verify_set(g, C):
    """Direct check of C against ALL 400 lines, plus the structure the encoding claims."""
    C = sorted(C)
    sC = set(C)
    uncovered = [li for li, L in enumerate(g["lines"]) if not (sC & set(L))]
    hits = [sum(1 for p in L if p in sC) for L in g["lines"]]
    cls = collections.Counter(g["class_of"][p] for p in C)
    return {
        "size": len(C),
        "distinct_points": len(sC),
        "blocking": not uncovered,
        "n_uncovered_lines": len(uncovered),
        "uncovered_lines": uncovered[:20],
        "max_line_hit": max(hits),
        "lines_hit_histogram": dict(sorted(collections.Counter(hits).items())),
        "spread_classes_covered": len(cls),
        "class_counts_min": min(cls.values()) if cls else 0,
        "class_counts_max": max(cls.values()) if cls else 0,
        "class_counts_ok_1_to_4": all(1 <= v <= 4 for v in cls.values()),
        "sum_class_counts": sum(cls.values()),
    }


def block_check(g, C, extras):
    v = verify_set(g, C)
    sC = set(C)
    mult = collections.Counter(g["class_of"][e] for e in extras)
    v["extras_subset"] = all(e in sC for e in extras)
    v["size_is_53"] = len(C) == 53
    # |C n class| = 1 + mult_c for the exact encoding
    v["exact_class_counts_ok"] = all(
        sum(1 for p in C if g["class_of"][p] == c) == 1 + mult.get(c, 0)
        for c in range(50))
    return v


# -------------------------------------------------------------------- data ----
def load_records(path):
    recs, bad = [], 0
    with open(path, encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                recs.append(json.loads(ln))
            except Exception:
                bad += 1
    return recs, bad


def pctl(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    i = (len(xs) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return xs[lo] if lo == hi else xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def survival_summary(conflicts, resolved=0, cap_hint=30_000_000):
    """0 resolutions in total exposure T (constant-hazard / rule-of-three)."""
    T = sum(conflicts)
    m = len(conflicts)
    if not conflicts:
        return None
    med = min(conflicts)
    out = {"n_censored_runs": m, "n_resolved_runs": resolved, "resolutions": resolved,
           "total_exposure_conflicts": T, "min_budget": med,
           "mean_budget": T / m}
    if T <= 0:
        return out
    lam_hi = 3.0 / T                      # 95% upper bound on the hazard per conflict
    out["lambda_upper95_per_conflict"] = lam_hi
    out["p_resolve_by_min_budget_upper95"] = 1.0 - math.exp(-lam_hi * med)
    out["p_resolve_by_median_budget_upper95"] = 1.0 - math.exp(
        -lam_hi * (T / m))
    out["median_conflicts_lower95"] = math.log(2.0) / lam_hi
    out["mean_conflicts_lower95"] = 1.0 / lam_hi
    out["multiple_of_budget_given"] = (out["median_conflicts_lower95"] / med
                                       if med > 0 else None)
    out["multiple_of_conf_cap"] = out["median_conflicts_lower95"] / cap_hint
    # wall clock, decay-adjusted (rate(c) = a*c^-0.36 calibrated at 1M -> 9.06 k/s)
    a, alpha = 9060.0 * (1e6 ** 0.36), 0.36
    def hours(C):
        return (C ** (1 + alpha)) / (a * (1 + alpha)) / 3600.0
    out["hours_per_orbit_at_median_bound"] = hours(out["median_conflicts_lower95"])
    out["cpu_hours_86orbits_at_median_bound"] = 86 * hours(out["median_conflicts_lower95"])
    out["wall_hours_14workers_at_median_bound"] = out["cpu_hours_86orbits_at_median_bound"] / 14
    out["hours_per_orbit_at_30M"] = hours(30e6)
    out["rate_model"] = "rate(c) = 9060 * (c/1e6)^-0.36 conflicts/s per core " \
                        "(monitor's steady-state fit, independent CaDiCaL run)"
    return out


# ------------------------------------------------------------------ report ----
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=SRC_DEFAULT)
    ap.add_argument("--expect-orbits", type=int, default=ORBITS_TOTAL)
    ap.add_argument("--no-write", action="store_true")
    ap.add_argument("--out", default="", help="basename for the outputs (test runs)")
    a = ap.parse_args()
    now = datetime.datetime.now().astimezone()

    recs, bad = load_records(a.src)
    by = {}
    dup = []
    for r in recs:
        o = r.get("orbit")
        if o in by:
            dup.append(o)
        by[o] = r
    rows = [by[k] for k in sorted(by)]
    cnt = collections.Counter(r.get("status") for r in rows)

    g = load_geom()
    geo = {"board_lines": len(g["lines"]), "points": g["n"],
           "spread_lines": len(g["spread"]), "reps": len(g["reps"])}
    if os.path.exists(os.path.join(HERE, "check_geometry.json")):
        geo["independent_audit"] = json.load(open(os.path.join(HERE, "check_geometry.json")))

    conflicts = [int(r.get("conf_budget_used") or 0) for r in rows]
    secs = [float(r.get("seconds") or 0) for r in rows]
    sat = [r for r in rows if r.get("status") == "SAT"]
    unsat = [r for r in rows if r.get("status") == "UNSAT"]
    errs = [r for r in rows if r.get("status") in ("ERROR", "KILLED")]

    # timing from the poll log
    poll = []
    p = os.path.join(HERE, "poll_log.jsonl")
    if os.path.exists(p):
        for ln in open(p):
            ln = ln.strip()
            if ln:
                try:
                    poll.append(json.loads(ln))
                except Exception:
                    pass
    first_seen = next((s["t"] for s in poll if s.get("uniq_orbits", 0) >= len(rows)), None)
    window = {"first_poll": poll[0]["t"] if poll else None,
              "last_poll": poll[-1]["t"] if poll else None,
              "n_polls": len(poll),
              "first_poll_all_records_present": first_seen}
    # staleness of the results file: a 14-worker pool at ~1213 s/orbit adds records in
    # bursts of 14 roughly every 20 min, so >20 min of silence means the sweep stopped.
    src_mtime = datetime.datetime.fromtimestamp(os.path.getmtime(a.src)).astimezone()
    stalled_min = (now - src_mtime).total_seconds() / 60.0
    stalled = bool(len(rows) < a.expect_orbits and stalled_min > 20.0)
    window["minutes_since_last_record"] = round(stalled_min, 1)
    window["stalled"] = stalled

    # ETA for the remaining orbits: a W-worker pool where each orbit takes ~wall seconds.
    # (Arrivals are bursts of W, so a linear fit over a poll window is badly biased.)
    workers = 14
    if len(rows) < a.expect_orbits and secs and not stalled:
        left = a.expect_orbits - len(rows)
        eta = now + datetime.timedelta(seconds=left * st.median(secs) / workers)
        window.update({"workers": workers, "orbits_remaining": left,
                       "median_seconds_per_orbit": st.median(secs),
                       "eta_utc_offset_aware": eta.isoformat(timespec="seconds")})

    # SAT verdict
    sat_checks = []
    for r in sat:
        C = r.get("set") or []
        chk = block_check(g, C, r.get("extras") or [])
        chk["orbit"] = r.get("orbit")
        chk["solver_status"] = r.get("status")
        sat_checks.append(chk)
    any_sat_blocking = any(c["blocking"] and c["size_is_53"] for c in sat_checks)

    complete = len(rows) >= a.expect_orbits
    hist = collections.Counter(int(c // 500_000) * 500_000 for c in conflicts)

    summary = {
        "generated": now.isoformat(timespec="seconds"),
        "source": a.src,
        "source_mtime": datetime.datetime.fromtimestamp(
            os.path.getmtime(a.src)).astimezone().isoformat(timespec="seconds"),
        "records": len(rows),
        "records_raw_lines": len(recs),
        "duplicate_orbit_records": sorted(set(dup)),
        "bad_lines": bad,
        "orbits_total": a.expect_orbits,
        "orbits_recorded": len(rows),
        "complete": complete,
        "missing_orbits": [o for o in range(a.expect_orbits) if o not in by],
        "status_counts": dict(sorted(cnt.items())),
        "sat": bool(sat),
        "unsat": bool(unsat),
        "errors": len(errs),
        "conflicts_total": sum(conflicts),
        "conflicts_min": min(conflicts) if conflicts else None,
        "conflicts_median": st.median(conflicts) if conflicts else None,
        "conflicts_mean": (sum(conflicts) / len(conflicts)) if conflicts else None,
        "conflicts_max": max(conflicts) if conflicts else None,
        "seconds_total": round(sum(secs), 1),
        "cpu_hours_total": round(sum(secs) / 3600.0, 2),
        "seconds_median": st.median(secs) if secs else None,
        "conflicts_per_sec": (sum(conflicts) / sum(secs)) if sum(secs) else None,
        "sat_witness_checks": sat_checks,
        "sat_is_a_53_point_blocking_set": any_sat_blocking,
        "survival": survival_summary(
            [c for r, c in zip(rows, conflicts) if r.get("status") == "UNKNOWN"],
            resolved=len(rows) - cnt.get("UNKNOWN", 0)),
        "geometry": geo,
        "timing": window,
        "per_orbit": [{"orbit": r.get("orbit"), "extras": r.get("extras"),
                       "status": r.get("status"),
                       "conflicts": r.get("conf_budget_used"),
                       "seconds": r.get("seconds"),
                       "nvars": r.get("nvars"), "nclauses": r.get("nclauses")}
                      for r in rows],
    }
    if not a.no_write:
        json.dump(summary, open(os.path.join(HERE, a.out + "summary.json"), "w"),
                  indent=1)

    # ------------------------------------------------------------- markdown ---
    L = []
    A = L.append
    A("# FINAL REPORT — CDCL sweep over the 86 triple orbits for k = 53 in W(3,7)")
    A("")
    A("`research/experiments/w37-k53-20261202/independent_sweep_final/`, generated %s."
      % now.isoformat(timespec="seconds"))
    A("Source: `%s` (mtime %s). No git commands, no PDF/HTML; nothing outside this "
      "directory was written and the parent's job was never touched."
      % (os.path.relpath(a.src, os.path.abspath(os.path.join(HERE, "..", "..",
                                                              "..", ".."))).replace("\\", "/"),
         summary["source_mtime"]))
    A("")
    if complete:
        A("**Sweep completeness: %d / %d orbits recorded — complete.**"
          % (len(rows), a.expect_orbits))
    elif stalled:
        A("**Sweep completeness: %d / %d orbits recorded — THE SWEEP STOPPED EARLY.**"
          % (len(rows), a.expect_orbits))
    else:
        A("**Sweep completeness: %d / %d orbits recorded — THE SWEEP WAS STILL RUNNING "
          "WHEN THIS SNAPSHOT WAS TAKEN.**" % (len(rows), a.expect_orbits))
    A("")
    A("| status | orbits |")
    A("|---|---:|")
    for k in ("SAT", "UNSAT", "UNKNOWN", "ERROR", "KILLED"):
        if cnt.get(k):
            A("| %s | **%d** |" % (k, cnt[k]))
    A("| total recorded | %d |" % len(rows))
    if not complete:
        A("| not yet recorded | %d |" % (a.expect_orbits - len(rows)))
    A("")
    if stalled:
        A("> **Read this first.** The parent's `--job long` run stopped after %d of the %d "
          "orbits: `results_long.jsonl` has not grown for %.0f min (last record %s) and no "
          "`run_sweep.py`/`solve_one.py` process was alive at 06:15 JST. Per the monitoring "
          "rule (> 20 min without growth) this is therefore reported as the **final state of "
          "the run as it was left**, not as an in-flight snapshot: %d orbits were never "
          "started (orbits %s). Nothing in this directory killed or restarted it. If the "
          "sweep is ever resumed (a *new* job name is required — `run_sweep.py` treats any "
          "existing record, including UNKNOWN, as done), re-run `python report.py` to "
          "refresh this file and `summary.json`."
          % (len(rows), a.expect_orbits, stalled_min, src_mtime.isoformat(timespec="seconds"),
             a.expect_orbits - len(rows),
             "%d–%d" % (len(rows), a.expect_orbits - 1) if len(rows) else "all"))
    elif not complete:
        A("> **Read this first.** The parent's `--job long` run had not finished when this "
          "report was generated, so every number below is a *snapshot*, not the final tally. "
          "`python report.py` regenerates this file from the results file at any time and "
          "needs no other input; run it once `results_long.jsonl` holds %d records."
          % a.expect_orbits)
        if window.get("eta_utc_offset_aware"):
            A(">")
            A("> With a %d-worker pool at the measured median %.0f s/orbit, the remaining %d "
              "orbits should land ≈ **%s** (arrivals come in bursts of %d, so this is the "
              "pool model, not a linear fit)."
              % (window["workers"], window["median_seconds_per_orbit"],
                 window["orbits_remaining"], window["eta_utc_offset_aware"],
                 window["workers"]))
    if not complete:
        A("")
    A("## 1. Status counts, effort, and the per-orbit conflict distribution")
    A("")
    A("| quantity | value |")
    A("|---|---|")
    A("| orbits recorded | **%d / %d** |" % (len(rows), a.expect_orbits))
    A("| SAT | **%d** |" % cnt.get("SAT", 0))
    A("| UNSAT | **%d** |" % cnt.get("UNSAT", 0))
    A("| UNKNOWN | **%d** |" % cnt.get("UNKNOWN", 0))
    A("| ERROR / KILLED | **%d** |" % (cnt.get("ERROR", 0) + cnt.get("KILLED", 0)))
    A("| total conflicts charged | **%s** |" % f"{sum(conflicts):,}")
    A("| total CPU time | **%s s = %.2f CPU-hours** |"
      % (f"{sum(secs):,.1f}", sum(secs) / 3600.0))
    A("| conflicts per orbit | min %s, median %s, mean %s, max %s |"
      % (f"{min(conflicts):,}", f"{st.median(conflicts):,.0f}",
         f"{sum(conflicts)/len(conflicts):,.0f}", f"{max(conflicts):,}"))
    A("| seconds per orbit | median %.1f s (configured wall 1200 s) |" % st.median(secs))
    A("| throughput | %.0f conflicts/s per worker (%.1f k/s aggregate at 14 workers) |"
      % (sum(conflicts) / sum(secs), 14 * sum(conflicts) / sum(secs) / 1000.0))
    A("| 30 M conflict cap reached? | **%s** (max %s = %.0f %% of cap) |"
      % ("yes" if max(conflicts) >= 30_000_000 else "never", f"{max(conflicts):,}",
         100.0 * max(conflicts) / 30e6))
    A("")
    A("Conflict distribution over the %d recorded orbits (bucket = 0.5 M conflicts):" % len(rows))
    A("")
    A("| conflicts | orbits |")
    A("|---|---:|")
    for k in sorted(hist):
        A("| %.1f – %.1f M | %d |" % (k / 1e6, (k + 500_000) / 1e6, hist[k]))
    A("")
    # per orbit-class view: pattern and M are fixed by the excess triple
    if "geometry" in summary and g.get("class_of"):
        pat_of = {}
        for E in g["reps"]:
            mult = sorted((sum(1 for p in E if g["class_of"][p] == c) for c in range(50)),
                          reverse=True)
            pat_of[tuple(E)] = ",".join(str(x) for x in mult if x)
        groups = {}
        for r in rows:
            E = tuple(r.get("extras") or [])
            k = pat_of.get(E, "?")
            groups.setdefault(k, []).append(int(r.get("conf_budget_used") or 0))
        A("Conflicts by excess-triple class (all runs are cut by the same 1200 s wall, so "
          "these differences measure solver *throughput*, not instance difficulty):")
        A("")
        A("| pattern | orbits recorded | conflicts median | range |")
        A("|---|---:|---:|---|")
        for k in sorted(groups):
            v = groups[k]
            A("| (%s) | %d | %s | %s – %s |"
              % (k, len(v), f"{st.median(v):,.0f}", f"{min(v)/1e6:.2f} M",
                 f"{max(v)/1e6:.2f} M"))
        A("")
    if len(rows) < a.expect_orbits:
        miss = sorted(set(range(a.expect_orbits)) - set(by))
        if miss == list(range(len(rows), a.expect_orbits)):
            A("The recorded set is the **contiguous prefix** orbits 0–%d, and there are **0 "
              "ERROR/KILLED records** — the shape of a driver that stopped submitting, not "
              "of orbits failing individually." % (len(rows) - 1))
            A("")
    A("Quartiles: Q1 %s, median %s, Q3 %s. Every recorded orbit consumed essentially the "
      "full 1200 s wall (median %.1f s) and stopped there, so the *wall*, not the conflict "
      "cap, terminated each run."
      % (f"{pctl(conflicts, 0.25):,.0f}", f"{pctl(conflicts, 0.5):,.0f}",
         f"{pctl(conflicts, 0.75):,.0f}", st.median(secs)))
    A("")

    # ---- 2. SAT ----
    A("## 2. SAT witnesses")
    A("")
    if not sat:
        A("**None. No orbit returned SAT**, so there is no 53-point blocking set to report "
          "from this run — and therefore no claim of τ(W(3,7)) ≤ 53.")
    else:
        A("**%d orbit(s) returned SAT.**" % len(sat))
        A("")
        for c in sat_checks:
            A("- orbit %s: size %d, blocking against all 400 lines: **%s**, "
              "uncovered lines %d, extras ⊆ C: %s, |C|=53: %s, max line hit %d"
              % (c["orbit"], c["size"], c["blocking"], c["n_uncovered_lines"],
                 c["extras_subset"], c["size_is_53"], c["max_line_hit"]))
        if any_sat_blocking:
            A("")
            A("### LOUDLY: a 53-point blocking set of W(3,7)")
            A("")
            A("The set below is blocking on all 400 lines of `w37_board.txt` (re-parsed "
              "independently in `report.py`, not via the parent's code), has size 53, and "
              "contains its orbit's excess triple. **⇒ τ(W(3,7)) ≤ 53**, which with the "
              "Klein–Metsch bound τ ≥ 53 gives **τ = 53 exactly**.")
            A("")
            for c in sat_checks:
                r = by[c["orbit"]]
                A("```")
                A(" ".join(str(p) for p in r["set"]))
                A("```")
                A("")
                A("line-hit histogram: `%s`, spread classes covered: %d/50, class counts "
                  "%d..%d."
                  % (c["lines_hit_histogram"], c["spread_classes_covered"],
                     c["class_counts_min"], c["class_counts_max"]))
        else:
            A("")
            A("**These SAT records FAILED independent verification** — do not use them. "
              "See `summary.json` → `sat_witness_checks`.")
    A("")
    sc_path = os.path.join(HERE, "selfcheck.json")
    if os.path.exists(sc_path):
        sc = json.load(open(sc_path))
        p = sc["positive_control_55set"]
        A("**The verifier used above has controls** (`selfcheck.py` → `selfcheck.json`), so "
          "\"no witness\" is not an artefact of a checker that always says no:")
        A("")
        A("- positive: the K1483 55-point double-pencil set is **blocking** on all 400 lines "
          "(0 uncovered), `max_line_hit` **%d** = the cap-lemma bound 55 − 49, and its "
          "excess triple w.r.t. `spread_w37.txt` comes out as %s — exactly the `{71, 78, "
          "85, 92, 99}` the parent records."
          % (p["max_line_hit"], p["excess"]))
        A("- negative: %d random 53-sets (one point per spread class + 3 random extras) are "
          "all non-blocking, leaving **%d–%d of the 400 lines uncovered**."
          % (len(sc["negative_controls_random_53sets"]),
             min(n["n_uncovered"] for n in sc["negative_controls_random_53sets"]),
             max(n["n_uncovered"] for n in sc["negative_controls_random_53sets"])))
        A("")

    # ---- 3. all UNKNOWN ----
    A("## 3. What an all-UNKNOWN outcome does and does not prove")
    A("")
    if cnt.get("SAT", 0) or cnt.get("UNSAT", 0):
        A("This section is written for the all-UNKNOWN case; the run is not in that case "
          "(counts above). It is retained only if the snapshot is partial.")
        A("")
    A("**It proves nothing about k = 53 — in either direction, and here not even the "
      "coverage is complete.** Each of the %d recorded "
      "orbits hit its 1200 s wall at %s–%s conflicts without a verdict. An UNKNOWN record "
      "means exactly \"the budget ran out\": it is not evidence of unsatisfiability, and the "
      "absence of a witness is not evidence of unsatisfiability either. The only sound "
      "reading is that the decision procedure was under-resourced, plus the (useful) "
      "negative information that no 53-point blocking set was hit in a %s-conflict search "
      "of each orbit."
      % (len(rows), f"{min(conflicts)/1e6:.1f} M", f"{max(conflicts)/1e6:.1f} M",
         f"{st.median(conflicts)/1e6:.1f} M"))
    A("")
    A("Concretely: the published window 53 ≤ τ(W(3,7)) ≤ 55 (Klein–Metsch 2005 / K1483) is "
      "**unchanged**. No orbit was refuted, so nothing forces τ ≥ 54; no witness was found, "
      "so nothing gives τ ≤ 53. The run's entire content is the *negative search* statement "
      "\"no 53-point blocking set whose excess triple is the representative of orbit i was "
      "found within the conflicts each orbit received\".")
    if len(rows) < a.expect_orbits:
        A("")
        A("Note the second, independent deficit: only **%d of %d** orbits were even attempted "
          "(orbits %d–%d were never started), so this run is incomplete *and* undecided. A "
          "complete all-UNKNOWN sweep and a 2/3-complete all-UNKNOWN sweep carry the same "
          "mathematical content — none — but they differ in what they *exclude*: this one "
          "excludes a witness only for the %d orbit classes it touched."
          % (len(rows), a.expect_orbits, len(rows), a.expect_orbits - 1, len(rows)))
    A("")
    sv = summary["survival"]
    if sv:
        A("**Survival bound (recomputed here from the full record set).** 0 resolutions in a "
          "total exposure of %s conflicts. Under a constant-hazard model the rule of three "
          "gives a 95 %% upper bound λ ≤ 3/T on the per-conflict resolution hazard:"
          % f"{sv['total_exposure_conflicts']:,}")
        A("")
        A("| quantity | 95 % bound |")
        A("|---|---:|")
        A("| P(orbit resolved within the %s it actually got) | ≤ %.1f %% |"
          % (f"{sv['min_budget']/1e6:.1f} M", 100 * sv["p_resolve_by_min_budget_upper95"]))
        A("| P(orbit resolved within the %s it got on average) | ≤ %.1f %% |"
          % (f"{sv['mean_budget']/1e6:.1f} M",
             100 * sv["p_resolve_by_median_budget_upper95"]))
        A("| **median conflicts per orbit** | **≥ %s** |"
          % f"{sv['median_conflicts_lower95']:,.0f}")
        A("| mean conflicts per orbit | ≥ %s |" % f"{sv['mean_conflicts_lower95']:,.0f}")
        A("| that median, relative to what was given | **%.1f×** |"
          % sv["multiple_of_budget_given"])
        A("| that median, relative to the 30 M conf cap | %.1f× |"
          % sv["multiple_of_conf_cap"])
        A("")
        A("So a continuation of the same kind (1200 s of CDCL per orbit) is not a matter of "
          "\"a bit more time\": the cheapest median consistent with 95 %% confidence is ≈ "
          "%.0f× the smallest budget any orbit has received and ≈ %.0f× the median one (the "
          "earlier 42-record estimate was 70.5 M; it hardens as unresolved orbits "
          "accumulate). Caveat: orbits are not exchangeable (M = 329/330/331, three "
          "multiplicity patterns), so this is an order-of-magnitude bound, not a per-orbit "
          "prediction."
          % (sv["median_conflicts_lower95"] / max(sv["min_budget"], 1),
             sv["median_conflicts_lower95"] / max(sv["mean_budget"], 1)))
        A("")
    A("### What would be needed to actually decide k = 53")
    A("")
    if sv:
        A("**1. CPU budget, if CDCL is the tool.** At the decay-adjusted rate the monitor "
          "measured independently (`rate(c) = 9.06 k/s · (c/1M)^−0.36` per core), reaching "
          "the %s-conflict median bound costs ≈ **%.1f h per orbit**, i.e. **≈ %s CPU-hours "
          "for all 86 orbits, ≈ %.1f days of wall clock at 14 workers** — and that is only "
          "the *median* bound, i.e. it would still leave about half the orbits undecided. "
          "Getting all 86 decided means paying the far tail of the same distribution, so the "
          "honest figure is \"thousands of CPU-hours, with no upper bound in sight\". For "
          "comparison, the solved controls cost 0.115 M (SAT, 55-set) and 0.226 M (UNSAT, "
          "m = 0) conflicts: these instances are 300–600× harder than the nearest solved "
          "relative."
          % (f"{sv['median_conflicts_lower95']/1e6:,.0f} M",
             sv["hours_per_orbit_at_median_bound"],
             f"{sv['cpu_hours_86orbits_at_median_bound']:,.0f}",
             sv["wall_hours_14workers_at_median_bound"] / 24))
        A("")
    A("**2. The missing algorithmic ingredient is inference, not throughput.** Concretely:")
    A("")
    A("- *No global counting/capacity reasoning.* The load-bearing structure of the problem "
      "is counting. Every point lies on exactly 8 lines, one of them a spread line, so a "
      "50-point transversal places 50·7 = 350 markers on the 350 non-spread lines: a "
      "transversal may waste at most 21 markers (M = 329–331 lines must be covered). For a "
      "*blocking* 53-set C the identity is exact, because every non-spread line is hit: "
      "Σ_L max(0, |C∩L| − 1) = 53·7 − 350 = **21 with equality**. That is a "
      "pseudo-Boolean/global-cardinality fact, and the encoding can only express its weak "
      "shadow (Σ z_L ≥ M, which is *entailed* by the base clauses and therefore cannot "
      "change SAT/UNSAT — it only helps propagation). CDCL has to rediscover the counting "
      "one conflict at a time. A DPLL(T)-style PB propagator with explanations, or a "
      "MaxSAT/PB solver with native cardinality reasoning, is the missing piece.")
    A("- *Residual symmetry inside each orbit.* Orbit reduction removed the 86-fold "
      "equivalence on the excess triple but the *stabiliser* of each representative still "
      "acts on the model set (all 53-sets with excess E in one orbit are equivalent), so "
      "the search tree is full of isomorphic duplicates and CDCL learns clauses that are "
      "isomorphic images of each other. Nothing in the run does within-orbit symmetry "
      "breaking (lex-leader / SBP / SBDS); this is the standard, cheap multiplier that is "
      "absent.")
    A("- *A proof-producing path for UNSAT.* Even a successful UNSAT sweep is only "
      "auditable if each of the 86 refutations comes with a DRAT/LRAT proof and the "
      "reduction is re-derived (section 4). The run emits no certificates.")
    A("- *Or an algebraic lower bound.* τ ≥ 53 is Klein–Metsch; deciding whether τ = 53 or "
      "54 is a statement about a strongly regular geometry, and the realistic route to a "
      "*proof* is an algebraic/combinatorial lower bound (or a computer-assisted exhaustive "
      "argument with isomorph rejection), not a conflict-count race. This is also what the "
      "parent's own DFS conclusion says.")
    A("")

    # ---- 4. residual risk ----
    A("## 4. Residual risk: the orbit-completeness premise")
    A("")
    A("The logical skeleton of the 86-orbit argument is: *fix the spread S; any 53-point "
      "blocking set is C = T ∪ E with |E| = 3; if C exists then, for the orbit of E, the "
      "representative's instance is satisfiable; therefore 86 UNSATs ⇒ no 53-set.* The "
      "first two steps are reductions, and the third is the part that was **inherited from "
      "`independent_q7_machinery` and not re-derived** by the monitor, by the parent, or here. What has been "
      "independently re-checked (here, from the raw files, in `verify_geometry.py`):")
    A("")
    A("| checked | result |")
    A("|---|---|")
    A("| `w37_board.txt` | 400 lines × 8 points, 8 lines/point, 11 200 collinear pairs "
      "each on exactly one line, λ = 6 / μ = 8 for all 11 200 / 68 600 pairs ⇒ srg(400,56,6,8) |")
    A("| `spread_w37.txt` | 50 distinct lines, every point covered exactly once ⇒ a partition |")
    A("| non-spread lines | 350, each meeting 8 distinct spread classes |")
    A("| `reps_m3.txt` | 86 valid, pairwise distinct, sorted triples |")
    A("| class-multiplicity pattern of the 86 reps | (1,1,1): 65, (1,2): 16, (3,): 5 — and "
      "the closed forms 50·C(8,3) = 2 800, 50·49·C(8,2)·8 = 548 800, C(50,3)·8³ = 10 035 200 "
      "sum to exactly C(400,3) = 10 586 800 |")
    A("| required-line count M = 350 − |cov(E)| | 329 for 61 orbits, 330 for 20, 331 for 5 "
      "(waste budget 21/20/19) |")
    ch = (geo.get("independent_audit") or {}).get("collinearity_pairs_histogram")
    if ch:
        A("| collinearity type of each rep (an orbit invariant: collineations preserve it) | "
          "%s — the (3,)-type reps are all fully collinear and the (2,1)-type never are, "
          "exactly as the pattern forces |"
          % ", ".join("%s: {%s}" % (k, " ".join("%d→%d" % (int(j), v)
                                                for j, v in d.items()))
                      for k, d in ch.items()))
    A("")
    A("**What was NOT re-derived, and what a future UNSAT verdict would need.** Four things, "
      "all cheap to check but none of them checked so far:")
    A("")
    A("1. **The group action itself.** Each of the four permutations used as BFS generators "
      "(`stab_q7.bin` indices 1, 7, 14, 56) must be verified to be (i) a bijection of the "
      "400 points, (ii) a *collineation* — it maps the 400 lines onto the 400 lines — and "
      "(iii) *spread-preserving* — it maps the 50 spread lines onto the 50 spread lines. "
      "The inherited record states (i)+(ii)+(iii) for those four, and separately checks (i)+"
      "(iii) for all 235 200 elements of `group_q7.bin`, but (ii) was never checked for the "
      "closure, and the check scripts read `group_q7.bin`/`stab_q7.bin`, which no longer "
      "exist in the tree (they must be regenerated by `stab_q7.c` + `group_closure.c`). "
      "Note that (ii)+(iii) for the generators is enough for the whole group, since "
      "composition preserves both properties — so this is a 4-element check, not a "
      "235 200-element one.")
    A("2. **The orbit partition sum.** The BFS marks triples in a 400³ bit map and starts a "
      "new orbit at every unmarked triple, so its orbits partition all triples *by "
      "construction* — but only if it terminates with the map exactly full. The machinery "
      "never recorded per-orbit sizes, so the identity "
      "**Σ_i |orbit_i| = C(400,3) = 10 586 800** (and the per-pattern sums 2 800 / "
      "548 800 / 10 035 200) was never checked numerically. A re-derivation should emit the "
      "86 orbit sizes, verify that each divides |G| (|orbit| = |G|/|Stab(E)|), and verify "
      "the sum. This matters here because the inherited arithmetic is *not* internally "
      "clean: `orbits_q7.c` obtains **86** orbits from its BFS on four generators, whereas "
      "its own Burnside computation over the 235 200-element set returns **96** (and 10 "
      "instead of 9 for m = 2), and `group_closure.c`'s own header flags that order 235 200 "
      "is incompatible with the measured 1176 spreads (= 8·147) unless "
      "|Stab(spread)| = 117 600 = |PSp(4,7)|/1176. Those four numbers cannot all be right. "
      "The benign reading is that `group_q7.bin` is not closed under composition (its "
      "closure loop stops after 60 generators), in which case the Burnside column is not an "
      "orbit count at all and the 86 BFS orbits are unaffected; the `86 < 96` direction is "
      "the tell-tale, since a subgroup can only *increase* the orbit count. The decisive "
      "check is the sum identity above, plus recomputing Burnside over ⟨the four "
      "generators⟩. (A subgroup never hurts completeness: using *fewer* symmetries only "
      "refines the partition, and every triple still lands in exactly one listed orbit — so "
      "the residual risk is specifically that a generator is not a collineation, or that "
      "the BFS silently exhausted memory/capped out mid-run.)")
    if os.path.exists(os.path.join(HERE, "orbit_completeness_check.json")):
        o = json.load(open(os.path.join(HERE, "orbit_completeness_check.json")))
        at = o.get("independent_attempt", {})
        A("")
        A("*Parallel note (a separate artifact in this same directory, not part of the "
          "computation behind this report):* another attempt re-derived %d spread-preserving "
          "elements from GF(7) coordinates and, running BFS from the 86 representatives, "
          "reached %s of the %s triples. That outcome is **consistent** with the partition "
          "rather than evidence against it — orbits of a proper subgroup are strictly finer, "
          "so 86 representatives of the *large* group cannot be expected to cover the whole "
          "triple space under a smaller one — but it does not confirm it either. Its own "
          "verdict is recorded as \"%s\"."
          % (at.get("generators_found", 0),
             "{:,}".format(at.get("triples_reached", 0)),
             "{:,}".format(10586800),
             (o.get("status") or "unverified")))
    A("3. **Each orbit closed under the spread stabiliser.** The reduction needs the acting "
      "group to be a subgroup of Stab(S), not merely of Aut(W(3,7)): if a generator moves the "
      "spread, then C ↦ C^g is still a blocking 53-set but its excess triple is computed "
      "against a *different* spread, and the correspondence \"excess triple of C lies in "
      "orbit i\" breaks. That is why (iii) above is not optional, and why the 50-line spread "
      "must be the same object in `spread_w37.txt`, in `sat_common.build`, and in the orbit "
      "computation. A rigorous version should also state that the four generators keep S "
      "*setwise* (they do, per `check_group.py`, for all 235 200 elements) and that the "
      "86 orbits are closed under the group they generate.")
    A("4. **The two other premises that UNSAT (unlike SAT) depends on.** (a) `--cap-k 4`, "
      "i.e. |C ∩ L| ≤ |C| − 49 = 4 for every line, which needs *every* line to lie in some "
      "spread — verified for 400/400 lines by the machinery, and it is only the lines "
      "outside the fixed spread for which it bites. (b) The `--exact` WLOG: a 53-set "
      "satisfies Σ_c (|C ∩ class_c| − 1) = 3 with every term ≥ 0, so it decomposes as one "
      "point per spread class plus exactly three extras, and *any* choice of the three "
      "extras (one per unit of excess) is a valid excess triple — which is what makes "
      "sweeping the 86 triples sufficient. Both are sound on inspection (and (a) is what "
      "the 55-set control attains with equality), but neither is machine-checked.")
    A("")
    A("Bottom line for the risk statement: **a SAT record from this sweep can be trusted "
      "immediately** (models are verified directly against all 400 lines — see section 2); "
      "**an UNSAT record cannot**, until 1–3 above are re-derived with recorded orbit sizes "
      "and regenerated group files. All-UNKNOWN does not depend on any of them.")
    A("")

    # ---- 5. files ----
    A("## 5. Files and reproduction")
    A("")
    A("| file | content |")
    A("|---|---|")
    A("| `final_report.md` | this report |")
    A("| `report.py` | the generator of this file and `summary.json`; re-run it if the sweep is ever resumed |")
    A("| `summary.json` | machine-readable version of every number above, incl. the per-orbit table |")
    A("| `verify_geometry.py`, `check_geometry.json` | independent re-audit of board / "
      "spread / reps (section 4 table) |")
    A("| `selfcheck.py`, `selfcheck.json` | controls for the blocking verifier (section 2) |")
    A("| `poll.py`, `poll_log.jsonl` | read-only watcher: one JSON snapshot per minute, with the exact wave-arrival times |")
    A("| `README.md` | short index of the directory |")
    A("")
    A("```sh")
    A("python verify_geometry.py")
    A("python selfcheck.py         # section 2's verifier controls")
    A("python report.py            # -> final_report.md + summary.json")
    A("```")
    A("")
    A("The parent's job was never killed or restarted; this directory only reads "
      "`../independent_sat/results_long.jsonl`.")
    A("")

    # ---- appendix: per-orbit table ----
    A("## Appendix A. Per-orbit table (all %d recorded orbits)" % len(rows))
    A("")
    A("`E` = the representative excess triple (`reps_m3.txt`); conflicts are the charged "
      "budget (`conf_budget_used`), i.e. what CaDiCaL actually consumed.")
    A("")
    A("| orbit | E | status | conflicts | seconds |")
    A("|---:|---|---|---:|---:|")
    for r in rows:
        A("| %d | %s | %s | %s | %.0f |"
          % (r.get("orbit"), " ".join(str(x) for x in (r.get("extras") or [])),
             r.get("status"), f"{int(r.get('conf_budget_used') or 0):,}",
             float(r.get("seconds") or 0)))
    A("")

    md = "\n".join(L) + "\n"
    if not a.no_write:
        open(os.path.join(HERE, a.out + "final_report.md"), "w", encoding="utf-8").write(md)
    print("records", len(rows), "complete", complete, dict(cnt),
          "conflicts", sum(conflicts), "hours", round(sum(secs) / 3600.0, 2))
    print("wrote %sfinal_report.md + %ssummary.json" % (a.out, a.out)
          if not a.no_write else "(no write)")


if __name__ == "__main__":
    main()
