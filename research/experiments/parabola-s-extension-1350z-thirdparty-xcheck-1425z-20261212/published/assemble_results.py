"""Assemble final s(n) results from search logs + witness verification.

Reads output/search_log.jsonl (driver runs), verifies every witness with the
independent Python predicates (zero-sum + determinant + saturation), applies
the pigeonhole lemma (m - k <= C(k,3) necessary for saturation) as a
cross-check on nonexistence claims, and writes output/results_s.json.
Exit 0 iff every recorded claim is internally consistent.
"""
import itertools, json, math, os, sys
import geom

HERE = os.path.dirname(os.path.abspath(__file__))

def verify_witness(n, ts):
    ts = list(ts)
    assert len(ts) == len(set(ts))
    for quad in itertools.combinations(ts, 4):
        assert not geom.primary_forbidden(quad), ("primary", quad)
        assert not geom.independent_forbidden(quad), ("det", quad)
    wset = set(ts)
    for t in range(-n, n + 1):
        if t in wset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(ts, 3)), (n, t)

def pigeonhole_ok(n, k):
    """Necessary condition for a saturated k-set on board of m=2n+1 points:
    each of the m-k outside points needs its own zero-sum triple from S,
    and S has at most C(k,3) triples."""
    m = 2 * n + 1
    return (m - k) <= math.comb(k, 3)

def main():
    searches = {}
    with open(os.path.join(HERE, "output/search_log.jsonl")) as fh:
        for line in fh:
            r = json.loads(line)
            searches[(r["n"], r["k"])] = r
    # earlier foreground runs (recorded from session transcripts, re-runnable
    # via the same commands) -- merged in as recorded_runs
    recorded = json.load(open(os.path.join(HERE, "input/recorded_foreground_runs.json")))
    for r in recorded:
        searches.setdefault((r["n"], r["k"]), r)
    results = {"boards": {}, "pigeonhole_lemma": {
        "statement": "a saturated safe set of size k on the parabola board of m=2n+1 points requires m-k <= C(k,3)",
        "proof": "each outside point t is blocked only by triples of S summing to -t; a triple has one sum, so at most C(k,3) outside points can be blocked",
    }}
    by_n = {}
    for (n, k), r in sorted(searches.items()):
        by_n.setdefault(n, {})[k] = r
    problems = []
    for n, ks in sorted(by_n.items()):
        entry = {"n": n, "points": 2 * n + 1, "searches": {}}
        s_val = None
        for k, r in sorted(ks.items()):
            rec = {"found": r["found"], "exhausted": r["exhausted"], "nodes": int(r["nodes"])}
            if r["found"]:
                pts = list(range(-n, n + 1))
                wts = sorted(pts[i] for i in r["witness_idx"])
                verify_witness(n, wts)
                rec["witness_t"] = wts
                rec["witness_verified"] = True
                if s_val is None or k < s_val:
                    s_val = k
            else:
                if r["exhausted"]:
                    rec["complete_nonexistence"] = True
                    if not pigeonhole_ok(n, k):
                        rec["pigeonhole_redundant"] = True  # a priori impossible
                    else:
                        rec["pigeonhole_feasible"] = True  # search was needed
            entry["searches"][str(k)] = rec
        if s_val is not None:
            for k, r in ks.items():
                if k < s_val and not (r["found"] is False and r["exhausted"]):
                    problems.append((n, k, "smaller-k search not exhaustive"))
            entry["s"] = s_val
            entry["s_exact"] = True
        else:
            entry["s"] = None
            entry["s_lower_bound"] = max(k for k in ks) + 1 if all(
                not ks[k]["found"] and ks[k]["exhausted"] for k in ks) else None
        results["boards"][f"n{n}"] = entry
    out = os.path.join(HERE, "output/results_s.json")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", out)
    for bn, b in results["boards"].items():
        if b.get("s"):
            print(f"{bn}: s={b['s']} exact" if b.get("s_exact") else f"{bn}: s={b['s']}")
    if problems:
        print("PROBLEMS:", problems)
        sys.exit(1)
    print("ASSEMBLY OK")

if __name__ == "__main__":
    main()
