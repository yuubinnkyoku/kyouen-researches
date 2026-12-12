#!/usr/bin/env python3
# compare_xcheck_runs.py — compare the third-party rerun searches
# (output/xcheck_runs.jsonl) against the kit's published values on EVERY field:
#   - calibration 15: vs input/published_go_search.json (found/exhausted/
#     nodes/witness t-values, i.e. the same semantics as check_calibration.py)
#   - production: vs published/results_s.json searches
#   - independent impl (n=25 k=8): vs published/indep_n25_k8.jsonl
# Exit 0 iff all comparisons pass.
import json, sys

def load_jsonl(p):
    out = []
    for line in open(p):
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out

def main():
    runs = load_jsonl("output/xcheck_runs.jsonl")
    by = {}
    for r in runs:
        # normalize impl: the queue writes impl=indep but the solver's own
        # output line repeats "impl" (duplicate JSON key, last wins in Python)
        impl = "indep" if "indep" in str(r.get("impl", "")) else "fwd"
        by[(r["n"], r["k"], impl)] = r
    ok, bad = 0, []

    # 1. calibration vs published go_search
    pub = json.load(open("input/published_go_search.json"))["boards"]
    for bn, b in pub.items():
        n = b["n"]
        for ks, ps in b["searches"].items():
            k = int(ks)
            r = by.get((n, k, "fwd"))
            if r is None:
                bad.append(f"calib n={n} k={k}: rerun missing")
                continue
            if r["found"] != ps["found"] or r["exhausted"] != ps["exhausted"]:
                bad.append(f"calib n={n} k={k}: found/exhausted {r['found']}/{r['exhausted']} != {ps['found']}/{ps['exhausted']}")
            if int(r["nodes"]) != ps["nodes"]:
                bad.append(f"calib n={n} k={k}: nodes {r['nodes']} != {ps['nodes']}")
            if ps["found"]:
                pts = list(range(-n, n + 1))
                wt = sorted(pts[i] for i in r["witness_idx"])
                if wt != sorted(ps["witness_t"]):
                    bad.append(f"calib n={n} k={k}: witness {wt} != {sorted(ps['witness_t'])}")
            ok += 1

    # 2. production vs results_s.json
    res = json.load(open("published/results_s.json"))["boards"]
    for bn, b in res.items():
        n = b["n"]
        for ks, ps in b["searches"].items():
            k = int(ks)
            r = by.get((n, k, "fwd"))
            if r is None:
                bad.append(f"prod n={n} k={k}: rerun missing")
                continue
            if r["found"] != ps["found"] or r["exhausted"] != ps["exhausted"]:
                bad.append(f"prod n={n} k={k}: found/exhausted mismatch")
            if int(r["nodes"]) != ps["nodes"]:
                bad.append(f"prod n={n} k={k}: nodes {r['nodes']} != {ps['nodes']}")
            if ps.get("found") and "witness_t" in ps:
                pts = list(range(-n, n + 1))
                wt = sorted(pts[i] for i in r["witness_idx"])
                if wt != sorted(ps["witness_t"]):
                    bad.append(f"prod n={n} k={k}: witness {wt} != {sorted(ps['witness_t'])}")
            ok += 1

    # 3. independent impl n=25 k=8 vs indep_n25_k8.jsonl
    indep_pub = load_jsonl("published/indep_n25_k8.jsonl")[0]
    r = by.get((25, 8, "indep"))
    if r is None:
        bad.append("indep n=25 k=8: rerun missing")
    else:
        if r["found"] != indep_pub["found"] or r["exhausted"] != indep_pub["exhausted"]:
            bad.append("indep n=25 k=8: found/exhausted mismatch")
        if int(r["nodes"]) != int(indep_pub["nodes"]):
            bad.append(f"indep n=25 k=8: nodes {r['nodes']} != {indep_pub['nodes']}")
        ok += 1

    print(f"XCHECK_RUNS OK={ok} BAD={len(bad)}")
    for b_ in bad:
        print("BAD:", b_)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
