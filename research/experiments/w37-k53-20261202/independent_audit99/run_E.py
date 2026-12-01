"""Audit E: K1509 small-q union table, edge-line lemma q=2,3."""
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
    # edge-line lemma counts
    comp_of = {}
    for t, (cu, cw) in enumerate(comps):
        for u in cu:
            comp_of[("U", u)] = t
        for w in cw:
            comp_of[("W", w)] = t
    ell = {"n_outside": 0, "counts": set(), "ok": True, "percomp": True}
    for z in range(g.n):
        if z in D:
            continue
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
        if sorted(c for h in hits for c in h[2]) != list(range(q)):
            ell["percomp"] = False
    ell["counts"] = sorted(ell["counts"])
    log("q=%d edge lemma" % q, ell)

    # K1509 unions
    L0 = list(g.lines[g.lines_through[0][0]])
    z1 = next(z for z in range(g.n) if g.Bm[0][z] != 0)
    z2 = next(z for z in range(g.n) if g.Bm[0][z] != 0 and g.Bm[z1][z] != 0 and z != z1)
    unions = {
        "1pencil": set(g.perp(0)),
        "2collinear": g.perp(0) | g.perp(L0[1]),
        "2noncoll": g.perp(0) | g.perp(z1),
        "3noncoll": g.perp(0) | g.perp(z1) | g.perp(z2),
    }
    for k in (3, 4, 5):
        if k <= len(L0):
            S = set()
            for p in L0[:k]:
                S |= g.perp(p)
            unions["%dstar" % k] = S
    res = {}
    for name, S in unions.items():
        v, st, ch = geom.min_cover(g, S)
        res[name] = {"size": len(S), "min": v, "status": st}
        log("q=%d union %s size %d min %s" % (q, name, len(S), v))
    OUT["q%d" % q] = {"edge_lemma": ell, "unions": res}

with open("audit_E.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_E.json")
