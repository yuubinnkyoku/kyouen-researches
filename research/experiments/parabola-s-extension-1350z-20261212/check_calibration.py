"""Compare satsearch.mjs calibration runs against the published Go results.

Reads output/calibration.jsonl (one JSON line per search, produced by
run_calibration.sh) and input/published_go_search.json (value-transcribed
copy of research/experiments/parabola-zerosum-20261212/output/go_search.json),
checks every field: found, exhausted, nodes, and witness t-values.
Exit 0 iff all checks pass.
"""
import json, sys

CAL = "output/calibration.jsonl"
PUB = "input/published_go_search.json"

def main():
    pub = json.load(open(PUB))["boards"]
    cal = {}
    with open(CAL) as fh:
        for line in fh:
            r = json.loads(line)
            cal[(r["n"], r["k"])] = r
    ok = 0
    bad = []
    for bn, b in pub.items():
        n = b["n"]
        for ks, psearch in b["searches"].items():
            k = int(ks)
            c = cal.get((n, k))
            if c is None:
                bad.append((n, k, "missing calibration run"))
                continue
            if c["found"] != psearch["found"]:
                bad.append((n, k, f"found {c['found']} != {psearch['found']}"))
            if c["exhausted"] != psearch["exhausted"]:
                bad.append((n, k, f"exhausted {c['exhausted']} != {psearch['exhausted']}"))
            if int(c["nodes"]) != psearch["nodes"]:
                bad.append((n, k, f"nodes {c['nodes']} != {psearch['nodes']}"))
            if psearch["found"]:
                pts = list(range(-n, n + 1))
                wt = sorted(pts[i] for i in c["witness_idx"])
                if wt != sorted(psearch["witness_t"]):
                    bad.append((n, k, f"witness {wt} != {sorted(psearch['witness_t'])}"))
                if c["witness_popcount_check"] != k:
                    bad.append((n, k, "popcount check failed"))
            ok += 1
    print(f"CALIBRATION OK={ok} BAD={len(bad)}")
    for b in bad:
        print("BAD:", b)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
