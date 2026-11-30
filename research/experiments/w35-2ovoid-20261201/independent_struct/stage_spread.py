"""Verification of the spreads found by stage_d, plus the 2-ovoid's behaviour on
a spread (26 skew lines covering all points), and a complete spread census.

Usage: python stage_spread.py
"""
import itertools
import json
import time

from struct_core import BOP, LINES, NLINES, NPTS, line_counts, load_ovoid, write_json


def spread_dfs(max_count=200000, node_cap=3_000_000, time_cap=40.0):
    linemask = [sum(1 << p for p in L) for L in LINES]
    FULL = (1 << NPTS) - 1
    chosen = []
    sols = []
    st = dict(count=0, nodes=0, timeout=False, hit_node_cap=False)
    t0 = time.time()

    def dfs(cov):
        if st["count"] >= max_count:
            return
        if time.time() - t0 > time_cap:
            st["timeout"] = True
            return
        st["nodes"] += 1
        if st["nodes"] > node_cap:
            st["hit_node_cap"] = True
            return
        if cov == FULL:
            st["count"] += 1
            sols.append(tuple(sorted(chosen)))
            return
        rem = FULL & ~cov
        p = (rem & -rem).bit_length() - 1
        for bi in BOP[p]:
            m = linemask[bi]
            if m & cov:
                continue
            chosen.append(bi)
            dfs(cov | m)
            chosen.pop()
            if st["timeout"] or st["hit_node_cap"] or st["count"] >= max_count:
                return

    dfs(0)
    st["complete"] = not st["timeout"] and not st["hit_node_cap"] and st["count"] < max_count
    st["seconds"] = round(time.time() - t0, 2)
    return st, sols


def verify_spread(lines_idx):
    pts = set()
    ok = True
    for i in lines_idx:
        if pts & set(LINES[i]):
            ok = False
        pts |= set(LINES[i])
    return dict(n_lines=len(lines_idx), pairwise_skew=ok,
                n_points_covered=len(pts), covers_all=(len(pts) == NPTS))


def stage_spread():
    out = {}
    O = set(load_ovoid())
    st, sols = spread_dfs(max_count=200000)
    out["spread_census"] = st
    out["n_spreads"] = len(sols)
    out["verified_first"] = [verify_spread(list(s)) for s in sols[:3]]
    out["first_spread"] = [list(s) for s in sols[:1]]
    dist = {}
    for s in sols[:2000]:
        h = {}
        for bi in s:
            k = len(O & set(LINES[bi]))
            h[k] = h.get(k, 0) + 1
        key = tuple(sorted(h.items()))
        dist[key] = dist.get(key, 0) + 1
    out["per_spread_histogram_over_its_26_lines"] = {
        str(k): v for k, v in sorted(dist.items(), key=lambda kv: -kv[1])}
    # direct check: does any spread have all 26 lines meeting the 2-ovoid in 2?
    out["any_spread_with_all_2"] = any(
        all(len(O & set(LINES[bi])) == 2 for bi in s) for s in sols[:20000])
    out["seconds_total"] = out.get("seconds_total")
    write_json("stage_spread.json", out)
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    stage_spread()
