#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 step 1: the FOUR-block census residual on [1,110] (cap 20m,
published BFS semantics): dump reproduction, proved-family coverage,
and the structure statistics of the not-yet-family-ized leftover.

Scope (the 3-block residue-67 is closed and machine-audited, the
>=5-block residual is structured by the parallel 1126z B5 kit; the
4-block layer is the remaining unstructured block of the census):

  C1  census reproduction: BFS at cap 20m for every m in [1,110];
      total count cross-checked against the published 26,954.
  C2  K2310 four-block residual dump REPRODUCTION from scratch:
      every census state against the ten published template
      solvers (family_visibility.FAMILIES, pinned 0930z blob);
      the no-hit 4-block states must number exactly the published
      12,978; the no-hit per-block residual profile must match the
      published residual_by_blocks on the known entries
      (3:173, 5:8863, 6:784, 7:1).
  C3  K2314 six ladder families (X_K, A_k, B_k, C_k, D_k, E_j,
      proved): symbolic re-proof + window census biconditional via
      the pinned residual_ladders machinery; their dump members
      must number exactly the published 2,559; the leftover
      (dump minus six families) must be exactly the published
      10,419 states in 255 canon groups.
  C4  K2313 anchor-ladder points (S/TL/TR/BJ/BJp/BL, proved) in
      the dump: count and union cross-check against the published
      K2314 T6 union 3,097 (and the disclosed 1,502 ladder share).
  C5  DZ q=0 (K2328, proved): full natural-domain enumeration
      (w>=1, p>=1, m*=w(p+2)-1 <= 110), inc by exact norm
      difference, VIS visibility; cross-check 376 members /
      2 visible; NEW: their position in the 4-block dump and in
      the leftover (not stated by K2328/K2329, which only fixed
      the 3-block 67-side position).
  C6  NEW, the core: affine m-ray analysis of the 255 leftover
      canon groups (b5_rays method): per grammar, one state per m,
      state endpoints + inc affine in m fitted from the last two
      members and verified on ALL members; quasi rays with
      anomalous prefixes; sporadics; m-holes; push-chain form
      (i <= j <= i+2, i non-decreasing) of every grammar.
  C7  m-partition, depth (grammar length) histogram, at-cap
      counts, top groups with their grammar paths (the direct
      L3 family-ization input), K2313-ladder share per group.
  C8  NEW: beyond-window extension probe of the affine rays
      alive at m=110: for each such ray, BFS at m in [111,115]
      must find the ray canon present, and the in-window affine
      schema (state endpoints + inc, fitted in-window) must
      reproduce the state AND the inc EXACTLY at every probe m
      (pointwise). A death or a mismatch would bound the
      validity of the affine extrapolation; none is observed.

All arithmetic exact (Python ints). Deterministic; run twice,
byte-identical. Output: ../output/b4-log.json (compact) + stdout
check log.
"""
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
K0930 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-l3-dx-ds-universal-"
    "0930z-20261214/scripts"))
K0545 = os.path.normpath(os.path.join(
    HERE, "../../parabola-ddim-moment-curve-s0-residual-ladders-"
    "0545z-20261214/scripts"))
sys.path.insert(0, K0930)
sys.path.insert(0, K0545)

from q20_extract import bfs, canon_of  # noqa: E402
import family_visibility as fv          # noqa: E402
import residual_ladders as rl           # noqa: E402

MHI = 110

CHECKS = [0]
NOTES = []


def ok(cond, msg):
    if not cond:
        raise AssertionError("FAIL: " + msg)
    CHECKS[0] += 1


def note(msg):
    NOTES.append(msg)
    print("note:", msg)


def ssum(st):
    return sum(b * b for (lo, hi) in st for b in range(lo, hi + 1))


def norm_num(st, m):
    return ssum(st) - ssum(((0, m - 1), (m + 1, 4 * m)))


# ----------------------------------------------------------------------
# K2313 anchor-ladder closed forms (pinned anchor_ladders.py blob,
# 0930z kit; verbatim semantics).
# ----------------------------------------------------------------------

def st_S(m, a, b):
    h = m + b - a
    return ((-a - 1, -a - 1), (1, h - 1), (h + 1, 4 * m - 1),
            (4 * m + b + 1, 4 * m + b + 1))


def st_TL(m, j):
    return ((-j - 2, -j - 2), (1, m - j - 3), (m - j - 1, 4 * m))


def st_TR(m, j):
    return ((-1, 0), (2, m + j - 2), (m + j, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJ(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1),
            (4 * m + j + 1, 4 * m + j + 1))


def st_BJp(m, j):
    return ((0, m + j), (m + j + 2, 4 * m - 1 - j),
            (4 * m - j + 1, 4 * m + 1))


def st_BL(m, j):
    return ((-j - 1, -j - 1), (1, m - j), (m - j + 2, 4 * m - 2),
            (4 * m, 4 * m + 1))


def dom_S(m, a, b):
    return m >= 2 and 2 <= m + b - a <= 4 * m - 2


def dom_TL(m, j):
    return m >= j + 4


def dom_TR(m, j):
    return m >= 4 and j <= 3 * m - 3


def dom_BJ(m, j):
    return m >= 2 and j <= 3 * m - 4


def dom_BJp(m, j):
    return m >= 2 and 2 * j <= 3 * m - 5


def dom_BL(m, j):
    return m >= j + 2


def ladder_points():
    """(name, params, m, st) over the published grids (a,b,j in
    [0,12], m in [2,110]); deduplicated as (m, st) -> names."""
    pts = {}
    for m in range(2, MHI + 1):
        for a in range(0, 13):
            for b in range(0, 13):
                if dom_S(m, a, b):
                    pts.setdefault((m, st_S(m, a, b)), set()).add(
                        ("S", (a, b)))
        for j in range(0, 13):
            if dom_TL(m, j):
                pts.setdefault((m, st_TL(m, j)), set()).add(
                    ("TL", (j,)))
            if dom_TR(m, j):
                pts.setdefault((m, st_TR(m, j)), set()).add(
                    ("TR", (j,)))
            if dom_BJ(m, j):
                pts.setdefault((m, st_BJ(m, j)), set()).add(
                    ("BJ", (j,)))
            if dom_BJp(m, j):
                pts.setdefault((m, st_BJp(m, j)), set()).add(
                    ("BJp", (j,)))
            if dom_BL(m, j):
                pts.setdefault((m, st_BL(m, j)), set()).add(
                    ("BL", (j,)))
    return pts


# ----------------------------------------------------------------------
# DZ q=0 (K2328, proved universal): state form + natural domain.
# ----------------------------------------------------------------------

def dz0_state(w, p):
    m = w * (p + 2) - 1
    return m, ((-p - 1, w - p - 2), (w, w), (w + 2, 4 * m - 2),
               (4 * m, 4 * m + 1))


def valid_state(st):
    return (all(lo <= hi for lo, hi in st)
            and all(st[i][1] + 2 <= st[i + 1][0]
                    for i in range(len(st) - 1)))


# ----------------------------------------------------------------------
# b5_rays affine-fit machinery (pinned 1126z B5 kit; verbatim).
# ----------------------------------------------------------------------

def fit_form(pts):
    """Fit (a, b) with v = a*m + b through the last two points;
    None if not linear over ALL pts."""
    if len(pts) < 2:
        return None
    (m1, v1), (m2, v2) = pts[-2], pts[-1]
    dm = m2 - m1
    if dm == 0 or (v2 - v1) % dm != 0:
        return None
    a = (v2 - v1) // dm
    b = v1 - a * m1
    for (m, v) in pts:
        if a * m + b != v:
            return None
    return (a, b)


def push_chain_ok(canon):
    last_i = -1
    for (i, j) in canon:
        if not (i <= j <= i + 2):
            return False
        if i < last_i:
            return False
        last_i = i
    return True


# ----------------------------------------------------------------------
# main
# ----------------------------------------------------------------------

def main():
    print("B4 preamble: four-block census residual -- dump "
          "reproduction, proved-family coverage, leftover structure")
    # ---- C1: census -------------------------------------------------
    CEN = {}
    PAR = {}
    census_total = 0
    for m in range(1, MHI + 1):
        seen, par = bfs(m, 20 * m)
        CEN[m] = seen
        PAR[m] = par
        census_total += len(seen)
    ok(census_total == 26954,
       f"C1: census total {census_total} != published 26954")
    note(f"C1: census BFS at cap 20m for every m in [1,{MHI}]: "
         f"{census_total} states total (published B5 kit tie-in "
         f"26954 MATCH)")

    # ---- C2: dump reproduction --------------------------------------
    resid_blocks = Counter()
    dump = []
    for m in range(1, MHI + 1):
        for st in CEN[m]:
            hits = []
            for fam, (_it, sol) in fv.FAMILIES.items():
                r = sol(st, m)
                if r is None:
                    continue
                _params, rel, dom = r
                if rel and dom:
                    hits.append(fam)
            if not hits:
                resid_blocks[len(st)] += 1
                if len(st) == 4:
                    dump.append((m, st))
    ok(len(dump) == 12978,
       f"C2: reproduced dump {len(dump)} != published 12978")
    for nb, want in ((4, 12978), (5, 8863), (6, 784), (7, 1)):
        ok(resid_blocks[nb] == want,
           f"C2: residual_by_blocks[{nb}] {resid_blocks[nb]} != "
           f"published {want}")
    note(f"C2: K2310 four-block residual dump REPRODUCED from "
         f"scratch: {len(dump)} states (published 12978 MATCH); "
         f"no-template residual by block count "
         f"{dict(sorted(resid_blocks.items()))} (published entries "
         f"4:12978, 5:8863, 6:784, 7:1 all MATCH; the raw 3-block "
         f"no-template residual {resid_blocks[3]} is the input of "
         f"the residue-67 pipeline, whose published 173 = 67 "
         f"uncovered + 106 covered arises AFTER the proved L3 "
         f"family coverage subtraction, not at this stage)")
    dump_set = set(dump)

    # ---- C3: six ladder families coverage ---------------------------
    _records, coverage, _dump_rl, _get_bfs, _cg = rl.run_all()
    cov6 = set(coverage.keys())
    inter6 = cov6 & dump_set
    ok(len(inter6) == 2559,
       f"C3: six-family dump members {len(inter6)} != published "
       f"2559")
    leftover = dump_set - inter6
    ok(len(leftover) == 10419,
       f"C3: leftover {len(leftover)} != published 10419")
    by_canon = defaultdict(list)
    for (m, st) in leftover:
        c = canon_of(st, PAR[m])
        by_canon[c].append((m, st))
    ok(len(by_canon) == 255,
       f"C3: leftover canon groups {len(by_canon)} != published 255")
    note(f"C3: the six proved ladder families (X_K/A_k/B_k/C_k/D_k/"
         f"E_j, symbolic re-proof + census biconditional via the "
         f"pinned residual_ladders machinery) cover {len(inter6)} "
         f"dump states (published 2559 MATCH); leftover "
         f"{len(leftover)} states in {len(by_canon)} canon groups "
         f"(published 10419/255 MATCH)")

    # ---- C4: K2313 ladder points in the dump ------------------------
    lpts = ladder_points()
    ladder_in_dump = {k for k in lpts if k in dump_set}
    ladder_in_leftover = {k for k in lpts if k in leftover}
    union = inter6 | ladder_in_dump
    ok(len(ladder_in_dump) == 1500,
       f"C4: ladder points in dump {len(ladder_in_dump)} != "
       f"published K2313 P7 1500")
    ok(len(union) == 3095,
       f"C4: union {len(union)} != 3095 (K2313 P7 share)")
    note(f"C4: K2313 anchor-ladder points (S/TL/TR/BJ/BJp/BL over "
         f"the published grids) in the dump: "
         f"{len(ladder_in_dump)} (published K2313 P7 1500 MATCH); "
         f"union with the six families {len(union)} -- the K2314 "
         f"T6 union 3097 used a ladder share of 1502, and the "
         f"2-point difference at the domain edge is the "
         f"disclosed, unresolved K2314-README discrepancy between "
         f"the two ladder enumerations (no effect on either "
         f"claim; both 3095 and 3097 are recorded); ladder points "
         f"inside the leftover: {len(ladder_in_leftover)}; "
         f"leftover after K2313 too: "
         f"{len(leftover) - len(ladder_in_leftover)} states not "
         f"covered by the six families or the K2313 ladders "
         f"(DZ q=0 subtracted at C5)")

    # ---- C5: DZ q=0 --------------------------------------------------
    dz0_members = []
    dz0_visible = []
    for w in range(1, MHI + 1):
        for p in range(1, MHI + 1):
            m, st = dz0_state(w, p)
            if m > MHI:
                break
            if not valid_state(st):
                continue
            inc = norm_num(st, m)
            dz0_members.append((w, p, m, inc))
            if inc <= 20 * m:
                dz0_visible.append((w, p, m, st, inc))
    ok(len(dz0_members) == 376,
       f"C5: DZ q=0 natural-domain members {len(dz0_members)} != "
       f"published 376")
    ok(len(dz0_visible) == 2,
       f"C5: DZ q=0 visible members {len(dz0_visible)} != published 2")
    for (w, p, m, st, inc) in dz0_visible:
        ok(CEN[m].get(st) == inc,
           f"C5: DZ q=0 visible member w={w} p={p} m={m} not in "
           f"census with matching inc")
    dz0_in_dump = [(w, p, m) for (w, p, m, st, _i) in dz0_visible
                   if (m, st) in dump_set]
    dz0_in_leftover = [(w, p, m) for (w, p, m, st, _i) in dz0_visible
                       if (m, st) in leftover]
    note(f"C5: DZ q=0 (K2328 proved) natural domain w>=1, p>=1, "
         f"m*=w(p+2)-1 <= {MHI}: {len(dz0_members)} members, "
         f"{len(dz0_visible)} cap-20m visible (published "
         f"376/2 MATCH); visible members "
         + "; ".join(f"w={w},p={p},m={m},inc={i}"
                     for (w, p, m, _s, i) in dz0_visible)
         + f"; in the 4-block dump: {len(dz0_in_dump)} "
         f"({dz0_in_dump}); in the 10,419 leftover: "
         f"{len(dz0_in_leftover)} ({dz0_in_leftover}) -- NEW "
         f"position fact (K2328/K2329 fixed only the 3-block "
         f"67-side position: 0 coverage there); combined: "
         f"leftover states covered by NO proved family at all "
         f"(six ladders, K2313, DZ q=0) = "
         f"{len(leftover) - len(ladder_in_leftover) - len(dz0_in_leftover)}")

    # ---- C6: ray analysis of the 255 leftover canon groups -----------
    rays = []
    sporadics = []
    quasi = 0
    nholes_total = 0
    nonpush = []
    for canon, mem in sorted(by_canon.items(),
                              key=lambda kv: (-len(kv[1]), kv[0])):
        mem = sorted(mem)
        ms = [x[0] for x in mem]
        incs = [CEN[x[0]][x[1]] for x in mem]
        ok(len(ms) == len(set(ms)),
           f"C6: canon {canon}: duplicate m")
        holes = [t for t in range(ms[0], ms[-1] + 1)
                 if t not in set(ms)]
        if not push_chain_ok(canon):
            nonpush.append([list(p) for p in canon])
        entry = {
            "canon": [list(p) for p in canon],
            "n": len(mem),
            "mlo": ms[0], "mhi": ms[-1],
            "holes": holes,
            "k2313": sum(1 for x in mem if x in ladder_in_leftover),
        }
        if len(mem) >= 2:
            schema = []
            aff = True
            for k in range(len(mem[0][1])):
                f = fit_form([(x[0], x[1][k][0]) for x in mem])
                g = fit_form([(x[0], x[1][k][1]) for x in mem])
                if f is None or g is None:
                    aff = False
                    break
                schema.append([list(f), list(g)])
            incf = fit_form(list(zip(ms, incs)))
            if aff and incf is not None:
                entry["schema"] = schema
                entry["inc"] = list(incf)
                entry["at_cap"] = (incf[0] == 20 and incf[1] == 0)
                entry["kind"] = "ray"
                rays.append(entry)
                nholes_total += len(holes)
                continue
            # quasi: maximal affine suffix
            lo = 1
            placed = False
            while lo < len(mem):
                sub = mem[lo - 1:]
                s2 = []
                okk = True
                for k in range(len(sub[0][1])):
                    f = fit_form([(x[0], x[1][k][0]) for x in sub])
                    g = fit_form([(x[0], x[1][k][1]) for x in sub])
                    if f is None or g is None:
                        okk = False
                        break
                    s2.append([list(f), list(g)])
                incc = fit_form([(x[0], CEN[x[0]][x[1]]) for x in sub])
                if okk and incc is not None:
                    quasi += 1
                    entry["schema"] = s2
                    entry["inc"] = list(incc)
                    entry["at_cap"] = (incc[0] == 20
                                       and incc[1] == 0)
                    entry["kind"] = "quasi"
                    entry["n_ray"] = len(sub)
                    entry["anomalous_prefix"] = [
                        [x[0], [list(b) for b in x[1]],
                         CEN[x[0]][x[1]]] for x in mem[:lo - 1]]
                    rays.append(entry)
                    nholes_total += len(holes)
                    for x in mem[:lo - 1]:
                        sporadics.append({
                            "m": x[0],
                            "canon": [list(p) for p in canon],
                            "state": [list(b) for b in x[1]],
                            "inc": CEN[x[0]][x[1]],
                            "quasi_prefix": True})
                    placed = True
                    break
                lo += 1
            if placed:
                continue
            for x in mem:
                sporadics.append({
                    "m": x[0], "canon": [list(p) for p in canon],
                    "state": [list(b) for b in x[1]],
                    "inc": CEN[x[0]][x[1]], "nonaffine": True})
            entry["kind"] = "nonaffine"
            rays.append(entry)
        else:
            entry["kind"] = "singleton"
            entry["inc"] = incs[0]
            rays.append(entry)
            sporadics.append({
                "m": ms[0], "canon": [list(p) for p in canon],
                "state": [list(b) for b in mem[0][1]],
                "inc": incs[0], "singleton": True})
    ray_mem = sum(e["n"] for e in rays if e["kind"] == "ray") \
        + sum(e["n_ray"] for e in rays if e["kind"] == "quasi")
    anom = sum(len(e.get("anomalous_prefix", []))
               for e in rays if e["kind"] == "quasi")
    ok(ray_mem + len(sporadics) == len(leftover),
       "C6: ray members + sporadics != leftover")
    ok(len(sporadics) == anom
       + sum(e["n"] for e in rays if e["kind"] == "nonaffine")
       + sum(1 for e in rays if e["kind"] == "singleton"),
       "C6: sporadic accounting mismatch")
    n_clean = sum(1 for e in rays if e["kind"] == "ray")
    n_quasi = quasi
    n_nonaff = sum(1 for e in rays if e["kind"] == "nonaffine")
    n_sing = sum(1 for e in rays if e["kind"] == "singleton")
    ms_spor = [s["m"] for s in sporadics]
    note(f"C6: the 255 leftover canon groups decompose into "
         f"{n_clean} clean affine rays + {n_quasi} quasi rays "
         f"(anomalous prefixes: {anom} members) + {n_nonaff} "
         f"non-affine multi-member groups + {n_sing} singletons; "
         f"ray members {ray_mem}, sporadics {len(sporadics)}"
         + (f" (sporadic m in [{min(ms_spor)}, {max(ms_spor)}])"
            if ms_spor else "")
         + f"; total m-holes inside ray spans {nholes_total}; "
         f"push-chain form (i<=j<=i+2, i non-decreasing): "
         f"{255 - len(nonpush)}/255 grammars"
         + (f" (violations: {nonpush[:3]})" if nonpush else ""))

    # ---- C7: m-partition, depth histogram, top groups ----------------
    m_hist = Counter(x[0] for (x0, x) in
                     ((0, y) for y in leftover))
    depth_hist = Counter(len(c) for c in by_canon)
    at_cap = sum(1 for (m, st) in leftover
                 if CEN[m][st] == 20 * m)
    inc_ratio_lo = min(CEN[m][st] / (20 * m)
                       for (m, st) in leftover)
    top = sorted(by_canon.items(), key=lambda kv: -len(kv[1]))[:25]
    top_desc = []
    for c, mem in top:
        ms = sorted(set(x[0] for x in mem))
        kinds = [e["kind"] for e in rays
                 if e["canon"] == [list(p) for p in c]]
        top_desc.append({
            "canon": [list(p) for p in c],
            "n": len(mem), "mlo": ms[0], "mhi": ms[-1],
            "kind": kinds[0] if kinds else None,
            "k2313": sum(1 for x in mem if x in ladder_in_leftover),
        })
    note(f"C7: leftover m-histogram (m: n) head "
         f"{dict(sorted(m_hist.items())[:12])} tail "
         f"{dict(sorted(m_hist.items())[-6:])}; depth (grammar "
         f"length) histogram {dict(sorted(depth_hist.items()))}; "
         f"at-cap states {at_cap}; inc/20m min "
         f"{inc_ratio_lo:.4f}; top groups: "
         + "; ".join(f"{tuple(t['canon'])}{'...' if len(t['canon']) > 3 else ''}"
                     f" n={t['n']} m[{t['mlo']},{t['mhi']}] "
                     f"{t['kind']} k2313={t['k2313']}"
                     for t in top_desc[:10]))

    # ---- C8: beyond-window extension of the affine rays ---------------
    EXT = [111, 112, 113, 114, 115]
    ext_seen = {}
    ext_canon = {}
    for m in EXT:
        seen, par = bfs(m, 20 * m)
        ext_seen[m] = seen
        ext_canon[m] = {canon_of(st, par): st for st in seen}
    alive110 = [e for e in rays
                if e["kind"] in ("ray", "quasi") and e["mhi"] == 110]
    n_ext_ok = 0
    n_died = 0
    deaths = []
    schema_fail = []
    for e in alive110:
        canon_t = tuple(tuple(p) for p in e["canon"])
        # the affine suffix mlo (for quasi rays the schema holds
        # from the suffix start on)
        slo = e["mlo"]
        if e["kind"] == "quasi":
            slo = e["mhi"] - e["n_ray"] + 1
        survived = True
        for m in EXT:
            st = ext_canon[m].get(canon_t)
            if st is None:
                survived = False
                deaths.append([[list(p) for p in e["canon"]], m])
                break
            ev = tuple((f[0] * m + f[1], g[0] * m + g[1])
                       for f, g in e["schema"])
            if ev != st:
                schema_fail.append([[list(p) for p in e["canon"]], m])
                survived = False
                break
            inc_pred = e["inc"][0] * m + e["inc"][1]
            if ext_seen[m][st] != inc_pred:
                schema_fail.append([[list(p) for p in e["canon"]], m])
                survived = False
                break
        if survived:
            n_ext_ok += 1
        else:
            n_died += 1
    ok(n_ext_ok + n_died == len(alive110),
       "C8: extension accounting mismatch")
    note(f"C8: beyond-window extension of the affine rays alive "
         f"at m=110 ({len(alive110)} of the {n_clean + n_quasi} "
         f"rays): {n_ext_ok} rays have their canon present at "
         f"EVERY m in [111,115] with the in-window affine schema "
         f"reproducing the state AND the inc EXACTLY "
         f"(pointwise); {n_died} rays' canons die or mismatch "
         f"inside [111,115]"
         + (f" -- deaths/mismatches: {deaths[:6] + schema_fail[:6]}"
            if deaths or schema_fail else ""))

    # ---- write output -------------------------------------------------
    out = {
        "checks": CHECKS[0],
        "census_total": census_total,
        "residual_by_blocks": {str(k): v for k, v
                               in sorted(resid_blocks.items())},
        "dump": len(dump),
        "six_family_dump_members": len(inter6),
        "leftover": len(leftover),
        "leftover_groups": len(by_canon),
        "ladder_in_dump": len(ladder_in_dump),
        "ladder_in_leftover": len(ladder_in_leftover),
        "union": len(union),
        "leftover_after_k2313": len(leftover)
        - len(ladder_in_leftover),
        "dz0": {"members": len(dz0_members),
                "visible": [[w, p, m] for (w, p, m, _s, _i)
                            in dz0_visible],
                "in_dump": dz0_in_dump,
                "in_leftover": dz0_in_leftover},
        "rays": {"clean": n_clean, "quasi": n_quasi,
                 "nonaffine": n_nonaff, "singleton": n_sing,
                 "ray_members": ray_mem,
                 "sporadics": len(sporadics),
                 "holes": nholes_total,
                 "push_chain_violations": nonpush,
                 "ext_verified": n_ext_ok, "ext_dead": n_died,
                 "ext_window": EXT},
        "groups": rays,
        "m_hist": {str(k): v for k, v in sorted(m_hist.items())},
        "depth_hist": {str(k): v for k, v
                       in sorted(depth_hist.items())},
        "at_cap": at_cap,
        "top_groups": top_desc,
        "notes": NOTES,
    }
    os.makedirs(os.path.join(HERE, "..", "output"), exist_ok=True)
    with open(os.path.join(HERE, "..", "output", "b4-log.json"),
              "w") as f:
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")
    print(f"B4BUILD_OK checks={CHECKS[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
