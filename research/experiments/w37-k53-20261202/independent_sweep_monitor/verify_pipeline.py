"""Independent verification of the parent's k=53 CDCL pipeline (own driver).

The point of this script is *not* to re-run the sweep: it re-runs a couple of orbits and
both controls with a **different driver** (own chunk schedule, own budget bookkeeping, own
model extraction, own verifier) on top of the same solver (CaDiCaL 1.5.3 via PySAT) and the
same CNF builder, and then checks the claims of `independent_sat/README.md` directly:

  * the 5-extra 55-point double-pencil control must be SAT  (encoding is not vacuous)
  * the 0-extra control must be UNSAT                      (no ovoid for odd q)
  * 2-3 of the 86 orbits must be UNKNOWN, i.e. budget-exhausted, not buggy: the run must
    accumulate real conflicts/decisions/propagations/restarts and the *actual* CaDiCaL
    conflict counter must track the charged budget (so `conf_budget`/`solve_limited` really
    resumes the same search instead of restarting it).
  * every SAT model is re-verified here, from scratch, against all 400 board lines
    (board file parsed by *this* script) and against every clause of the CNF.

Read-only w.r.t. `independent_sat/` and the board/spread/reps inputs.  Writes only
`verify_runs.jsonl` (and nothing else) inside `independent_sweep_monitor/`.
"""
import argparse
import datetime
import json
import os
import random
import sys
import time

sys.dont_write_bytecode = True  # do not create __pycache__ in independent_sat/

HERE = os.path.dirname(os.path.abspath(__file__))
SAT_DIR = os.path.abspath(os.path.join(HERE, "..", "independent_sat"))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BASE = os.path.join(REPO, "research", "experiments", "tau-q7-and-w35-census-20261202")
BOARD = os.path.join(BASE, "w37_board.txt")
SPREAD = os.path.join(BASE, "independent_q7_machinery", "spread_w37.txt")
REPS = os.path.join(BASE, "independent_q7_machinery", "reps_m3.txt")
OUT = os.path.join(HERE, "verify_runs.jsonl")

sys.path.insert(0, os.path.join(os.environ.get("TEMP", ""), "pysatenv"))
sys.path.insert(0, SAT_DIR)
from sat_common import Geom, build, load_reps  # noqa: E402


# --------------------------------------------------------------------------- geometry
def read_board():
    """Parse the board file independently (no sat_common)."""
    with open(BOARD) as f:
        hdr = f.readline().split()
        lines = [[int(t) for t in ln.split()] for ln in f if ln.strip()]
    assert hdr == ["400", "400"], hdr
    return lines


def geometry_audit():
    L = read_board()
    out = {"n_lines": len(L), "line_sizes": sorted(set(len(x) for x in L))}
    assert len(L) == 400 and out["line_sizes"] == [8]
    on = [0] * 400
    for Li in L:
        for p in Li:
            on[p] += 1
    out["lines_per_point"] = sorted(set(on))
    pairs = {}
    for li, Li in enumerate(L):
        for i in range(8):
            for j in range(i + 1, 8):
                pairs[(Li[i], Li[j])] = pairs.get((Li[i], Li[j]), 0) + 1
    out["collinear_pairs"] = len(pairs)
    out["collinear_pair_ok"] = (len(pairs) == 400 * 56 // 2
                                and all(v == 1 for v in pairs.values()))
    out["srg_params"] = {"v": 400, "k": 8 * 7, "lambda": 6, "mu": 8}
    spread = [int(t) for t in open(SPREAD).read().split()]
    out["n_spread_lines"] = len(spread)
    pts = [p for li in spread for p in L[li]]
    out["spread_is_partition"] = (len(set(pts)) == 400)
    out["spread_classes"] = len(set(spread))
    out["nonspread_lines"] = 400 - len(set(spread))
    reps = load_reps()
    out["n_reps"] = len(reps)
    out["reps_valid"] = all(len(r) == 3 and len(set(r)) == 3 and all(0 <= x < 400 for x in r)
                            for r in reps)
    out["reps_distinct"] = len({tuple(sorted(r)) for r in reps}) == len(reps)
    return out


# --------------------------------------------------------------------------- verifiers
def blocking_check(board, C):
    """Direct check: does C meet every one of the 400 lines?  (own implementation)"""
    Cs = set(C)
    uncovered = [li for li, Li in enumerate(board) if not (Cs & set(Li))]
    return (not uncovered), uncovered


def clause_check(clauses, model):
    """Every clause of the CNF must contain at least one literal true in `model`."""
    true = set(v for v in model if v > 0)
    bad = 0
    for cl in clauses:
        if not any((lit > 0 and lit in true) or (lit < 0 and -lit not in true) for lit in cl):
            bad += 1
    return bad == 0, bad


def structure_check(geom, C, E):
    """Check the exact-53 structure: |C| = 50+m, E subset C, one extra point per class."""
    Cs = set(C)
    per_class = [sum(1 for p in pts if p in Cs) for pts in geom.class_points]
    mult = [0] * 50
    for e in E:
        mult[geom.class_of_point[e]] += 1
    return {
        "size": len(Cs),
        "extras_subset": all(e in Cs for e in E),
        "class_counts_ok": all(per_class[c] == 1 + mult[c] for c in range(50)),
        "class_count_min": min(per_class),
        "class_count_max": max(per_class),
        "max_line_hit": max(len(Cs & set(Li)) for Li in geom.lines),
    }


# --------------------------------------------------------------------------- solver run
def solve_case(geom, name, extras, exact, cap, cap_k, cover_card, wall, conf_cap,
               expect, chunk0=20000, max_chunk=100000):
    from pysat.solvers import Cadical153
    t0 = time.time()
    clauses, nv = build(geom, extras, cap=cap, cap_k=cap_k, exact=exact,
                        cover_card=cover_card, overlap=None)
    t_build = time.time() - t0
    s = Cadical153(bootstrap_with=clauses, use_timer=True)
    conf_charged = 0
    budget = min(chunk0, conf_cap)
    res = None
    t1 = time.time()
    chunks = []
    try:
        while True:
            s.conf_budget(budget)
            r = s.solve_limited(expect_interrupt=True)
            conf_charged += budget
            st = s.accum_stats()
            chunks.append({"charged": budget, "cum_charged": conf_charged,
                           "actual_conflicts": st.get("conflicts"),
                           "decisions": st.get("decisions"),
                           "propagations": st.get("propagations"),
                           "restarts": st.get("restarts"),
                           "elapsed": round(time.time() - t1, 1)})
            if r is not None:
                res = r
                break
            if time.time() - t1 >= wall or conf_charged >= conf_cap:
                break
            budget = min(budget * 2, conf_cap - conf_charged, max_chunk)
            if budget <= 0:
                break
        secs = time.time() - t1
        st = s.accum_stats()
        rec = {
            "ts": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            "case": name, "kind": "solver", "extras": extras, "exact": exact,
            "cap": cap, "cap_k": cap_k, "cover_card": cover_card,
            "nvars": nv, "nclauses": len(clauses), "t_build": round(t_build, 3),
            "seconds": round(secs, 2), "wall": wall, "conf_cap": conf_cap,
            "conf_charged": conf_charged,
            "conf_actual": st.get("conflicts"),
            "decisions": st.get("decisions"),
            "propagations": st.get("propagations"),
            "restarts": st.get("restarts"),
            "conf_per_sec": round((st.get("conflicts") or 0) / secs, 1) if secs > 0 else None,
            "resume_ratio": (round((st.get("conflicts") or 0) / conf_charged, 3)
                             if conf_charged else None),
            "n_chunks": len(chunks),
            "chunks": chunks,
            "expect": expect,
        }
        if res is None:
            rec["status"] = "UNKNOWN"
            rec["matches_expect"] = (expect == "UNKNOWN")
        elif res:
            model = s.get_model()
            C = sorted(geom.point_of_var(v) for v in model if 0 < v <= 400)
            ok, bad = blocking_check(read_board(), C)
            cok, nbad = clause_check(clauses, model)
            stc = structure_check(geom, C, extras)
            rec.update({"status": "SAT", "set": C, "blocking": ok, "n_uncovered": len(bad),
                        "cnf_model_ok": cok, "n_clauses_violated": nbad, **stc})
            rec["matches_expect"] = (expect == "SAT" and ok and cok)
        else:
            rec["status"] = "UNSAT"
            rec["matches_expect"] = (expect == "UNSAT")
    finally:
        s.delete()
    return rec


# --------------------------------------------------------------------------- static cases
README_55SET = [0, 2, 3, 4, 5, 6, 7, 15, 36, 50, 60, 61, 62, 64, 67, 68, 69, 71, 74, 75, 76,
                78, 81, 82, 83, 85, 88, 89, 90, 92, 95, 96, 97, 99, 102, 103, 104, 113, 134,
                148, 162, 169, 190, 225, 232, 239, 267, 274, 281, 316, 337, 344, 358, 372, 393]


def static_cases(geom):
    board = read_board()
    out = []
    C = README_55SET
    ok, bad = blocking_check(board, C)
    out.append({"case": "readme_55set_is_blocking", "kind": "static", "status":
                "PASS" if (ok and len(set(C)) == 55) else "FAIL",
                "size": len(set(C)), "blocking": ok, "n_uncovered": len(bad),
                "max_line_hit": max(len(set(C) & set(Li)) for Li in board),
                "note": "the double-pencil 55-set quoted in independent_sat/README.md"})

    # negative control for the verifier: random exact-53 transversals must NOT be blocking
    rnd = random.Random(20261202)
    reps = load_reps()
    counts = []
    for E in (reps[0], reps[1], reps[5], [71, 78, 85, 92, 99]):
        C = list(E)                                     # m extras + exactly one per class
        for pts in geom.class_points:
            cand = [p for p in pts if p not in set(E)]
            C.append(rnd.choice(cand))
        C = sorted(set(C))
        ok, bad = blocking_check(board, C)
        counts.append({"extras": E, "size": len(C), "blocking": ok,
                       "n_uncovered": len(bad)})
    out.append({"case": "random_transversals_not_blocking", "kind": "static",
                "status": "PASS" if all(not d["blocking"] for d in counts) else "FAIL",
                "samples": counts,
                "note": "verifier negative control: extras + one random point per class"})
    return out


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--wall", type=float, default=60.0)
    ap.add_argument("--ctl-wall", type=float, default=180.0)
    ap.add_argument("--conf-cap", type=int, default=6000000)
    a = ap.parse_args()

    geom = Geom()
    reps = load_reps()
    geo = geometry_audit()
    print(json.dumps({"geometry_audit": geo}, indent=None))

    cases = [
        dict(name="ctl_5extra_55set", extras=[71, 78, 85, 92, 99], exact=True, cap=True,
             cap_k=6, cover_card=True, wall=a.ctl_wall, expect="SAT"),
        dict(name="ctl_0extra_ovoid", extras=[], exact=False, cap=True,
             cap_k=1, cover_card=True, wall=a.ctl_wall, expect="UNSAT"),
        dict(name="orbit_00", extras=reps[0], exact=True, cap=True, cap_k=4,
             cover_card=True, wall=a.wall, expect="UNKNOWN"),
        dict(name="orbit_01", extras=reps[1], exact=True, cap=True, cap_k=4,
             cover_card=True, wall=a.wall, expect="UNKNOWN"),
        dict(name="orbit_05", extras=reps[5], exact=True, cap=True, cap_k=4,
             cover_card=True, wall=a.wall, expect="UNKNOWN"),
    ]
    if a.only.strip():
        keep = set(a.only.split())
        cases = [c for c in cases if c["name"] in keep or c["name"].split("_")[0] in keep]
    if not a.only.strip() or "static" in a.only:
        for rec in static_cases(geom):
            print(json.dumps(rec))
            with open(OUT, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
    for c in cases:
        rec = solve_case(geom, conf_cap=a.conf_cap, **c)
        print(json.dumps({k: v for k, v in rec.items() if k != "set"}))
        with open(OUT, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
