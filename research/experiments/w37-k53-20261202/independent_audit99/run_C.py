"""Audit C: q=7 double-pencil numerics (K1483/K1508), K1509 unions + 294 extensions, edge lemma."""
import json
import time

import geom

t0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


g = geom.build(7)
log("q=7 built", g.n, g.m)
pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
log("collinear pairs", len(pairs))

# ---------- K1483 numerics on a sample of 20 pencils
res = {"perp": set(), "inter": set(), "D": set(), "U": set(), "W": set(),
       "ncomp": set(), "shape": set(), "neq": set(), "eqsize": set(),
       "eqblocking": True}
import itertools as it
for (x, y) in pairs[:20]:
    L, U, W, comps, Ss = geom.equality_sets(g, x, y)
    px, py = g.perp(x), g.perp(y)
    res["perp"].add(len(px))
    res["inter"].add(len(px & py))
    res["D"].add(len(px | py))
    res["U"].add(len(U))
    res["W"].add(len(W))
    res["ncomp"].add(len(comps))
    for (cu, cw) in comps:
        res["shape"].add((len(cu), len(cw), sum(1 for u in cu for w in cw if g.coll(u, w))))
    res["neq"].add(len(Ss))
    for S in Ss:
        res["eqsize"].add(len(S))
        if not g.blocking(S):
            res["eqblocking"] = False
# exhaustive min-vertex-cover check per K_{7,7}: C(14,7)=3432
for (cu, cw) in comps:
    node = sorted(cu | cw)
    cnt = 0
    for sub in it.combinations(node, 7):
        s = set(sub)
        if all((u in s or w in s) for u in cu for w in cw):
            cnt += 1
    res.setdefault("minvc", set()).add(cnt)
res["minvc"] = sorted(res["minvc"])
res = {k: (sorted(v) if isinstance(v, set) else v) for k, v in res.items()}
log("q7 dp numerics (sample 20)", json.dumps(res))
OUT["q7_dp_sample20"] = res

x, y = pairs[0]
L, U, W, comps = geom.dp_decompose(g, x, y)
D = g.perp(x) | g.perp(y)
outside = [z for z in range(g.n) if z not in D]
log("pair", x, y, "|D|", len(D), "outside", len(outside), "|U|", len(U))
OUT["pair"] = {"x": x, "y": y, "D": len(D), "outside": len(outside)}

v0, st0, ch0 = geom.min_cover(g, D)
log("min inside D", v0, st0, g.histogram(ch0))
OUT["min_inside_D"] = {"min": v0, "status": st0, "hist": g.histogram(ch0),
                       "size": len(ch0), "blocking": g.blocking(ch0)}

# ---------- edge line lemma at q=7
comp_of = {}
for t, (cu, cw) in enumerate(comps):
    for u in cu:
        comp_of[("U", u)] = t
    for w in cw:
        comp_of[("W", w)] = t
ell = {"n_outside": 0, "counts": set(), "ok": True, "percomp": True}
for z in outside:
    ell["n_outside"] += 1
    hits = []
    for li in g.lines_through[z]:
        Lz = set(g.lines[li])
        a, b = Lz & U, Lz & W
        if a and b:
            hits.append((len(a), len(b), [comp_of[("U", u)] for u in a],
                         [comp_of[("W", w)] for w in b]))
            if len(a) != 1 or len(b) != 1:
                ell["ok"] = False
    ell["counts"].add(len(hits))
    if sorted(c for h in hits for c in h[2]) != list(range(7)):
        ell["percomp"] = False
ell["counts"] = sorted(ell["counts"])
log("edge lemma q7", ell)
OUT["edge_lemma_q7"] = ell

# ---------- K1509: +1 outside point, all 294 (forced), q=7
linemask = [sum(1 << p for p in Ln) for Ln in g.lines]
dist = {}
runs = 0
for z in outside:
    lz = [li for li in range(g.m) if not (linemask[li] >> z & 1)]
    v, st, ch = geom.min_cover_lines(g, D, lz)
    val = None if v is None else v + 1
    dist[val] = dist.get(val, 0) + 1
    runs += 1
log("q7 dp+1 distribution:", dist, "runs", runs)
OUT["dp_plus_one_q7"] = {"distribution": {str(k): v for k, v in dist.items()}, "runs": runs}

# ---------- K1509 unions at q=7
L0 = g.lines[g.lines_through[0][0]]
star = list(L0)
z1 = next(z for z in range(g.n) if g.Bm[0][z] != 0)
z2 = next(z for z in range(g.n) if g.Bm[0][z] != 0 and g.Bm[z1][z] != 0 and z != z1)
unions = {}
unions["1pencil"] = ("perp(0)", set(g.perp(0)), 200)
unions["2collinear"] = ("perp(0)|perp(%d)" % star[1], g.perp(0) | g.perp(star[1]), 200)
unions["2noncoll"] = ("perp(0)|perp(%d)" % z1, g.perp(0) | g.perp(z1), 200)
for k in (3, 4, 5):
    S = set()
    for p in star[:k]:
        S |= g.perp(p)
    unions["%dstar" % k] = ("star of %d on L" % k, S, 180 if k < 5 else 150)
S = g.perp(0) | g.perp(z1) | g.perp(z2)
unions["3noncoll"] = ("perp(0)|perp(%d)|perp(%d)" % (z1, z2), S, 200)
ks = {}
for name, (desc, S, tl) in unions.items():
    t1 = time.time()
    v, st, ch = geom.min_cover(g, S, time_limit=tl)
    ks[name] = {"desc": desc, "size": len(S), "min": v, "status": st,
                "secs": round(time.time() - t1, 1)}
    log("union", name, len(S), v, st, "%.1fs" % (time.time() - t1))
OUT["k1509_unions_q7"] = ks

with open("audit_C.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_C.json")
