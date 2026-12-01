"""Audit B1: q=5 double-pencil numerics, 29-set census, tau=29, witness, K1509 unions, edge-line lemma."""
import json
import time

import geom

t0 = time.time()
OUT = {}


def log(*a):
    print("[%6.1fs]" % (time.time() - t0), *a, flush=True)


g = geom.build(5)
log("q=5 built", g.n, g.m)
pairs = sorted((a, b) for (a, b) in g.pairline if a < b)
log("collinear pairs", len(pairs))

# ---- K1483 numerics + census
res = {"perp": set(), "inter": set(), "D": set(), "U": set(), "W": set(),
       "ncomp": set(), "shape": set(), "eqsize": set(), "eqblocking": True,
       "minvc": set()}
masks = set()
allblocking = True
for (x, y) in pairs:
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
    for S in Ss:
        res["eqsize"].add(len(S))
        if not g.blocking(S):
            res["eqblocking"] = False
        masks.add(frozenset(S))
    # min vertex covers per component, q=5 (C(10,5)=252) - once is enough
    if (x, y) == pairs[0]:
        import itertools as it
        for (cu, cw) in comps:
            node = sorted(cu | cw)
            cnt = 0
            for sub in it.combinations(node, 5):
                s = set(sub)
                if all((u in s or w in s) for u in cu for w in cw):
                    cnt += 1
            res["minvc"].add(cnt)
log("census collected", len(masks))
res = {k: (sorted(v) if isinstance(v, set) else v) for k, v in res.items()}
res["distinct_29sets"] = len(masks)
res["incidence"] = len(pairs) * (2 ** 5 - 2)
log("dp numerics", json.dumps(res))

# ---- histograms of the distinct sets
LM = [sum(1 << p for p in L) for L in g.lines]
hists = {}
Ecnt = {}
for S in masks:
    m = 0
    for p in S:
        m |= 1 << p
    h = {}
    for li in range(g.m):
        k = bin(m & LM[li]).count("1")
        h[k] = h.get(k, 0) + 1
    key = str(dict(sorted(h.items())))
    hists[key] = hists.get(key, 0) + 1
    # collinear pairs inside S
    E = sum(k * (k - 1) // 2 for k in h.values())
    Ecnt[E] = Ecnt.get(E, 0) + 1
log("histograms", hists, "E", Ecnt)
OUT["q5_dp"] = res
OUT["q5_histograms"] = hists
OUT["q5_E"] = Ecnt

# ---- tau(W(3,5)) : global min ILP is slow; decision ILP is in run_F.py
try:
    v, st, ch = geom.min_cover(g, range(g.n), time_limit=45.0)
    log("tau ilp attempt", v, st)
    OUT["tau_attempt"] = {"min": v, "status": st}
except Exception as e:
    OUT["tau_attempt"] = "ERROR %r" % (e,)

# ---- board.txt witness
try:
    n, m, blines = geom.read_board_lines(
        "../../w35-close-k1-tau-20261201/independent_tau/board.txt")
    bg = geom.board_geo(n, blines, 5)
    binv = {"n": n, "m": m, "lsizes": sorted(set(len(L) for L in blines)),
            "pdeg": sorted(set(len(bg.lines_through[p]) for p in range(n)))}
    W29 = [24, 39, 95, 108, 7, 47, 73, 99, 125, 20, 35, 69, 103, 112,
           19, 44, 90, 123, 131, 1, 57, 62, 67, 72, 14, 49, 85, 113, 141]
    binv["w29_size"] = len(set(W29))
    binv["w29_blocking"] = bg.blocking(W29)
    binv["w29_hist"] = bg.histogram(W29)
    OUT["board_witness"] = binv
    log("board witness", binv)
except Exception as e:
    OUT["board_witness"] = "ERROR %r" % (e,)
    log("board witness error", e)

# ---- K1509 unions at q=5
L0 = g.lines[g.lines_through[0][0]]
star = list(L0)
z1 = next(z for z in range(g.n) if g.Bm[0][z] != 0)
z2 = next(z for z in range(g.n) if g.Bm[0][z] != 0 and g.Bm[z1][z] != 0 and z != z1)
unions = {}
unions["1pencil"] = ("perp(0)", set(g.perp(0)))
unions["2collinear"] = ("perp(0)|perp(%d)" % star[1], g.perp(0) | g.perp(star[1]))
unions["2noncoll"] = ("perp(0)|perp(%d)" % z1, g.perp(0) | g.perp(z1))
for k in (3, 4, 5):
    S = set()
    for p in star[:k]:
        S |= g.perp(p)
    unions["%dstar" % k] = ("star of %d on L" % k, S)
S = g.perp(0) | g.perp(z1) | g.perp(z2)
unions["3noncoll"] = ("perp(0)|perp(%d)|perp(%d)" % (z1, z2), S)
ks = {}
for name, (desc, S) in unions.items():
    v, st, ch = geom.min_cover(g, S)
    ks[name] = {"desc": desc, "size": len(S), "min": v, "status": st}
    log("union", name, len(S), v, st)
OUT["k1509_unions_q5"] = ks

# ---- edge line lemma
L, U, W, comps = geom.dp_decompose(g, 0, star[1])
comp_of = {}
for t, (cu, cw) in enumerate(comps):
    for u in cu:
        comp_of[("U", u)] = t
    for w in cw:
        comp_of[("W", w)] = t
D = g.perp(0) | g.perp(star[1])
ell = {"n_outside": 0, "counts": set(), "ok": True, "percomp": True}
for z in range(g.n):
    if z in D:
        continue
    ell["n_outside"] += 1
    hits = []
    for li in g.lines_through[z]:
        Lz = set(g.lines[li])
        a = Lz & U
        b = Lz & W
        if a and b:
            hits.append((li, len(a), len(b), [comp_of[("U", u)] for u in a],
                         [comp_of[("W", w)] for w in b]))
            if len(a) != 1 or len(b) != 1:
                ell["ok"] = False
    ell["counts"].add(len(hits))
    if sorted(c for h in hits for c in h[3]) != list(range(5)):
        ell["percomp"] = False
ell["counts"] = sorted(ell["counts"])
log("edge line lemma", ell)
OUT["edge_lemma_q5"] = ell

with open("audit_B1.json", "w") as f:
    json.dump(OUT, f, indent=1)
log("written audit_B1.json")
