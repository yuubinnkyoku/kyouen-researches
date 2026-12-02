"""Summarise a results_*.jsonl: status counts, conflict totals, per-orbit table,
and (for two files) a pairwise with/without comparison of conflicts at fixed wall.

usage: python analyze.py results_a.jsonl [results_b.jsonl]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path):
    recs = {}
    with open(path) as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            r = json.loads(ln)
            recs[r["orbit"]] = r
    return recs


def stats(recs):
    st = {}
    for r in recs.values():
        st[r["status"]] = st.get(r["status"], 0) + 1
    conf = sum(r.get("conf_budget_used") or 0 for r in recs.values())
    secs = sum(r.get("seconds") or 0 for r in recs.values())
    return {"n": len(recs), "status_counts": st, "total_conflicts": conf,
            "total_seconds": round(secs, 1),
            "conf_per_s": round(conf / secs, 1) if secs else None}


def main():
    a = load(os.path.join(HERE, sys.argv[1]) if not os.path.isabs(sys.argv[1])
             else sys.argv[1])
    print(json.dumps({"file": sys.argv[1], **stats(a)}, indent=2))
    if len(sys.argv) > 2:
        b = load(os.path.join(HERE, sys.argv[2]) if not os.path.isabs(sys.argv[2])
                 else sys.argv[2])
        print(json.dumps({"file": sys.argv[2], **stats(b)}, indent=2))
        rows = []
        for i in sorted(set(a) & set(b)):
            ca, cb = a[i].get("conf_budget_used") or 0, b[i].get("conf_budget_used") or 0
            rows.append({"orbit": i, "conf_base": ca, "conf_forced": cb,
                         "ratio": round(cb / ca, 3) if ca else None,
                         "status_base": a[i]["status"], "status_forced": b[i]["status"],
                         "force_points": b[i].get("force_points"),
                         "nvars_base": a[i].get("nvars"), "nvars_forced": b[i].get("nvars")})
        print(json.dumps({"pairwise": rows}, indent=2))
        rat = [r["ratio"] for r in rows if r["ratio"]]
        if rat:
            rat.sort()
            print(json.dumps({"ratio_median": rat[len(rat) // 2],
                              "ratio_min": rat[0], "ratio_max": rat[-1],
                              "sum_conf_base": sum(r["conf_base"] for r in rows),
                              "sum_conf_forced": sum(r["conf_forced"] for r in rows)},
                             indent=2))
    # per-orbit table
    print("\norbit status size secs conf conf/s")
    for i in sorted(a):
        r = a[i]
        print("%2d %-7s %-5s %7.1f %9d %8.1f"
              % (i, r["status"], r.get("size") or "-", r.get("seconds") or 0,
                 r.get("conf_budget_used") or 0, r.get("conf_per_s") or 0))


if __name__ == "__main__":
    main()
