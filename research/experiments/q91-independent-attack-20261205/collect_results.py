"""collect_results.py -- assemble everything into results.json.

Reads the raw artefacts (output/*.json, output/*.jsonl, logs/*.json) and writes a
single machine-readable results.json with the headline numbers.
"""
import glob
import json
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
LOGS = os.path.join(HERE, "logs")


def load(path, default=None):
    try:
        return json.load(open(path))
    except Exception:
        return default


def main():
    R = {}

    # ---------------- geometry ----------------
    geo = load(os.path.join(HERE, "data", "w3_7.json"))
    R["geometry"] = dict(q=7, points=len(geo["points"]), lines=len(geo["lines"]),
                         points_per_line=len(geo["lines"][0]),
                         lines_per_point=sum(1 for L in geo["lines"] if 0 in L),
                         form="B(x,y)=x0y2-x2y0+x1y3-x3y1 over F_7, "
                              "points=1-dim subspaces, lines=isotropic 2-spaces",
                         independent_check="verify_solution.py rebuilds all 400 lines "
                              "from the coordinates alone")

    # ---------------- calibration ----------------
    calib = []
    for q, ms in ((3, [0, 1, 2, 3, 4]), (5, [0, 1, 5, 6]), (7, [0, 1, 7, 8])):
        for m in ms:
            f = os.path.join(LOGS, f"calib_q{q}_m{m}.json")
            d = load(f)
            if d:
                calib.append(dict(q=q, m=m, **{k: d[k] for k in
                             ("nodes", "solutions", "complete", "seconds")}))
    R["calibration"] = calib

    # ---------------- Singer cycle ----------------
    s = load(os.path.join(OUT, "singer.json"))
    if s:
        R["singer_cycle"] = dict(
            element=s["g"], order=50, orbits=s["orbits"], orbit_sizes=s["orbit_sizes"],
            per_m={m: dict(solutions=v["solutions"], nodes=v["nodes"],
                           complete=v["complete"]) for m, v in s["results"].items()})
        R["singer_cycle"]["note"] = ("exhaustive over all unions of the 16 orbits "
                                     "(2^16 subsets): the invariant m-ovoids for m=2 "
                                     "and m=4 exist, for m=1,3,5,7 there are none")

    # ---------------- invariance sweep ----------------
    inv = load(os.path.join(OUT, "invariance.json"))
    if inv:
        rows = []
        for e in inv:
            rows.append(dict(order=e["order"], K=e["K"], orbit_sizes=e["orbit_sizes"],
                             seconds=e.get("seconds"),
                             counts={m: e["m"][m]["count"] for m in e["m"]},
                             complete={m: e["m"][m]["complete"] for m in e["m"]},
                             nodes={m: e["m"][m]["nodes"] for m in e["m"]}))
        m3 = [r for r in rows if r["counts"].get("3", 0) == 0 and r["complete"].get("3")]
        R["invariance"] = dict(
            subgroups=len(rows), rows=rows,
            m3_zero_complete=len(m3),
            m1_zero=sum(1 for r in rows if r["counts"].get("1", 0) == 0),
            m7_zero=sum(1 for r in rows if r["counts"].get("7", 0) == 0),
            m2_positive=sum(1 for r in rows if r["counts"].get("2", 0) > 0),
            m4_positive=sum(1 for r in rows if r["counts"].get("4", 0) > 0),
            m3_positive=sum(1 for r in rows if r["counts"].get("3", 0) > 0))

    # ---------------- fan sampling cost model ----------------
    R["fan_cost_model"] = load(os.path.join(OUT, "fan_ladder.json"), [])
    fs = load(os.path.join(OUT, "fan_cap1000000.json"))
    if fs:
        R["fan_cost_model_1M"] = {k: v for k, v in fs.items() if k not in ("nodes", "complete")}

    # ---------------- DFS / LS portfolios ----------------
    port = []
    for f in sorted(glob.glob(os.path.join(LOGS, "port_*.json"))):
        d = load(f)
        if d:
            port.append(dict(seed=os.path.basename(f)[5:-5], nodes=d["nodes"],
                             solutions=d["solutions"],
                             complete=d["complete"], seconds=d["seconds"],
                             maxdepth=d["maxdepth"]))
    if port:
        R["dfsm3_portfolio"] = dict(
            runs=len(port), seconds=round(sum(p["seconds"] for p in port), 1),
            nodes=sum(p["nodes"] for p in port),
            nodes_per_second=round(sum(p["nodes"] for p in port)
                                   / max(1e-9, sum(p["seconds"] for p in port)), 1),
            solutions=sum(p["solutions"] for p in port),
            complete=all(p["complete"] for p in port),
            maxdepth_max=max(p["maxdepth"] for p in port),
            detail=port)

    ls = []
    for f in sorted(glob.glob(os.path.join(LOGS, "ls_*.json"))):
        d = load(f)
        if d:
            ls.append(dict(seed=os.path.basename(f)[3:-5], moves=d["moves"],
                           restarts=d["restarts"],
                           best_cost=d["best_cost"], found=d["found"],
                           seconds=d["seconds"]))
    if ls:
        R["lsm3_portfolio"] = dict(
            runs=len(ls), seconds=round(sum(x["seconds"] for x in ls), 1),
            moves=sum(x["moves"] for x in ls),
            found=any(x["found"] for x in ls),
            best_cost=min(x["best_cost"] for x in ls),
            median_best_cost=statistics.median(x["best_cost"] for x in ls),
            detail=ls)

    # ---------------- verification log ----------------
    R["verifications"] = load(os.path.join(OUT, "verifications.json"), [])

    R["claims"] = {
        "answered_q91": False,
        "found_3ovoid": False,
        "proved_no_3ovoid": False,
        "rigorous_partial": ("no 3-ovoid invariant under 44 of the 45 sampled cyclic "
                             "subgroups of Sp(4,7); the 45th (order 8, K=100) is capped"),
        "calibration_ok": ("2-ovoids and 4-ovoids of W(3,7) found and independently "
                           "verified; no ovoid (Thas) proved at 29610 nodes; "
                           "no 3-ovoid in W(3,3) proved at 17 nodes"),
        "cost_of_complete_search": (">= 3.8e16 branch nodes = ~1e5 core-years; "
                                    "every sampled fan is censored at 1e6 nodes"),
    }
    json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print(json.dumps({k: (v if not isinstance(v, (list, dict)) or k in
                          ("geometry", "singer_cycle", "invariance", "fan_cost_model",
                           "dfsm3_portfolio", "lsm3_portfolio")
                          else type(v).__name__) for k, v in R.items()}, indent=1)[:4000])


if __name__ == "__main__":
    main()
