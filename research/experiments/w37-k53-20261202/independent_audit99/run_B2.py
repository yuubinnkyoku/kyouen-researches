"""Audit B2: q=5 outside-point extensions (K1509 dp+1, dp+2) and K1510 f=1,2."""
import json
import time

import geom

t0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


g = geom.build(5)
pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
x, y = pairs[0]
L, U, W, comps = geom.dp_decompose(g, x, y)
D = g.perp(x) | g.perp(y)
outside = [z for z in range(g.n) if z not in D]
log("pair", x, y, "|D|", len(D), "outside", len(outside))
assert len(D) == 56 and len(outside) == 100

linemask = [sum(1 << p for p in Ln) for Ln in g.lines]
Dmask = sum(1 << p for p in D)
# sanity f=0
v0, st0, ch0 = geom.min_cover_lines(g, D, range(g.m))
log("f=0 min inside D", v0, st0, g.histogram(ch0))
OUT["f0"] = {"min": v0, "status": st0, "hist": g.histogram(ch0)}

# ---------- f = 1 (all 100 outside points, forced)
f1 = {}
singles = []
for z in outside:
    lz = [li for li in range(g.m) if not (linemask[li] >> z & 1)]
    v, st, ch = geom.min_cover_lines(g, D, lz)
    singles.append({"z": z, "min_with_z": None if v is None else v + 1, "status": st})
    f1[v + 1 if v is not None else None] = f1.get(v + 1 if v is not None else None, 0) + 1
log("f=1 distribution of (min inside D avoiding z's lines)+1:", f1)
OUT["f1"] = {"distribution": {str(k): v for k, v in f1.items()},
             "runs": len(singles), "statuses": sorted(set(s["status"] for s in singles)),
             "sample": singles[:5]}

# ---------- f = 2 (all C(100,2)=4950 pairs, forced)
deadline = t0 + 420.0
f2 = {}
runs = 0
statuses = set()
partial = False
for i in range(len(outside)):
    for j in range(i + 1, len(outside)):
        if time.time() > deadline:
            partial = True
            break
        z1, z2 = outside[i], outside[j]
        bad = (1 << z1) | (1 << z2)
        lz = [li for li in range(g.m) if not (linemask[li] & bad)]
        v, st, ch = geom.min_cover_lines(g, D, lz)
        statuses.add(st)
        val = None if v is None else v + 2
        f2[val] = f2.get(val, 0) + 1
        runs += 1
    if partial:
        break
log("f=2 distribution (min inside D avoiding both lines)+2:", f2, "runs", runs, "partial", partial)
OUT["f2"] = {"distribution": {str(k): v for k, v in f2.items()},
             "runs": runs, "expected_runs": 4950,
             "partial": partial, "statuses": sorted(statuses)}

with open("audit_B2.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_B2.json")
