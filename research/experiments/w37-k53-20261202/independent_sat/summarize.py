"""Summarise a sweep result file: exact status counts, per-orbit table, SAT verification.

usage: python summarize.py results_full1.jsonl [--out summary_full1.json]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sat_common import Geom, load_reps, verify_blocking, HERE  # noqa: E402


def main():
    src = sys.argv[1]
    recs = []
    with open(os.path.join(HERE, src) if not os.path.isabs(src) else src) as f:
        for ln in f:
            if ln.strip():
                recs.append(json.loads(ln))
    # keep the last record per orbit
    by = {}
    for r in recs:
        by[r["orbit"]] = r
    recs = [by[k] for k in sorted(by)]
    g = Geom()
    reps = load_reps()
    cnt = {}
    for r in recs:
        cnt[r["status"]] = cnt.get(r["status"], 0) + 1
    # independent re-verification of any SAT witness
    sat_checks = []
    for r in recs:
        if r["status"] == "SAT":
            C = r["set"]
            ok, bad = verify_blocking(g, C)
            sat_checks.append({"orbit": r["orbit"], "size": len(C), "blocking": ok,
                               "n_uncovered": len(bad),
                               "extras_subset": all(e in C for e in reps[r["orbit"]]),
                               "max_hit": max(g.hits(set(C), li) for li in range(400))})
    out = {
        "source": os.path.basename(src),
        "orbits_attempted": len(recs),
        "orbits_total": len(reps),
        "status_counts": cnt,
        "all_resolved": cnt.get("SAT", 0) + cnt.get("UNSAT", 0) == len(reps),
        "seconds_total": round(sum(r.get("seconds", 0) for r in recs), 2),
        "conflicts_total": sum(r.get("conf_budget_used", 0) for r in recs),
        "conflicts_max": max([r.get("conf_budget_used", 0) for r in recs] + [0]),
        "sat_witness_checks": sat_checks,
        "per_orbit": [{"orbit": r["orbit"], "extras": reps[r["orbit"]],
                       "status": r["status"], "seconds": r.get("seconds"),
                       "conflicts": r.get("conf_budget_used"),
                       "nvars": r.get("nvars"), "nclauses": r.get("nclauses")}
                      for r in recs],
    }
    dst = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else \
        os.path.join(HERE, "summary_" + os.path.basename(src).replace(".jsonl", ".json"))
    with open(dst, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "per_orbit"}, indent=1))
    print("wrote", dst)


if __name__ == "__main__":
    main()
