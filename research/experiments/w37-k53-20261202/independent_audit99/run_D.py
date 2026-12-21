"""Audit D: K1510 theorem-C table f=0,1,2 for q=2,3 (all outside points / all pairs)."""
import json
import time

import geom

t0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


for q in (2, 3):
    g = geom.build(q)
    pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
    x, y = pairs[0]
    L, U, W, comps = geom.dp_decompose(g, x, y)
    D = g.perp(x) | g.perp(y)
    outside = [z for z in range(g.n) if z not in D]
    linemask = [sum(1 << p for p in Ln) for Ln in g.lines]
    v0, st0, ch0 = geom.min_cover_lines(g, D, range(g.m))
    f0 = {"min": v0, "status": st0, "hist": g.histogram(ch0), "|D|": len(D)}
    f1 = {}
    for z in outside:
        lz = [li for li in range(g.m) if not (linemask[li] >> z & 1)]
        v, st, ch = geom.min_cover_lines(g, D, lz)
        val = None if v is None else v + 1
        f1[val] = f1.get(val, 0) + 1
    f2 = {}
    for i in range(len(outside)):
        for j in range(i + 1, len(outside)):
            bad = (1 << outside[i]) | (1 << outside[j])
            lz = [li for li in range(g.m) if not (linemask[li] & bad)]
            v, st, ch = geom.min_cover_lines(g, D, lz)
            val = None if v is None else v + 2
            f2[val] = f2.get(val, 0) + 1
    OUT["q%d" % q] = {"f0": f0, "f1": {str(k): v for k, v in f1.items()},
                      "f2": {str(k): v for k, v in f2.items()},
                      "n_outside": len(outside),
                      "n_pairs": len(outside) * (len(outside) - 1) // 2}
    log("q=%d" % q, OUT["q%d" % q])

with open("audit_D.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_D.json")
