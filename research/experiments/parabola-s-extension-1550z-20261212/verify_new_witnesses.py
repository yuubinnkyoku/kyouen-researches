#!/usr/bin/env python3
"""Verify witnesses from search_log_reset4.jsonl (1550z session) with the
independent Python predicates: zero-sum safety on all 4-subsets (primary),
generalized-circle determinant (independent), and saturation of the
complement (every outside point blocked by a zero-sum triple)."""
import itertools, json, os, sys
import geom

HERE = os.path.dirname(os.path.abspath(__file__))

def verify(n, ts):
    ts = list(ts)
    assert len(ts) == len(set(ts)), (n, "dup", ts)
    for quad in itertools.combinations(ts, 4):
        assert not geom.primary_forbidden(quad), (n, "primary", quad)
        assert not geom.independent_forbidden(quad), (n, "det", quad)
    wset = set(ts)
    for t in range(-n, n + 1):
        if t in wset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(ts, 3)), (n, t)
    return True

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "output/search_log_reset4.jsonl")
    n_ok = 0
    with open(path) as fh:
        for line in fh:
            r = json.loads(line)
            n, k = r["n"], r["k"]
            if r.get("found") and r.get("witness_idx"):
                pts = list(range(-n, n + 1))
                wts = sorted(pts[i] for i in r["witness_idx"])
                verify(n, wts)
                print(f"n={n} k={k} nodes={r['nodes']} witness t={wts}: SAFE (both predicates) + SATURATED -> maximal, size {len(wts)}")
                n_ok += 1
            else:
                print(f"n={n} k={k} nodes={r['nodes']} found={r.get('found')} exhausted={r.get('exhausted')}")
    print(f"VERIFIED {n_ok} witnesses")

if __name__ == "__main__":
    main()
