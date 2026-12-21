#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 step 3: boundary inventory in closed form + tight threshold.

(1) Tight threshold: the closure pass at m_big classifies non-stay edges
    by the concrete inc at m_big (exit iff inc_r(m_big) > 20*m_big); for
    c_r > 20 the exit condition is monotone in m, so the smallest passing
    m_big gives the tight M20*. Chains + concrete checks re-run there.
(2) Boundary families: for each consecutive pair (m, m+1) in [33, M20*),
    lockstep canon matching between the full BFS trees fits affine schemas
    for extra states present at both. Each fitted family is verified:
      - inc form has c > 20 (boundary) or (c=20, d>0) (never-present -
        must not happen for observed ones),
      - presence interval [m_lo, m_hi] from validity + inc<=cap affine
        conditions,
      - for EVERY m in [33, M20*): the observed extras set equals the
        union of fitted families present at m (full finite verification).
    Unfitted residual extras (present at a single m only) are listed.
"""
import json
import math
import sys
from fractions import Fraction

sys.path.insert(0, ".")
from q20_extract import sym_apply, bfs, schema_eval, canon_of
from q20_theorem import (load, sym_exchange, closure_pass, chains, S20,
                         membership_thresholds, CAP_C)
import q20_theorem


def closure_pass_concrete(m_big):
    """Like closure_pass but exit decided concretely at m_big (monotone:
    c_r > 20 keeps the exit true for all m >= m_big)."""
    idx = {p[1]: p[0] for p in q20_theorem.PATTERNS}
    stay = 0
    exits = 0
    inv = 0
    fails = []
    for tag, schema, inc, canon in q20_theorem.PATTERNS:
        nb = len(schema)
        for i in range(nb):
            for j in range(nb):
                kind, payload = sym_exchange(schema, i, j, m_big)
                if kind == "invalid":
                    inv += 1
                    continue
                if kind == "unresolved":
                    fails.append((tag, i, j, "unresolved"))
                    continue
                ns = payload
                if ns in idx:
                    stay += 1
                    continue
                xf = schema[i][0]
                yf = schema[j][1]
                c_r = inc[0] + 2 * (yf[0] - xf[0])
                d_r = inc[1] + 2 * (yf[1] - xf[1]) + 2
                if c_r > CAP_C:
                    if c_r * m_big + d_r > CAP_C * m_big:
                        exits += 1
                    else:
                        fails.append((tag, i, j, "under-cap-at-mbig", (c_r, d_r)))
                elif c_r == CAP_C and d_r > 0:
                    exits += 1
                else:
                    fails.append((tag, i, j, "under-cap-unlisted", (c_r, d_r)))
    return stay, exits, inv, fails


def tight_threshold():
    load()
    mem = membership_thresholds()
    M_mem = max(mem.values())
    # find smallest M in [33, 112] passing the concrete closure
    best = None
    for M in range(112, 32, -1):
        stay, exits, inv, fails = closure_pass_concrete(M)
        if fails:
            break
        best = M
    print(f"  tight threshold scan: closure passes down to M={best}")
    return best, M_mem


def fit_boundary(M20):
    """Fit boundary family schemas via per-pair canon lockstep."""
    # stable schema set (to exclude)
    stable = {p[1] for p in q20_theorem.PATTERNS}
    W = (((0, 0), (1, -1)), ((1, 1), (4, 0)))
    families = {}   # schema -> dict(inc=[c,d], ms=[m values where seen], tag)
    unmatched = {}  # m -> list of extra states with no counterpart at m+1
    for m in range(33, M20 - 1):
        seen0, par0 = bfs(m, CAP_C * m)
        seen1, par1 = bfs(m + 1, CAP_C * (m + 1))
        S0 = S20(m)
        S1 = S20(m + 1)
        c0 = {}
        c1 = {}
        for st in seen0:
            c0[canon_of(st, par0)] = st
        for st in seen1:
            c1[canon_of(st, par1)] = st
        matched = 0
        for cn, u in c0.items():
            if u in S0:
                continue
            v = c1.get(cn)
            if v is None or v in S1:
                unmatched.setdefault(m, []).append(u)
                continue
            # fit
            if len(u) != len(v):
                unmatched.setdefault(m, []).append(u)
                continue
            schema = []
            okfit = True
            for (s0, e0), (s1, e1) in zip(u, v):
                sa = s1 - s0
                sb = s0 - sa * m
                ea = e1 - e0
                eb = e0 - ea * m
                schema.append(((sa, sb), (ea, eb)))
            schema = tuple(schema)
            i0 = seen0[u]
            i1 = seen1[v]
            c = i1 - i0
            d = i0 - c * m
            fam = families.setdefault(schema, {"inc": None, "ms": [], "tag": None})
            if fam["inc"] is None:
                fam["inc"] = (c, d)
            elif fam["inc"] != (c, d):
                # inconsistent fit - different families colliding
                unmatched.setdefault(m, []).append(u)
                del fam
                continue
            fam["ms"].append(m)
            matched += 1
        if m % 10 == 0 or m < 36:
            print(f"    pair ({m},{m+1}): extras matched {matched}")
    for k, (schema, fam) in enumerate(sorted(families.items())):
        fam["tag"] = f"B{k:03d}"
    return families, unmatched


def presence_interval(schema, inc):
    """[m_lo, m_hi] where schema eval valid and inc <= 20m (c > 20)."""
    c, d = inc
    assert c > CAP_C, ("stable form in boundary fit", inc)
    # inc <= 20m  <=>  m <= -d/(c-20)
    m_hi = None
    if d >= 0:
        return None  # never present
    m_hi = int(Fraction(-d, c - CAP_C).__floor__())
    # validity conditions: s<=e per block, gap>=2; find m_lo by scanning
    # affine conditions: each holds on a half-line or everywhere
    conds = []
    blocks = schema
    for (s, e) in blocks:
        # s <= e : (e_a - s_a) m + (e_b - s_b) >= 0
        conds.append(((e[0] - s[0]), (e[1] - s[1]), 0))
    for k in range(len(blocks) - 1):
        # s_{k+1} >= e_k + 2
        conds.append((blocks[k + 1][0][0] - blocks[k][1][0],
                      blocks[k + 1][0][1] - blocks[k][1][1], 2))
    m_lo = 1
    for (a, b, rhs) in conds:
        if a == 0:
            if b < rhs:
                return None
        elif a > 0:
            t = Fraction(rhs - b, a)
            m_lo = max(m_lo, math.ceil(t))
        else:
            t = Fraction(rhs - b, a)
            m_hi = min(m_hi, math.floor(t))
    if m_lo > m_hi:
        return None
    return (m_lo, m_hi)


def main():
    print("== (1) tight threshold")
    M20, M_mem = tight_threshold()
    assert M20 is not None
    # re-verify at tight M20: closure (form-based), chains, concrete
    stay, exits, inv, bounds, fails, _ = closure_pass(M20)
    assert not fails, "form closure fails at tight M20"
    okc, cf = chains(M20)
    assert okc == len(q20_theorem.PATTERNS), "chains fail at tight M20"
    bad = 0
    for m in [M20, M20 + 1, M20 + 2, 10 ** 4]:
        seen, _ = bfs(m, CAP_C * m)
        if seen.keys() != S20(m):
            bad += 1
            print(f"  m={m}: BFS != S20 FAIL")
    assert bad == 0
    print(f"  tight M20={M20}: form-closure stay/exit/invalid={stay}/{exits}/{inv}, "
          f"chains {okc}/{len(q20_theorem.PATTERNS)}, concrete [M20..M20+2]+spot PASS")

    print("== (2) boundary family fitting (pairs in [33, M20-1))")
    families, unmatched = fit_boundary(M20)
    print(f"  fitted families: {len(families)}")
    bad_fams = []
    for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
        c, d = fam["inc"]
        iv = presence_interval(schema, fam["inc"])
        ms = sorted(set(fam["ms"]))
        if iv is None:
            bad_fams.append((fam["tag"], "no interval", fam["inc"]))
            continue
        lo, hi = iv
        # observed ms must equal [max(33,lo) .. min(M20-2?, hi)] intersect...
        # observed at pair (m, m+1) means present at m; presence at m
        # requires m <= hi and m >= lo
        expect = [mm for mm in ms if lo <= mm <= hi]
        if expect != ms:
            bad_fams.append((fam["tag"], "obs-outside-interval", fam["inc"], ms, iv))
    print(f"  families with interval problems: {len(bad_fams)}")
    for b in bad_fams[:10]:
        print("   ", b)

    # (3) full verification: for every m in [33, M20): extras(m) == union of
    # fitted families present at m
    print("== (3) full boundary decomposition check, m in [33, M20)")
    residual_total = 0
    rows = []
    for m in range(33, M20):
        seen, _ = bfs(m, CAP_C * m)
        S = S20(m)
        extras = set(seen) - S
        pred = set()
        for schema, fam in families.items():
            iv = presence_interval(schema, fam["inc"])
            if iv is None:
                continue
            lo, hi = iv
            if lo <= m <= hi:
                ev = schema_eval(schema, m)
                valid = all(s <= e for s, e in ev) and all(
                    ev[k][1] + 2 <= ev[k + 1][0] for k in range(len(ev) - 1))
                if valid:
                    pred.add(ev)
        resid = extras - pred
        phantom = pred - extras
        residual_total += len(resid)
        rows.append((m, len(extras), len(pred & extras), len(resid), len(phantom)))
        if resid or phantom:
            if len(rows) <= 60 or resid or phantom:
                pass
    nbad = sum(1 for r in rows if r[3] or r[4])
    print(f"  m with residual/phantom: {nbad}/{M20 - 33}, "
          f"total residual extra states: {residual_total}")
    for r in rows:
        if r[3] or r[4]:
            print(f"    m={r[0]}: extras={r[1]} fitted={r[2]} residual={r[3]} phantom={r[4]}")
    # unmatched-at-pair census
    tot_unmatched = sum(len(v) for v in unmatched.values())
    print(f"  extras with no counterpart at m+1 (dying before m+1): {tot_unmatched}")
    for m in sorted(unmatched)[:12]:
        print(f"    m={m}: {len(unmatched[m])} dying")
    # summary of families
    print("== boundary family table (fitted, c>20):")
    for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
        c, d = fam["inc"]
        iv = presence_interval(schema, fam["inc"])
        ms = sorted(set(fam["ms"]))
        print(f"  {fam['tag']}: inc={c}m{d:+d} interval={iv} "
              f"observed-pairs={len(ms)} first={ms[0] if ms else None}")
    # save
    out = []
    for schema, fam in sorted(families.items(), key=lambda t: t[1]["tag"]):
        out.append({"tag": fam["tag"], "inc": list(fam["inc"]),
                    "schema": [[list(s), list(e)] for s, e in schema],
                    "interval": list(presence_interval(schema, fam["inc"]))
                    if presence_interval(schema, fam["inc"]) else None,
                    "obs_pairs": sorted(set(fam["ms"]))})
    with open("q20_boundary.json", "w") as f:
        json.dump({"M20": M20, "families": out,
                   "residual_total": residual_total}, f, indent=1)
    print("BOUNDARY DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
