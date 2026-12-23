#!/usr/bin/env python3
"""Cross-check of the 0952z sstar-hi-range kit's 29 bracket-design rays
(hi-rays-slim.jsonl) against the 0920z vertex-cluster exact closed forms
(K3045). Independent verification of K3044's [LEADING] winner map with
exact per-ray winner determination, plus crossover brackets for all eight
constants c_1..c_7 (and phase boundaries).

usage: hi_rays_xcheck.py <hi-rays-slim.jsonl> <out.txt>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vertex_windows_verify as V  # noqa: E402


def main():
    src, out = sys.argv[1], sys.argv[2]
    L = []

    def P(s=""):
        L.append(s)
        print(s, flush=True)

    recs = V.load([src])
    P("== X: 0952z hi-rays (%d records) vs 0920z exact closed forms ==" % len(recs))
    stats = {"n": 0, "id": 0, "form": 0, "win": 0, "verdict": 0, "nofam": 0,
             "nfam": 0, "ndiag": 0, "out_of_range": 0, "types": {}}
    logx = []
    rows = []
    for rec in recs:
        sf = rec["s_frac"]
        n = rec.get("band_n")
        mirror = math.floor(rec["s"]) == -1
        name = V.check_record(rec, logx, stats, mirror=mirror)
        diag_ratio = rec["Wdiag_over_m"] / rec["minTT_over_m"]
        wintype = ("diag" if rec["shadow_ratio"] >= diag_ratio * (1 - 1e-12)
                   else (name or "?"))
        if name is None and sf < 0.25:
            wintype = "out_of_range(<1/4)"
        rows.append((n, sf, wintype, rec["t"], rec["k"]))
    P("checked=%d fam_winners=%d (rung_id=%d closed_form=%d) diag_winners=%d "
      "(subsumption_tie=%d) verdict_ok=%d nofam/out_of_range=%d" %
      (stats["n"], stats["nfam"], stats["id"], stats["form"], stats["ndiag"],
       stats["win"], stats["verdict"], stats["nofam"]))
    for line in logx:
        P("  " + line)
    dist = {}
    for _, _, wt, _, _ in rows:
        dist[wt] = dist.get(wt, 0) + 1
    P("winner-type distribution: " +
      ", ".join("%s=%d" % kv for kv in sorted(dist.items())))
    # brackets per band
    for band in sorted(set(r[0] for r in rows)):
        br = sorted(r for r in rows if r[0] == band)
        P("band %d crossover brackets (adjacent rays, different winner types):" % band)
        seen = set()
        for i in range(len(br) - 1):
            a, b = br[i], br[i + 1]
            if a[2] != b[2] and "out_of_range" not in a[2] and "out_of_range" not in b[2]:
                key = (a[2], b[2])
                if key not in seen:
                    seen.add(key)
                    P("  %s|%s in (%.5f, %.5f)  [t=%d k=%d | t=%d k=%d]" %
                      (a[2], b[2], a[1], b[1], a[3], a[4], b[3], b[4]))
    with open(out, "w") as f:
        f.write("\n".join(L) + "\n")
    print("written -> %s" % out)


if __name__ == "__main__":
    main()
